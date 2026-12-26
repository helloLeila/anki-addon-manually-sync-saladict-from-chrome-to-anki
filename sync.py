# SPDX-License-Identifier: AGPL-3.0-or-later
# 从沙拉生词本读取词条，通过 AnkiConnect 增量导入本地 Anki。
import errno
import html
import json
import platform
import re
import sys
import sysconfig
import time
import unicodedata
from pathlib import Path
from urllib.request import Request, build_opener, ProxyHandler


ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / "vendor"), str(ROOT)]
import reader
from v8_decoder import decode_record

if sys.platform == "win32":
    import msvcrt
else:
    import fcntl


# 读取并解码 Chrome 存储中的生词记录，保留最新版本。
def words(chrome_profile):
    latest = {}
    for x in reader.read(chrome_profile):
        i = x.record
        if i.key.startswith(b"\x00\x01\x01\x01"):
            if i.key not in latest or latest[i.key].sequence_number < i.sequence_number:
                latest[i.key] = i
    rows = []
    for record in latest.values():
        if not record.record_type:
            continue
        index = len(rows) + 1
        try:
            row = decode_record(record.value)
        except ValueError as exc:
            raise ValueError(f"第 {index} 条 Chrome 生词解码失败：{exc}") from None
        if rows and type(row["date"]) is not type(rows[0]["date"]):
            raise ValueError(f"第 {index} 条生词 date 类型与其他记录不一致")
        rows.append(row)
    return rows


# 发送本地 AnkiConnect 请求，并在响应出错时抛出异常。
def api(action, **params):
    req = Request(
        "http://127.0.0.1:8765",
        json.dumps(dict(action=action, params=params, version=6)).encode(),
    )
    with build_opener(ProxyHandler({})).open(req, timeout=30) as f:
        r = json.load(f)
    error = r["error"]
    if error:
        if isinstance(error, list):
            error = "；".join(dict.fromkeys(str(item) for item in error if item))
        if "cannot create note for unknown reason" in str(error):
            raise RuntimeError("Anki 拒绝创建笔记，请检查 Saladict Word 的笔记类型和填空模板。")
        raise RuntimeError(error or "AnkiConnect 返回未知错误")
    return r["result"]


model = "Saladict Word"
MODEL_FIELDS = [
    "Date", "Text", "Translation", "Context", "ContextCloze",
    "Note", "Title", "Url", "Favicon", "Audio",
]
BASIC_CARD = {
    "Name": "Card 1",
    "Front": "<div>{{Text}}</div>",
    "Back": """{{FrontSide}}
<hr id="answer">
{{#Translation}}<div>{{Translation}}</div>{{/Translation}}
{{#Context}}<p>{{Context}}</p>{{/Context}}
{{#Note}}<p>{{Note}}</p>{{/Note}}
{{#Title}}<small>{{Title}}</small>{{/Title}}""",
}


# 查询现有笔记字段，供后续去重。
def existing():
    ids = api("findNotes", query='note:"Saladict Word"')
    fields = {}
    for j in range(0, len(ids), 200):
        batch = ids[j : j + 200]
        notes = api("notesInfo", notes=batch)
        if not isinstance(notes, list) or len(notes) != len(batch):
            raise RuntimeError("Anki 笔记查询结果不完整，请重试")
        expected = set(batch)
        for note in notes:
            nid = note.get("noteId")
            if nid not in expected:
                raise RuntimeError("Anki 返回的笔记编号与请求不一致")
            expected.remove(nid)
            fields[nid] = note["fields"]
    return fields


def check_target(profile, deck):
    if api("getActiveProfile") != profile:
        raise RuntimeError("Anki 用户不匹配")
    decks = api("deckNames")
    if not isinstance(decks, list) or deck not in decks:
        raise RuntimeError("Anki 用户或牌组不匹配")


def ensure_model(profile, deck):
    names = api("modelNames")
    if not isinstance(names, list) or not names or not all(
        isinstance(name, str) and name.strip() for name in names
    ):
        raise RuntimeError("无法确认 Anki 笔记类型列表，请检查当前用户后重试")
    creating = model not in names
    if creating:
        if any(name.strip().casefold() == model.casefold() for name in names):
            raise RuntimeError(f"请在「管理笔记类型」中核对 {model} 的大小写和空格")
        check_target(profile, deck)
        try:
            api(
                "createModel",
                modelName=model,
                inOrderFields=MODEL_FIELDS,
                cardTemplates=[BASIC_CARD],
                isCloze=False,
            )
        except (RuntimeError, OSError) as exc:
            raise RuntimeError(f"创建 {model} 未确认，请检查「管理笔记类型」后重试。{exc}") from None
        check_target(profile, deck)

    fields = api("modelFieldNames", modelName=model)
    if not isinstance(fields, list) or not all(isinstance(f, str) for f in fields):
        raise RuntimeError(f"无法确认 {model} 的字段，请检查「管理笔记类型」")
    missing = [field for field in MODEL_FIELDS if field not in fields]
    if missing:
        raise RuntimeError(f"请在「工具 → 管理笔记类型 → {model} → 字段」补齐 {'、'.join(missing)} 后重试")
    if creating and fields != MODEL_FIELDS:
        raise RuntimeError(f"新建的 {model} 字段顺序异常，请核对 Date 是否位于首位")
    models = api("findModelsByName", modelNames=[model])
    if not isinstance(models, list) or len(models) != 1 or not isinstance(models[0], dict):
        raise RuntimeError(f"无法确认 {model} 的笔记类型")
    info = models[0]
    kind = info.get("type")
    if info.get("name") != model or type(kind) is not int or kind not in (0, 1):
        raise RuntimeError(f"无法识别 {model} 的笔记类型")
    if kind == 1:
        templates = info.get("tmpls")
        if not isinstance(templates, list) or not templates or not isinstance(templates[0], dict):
            raise RuntimeError(f"无法读取 {model} 的填空模板")
        front = templates[0].get("qfmt")
        if not isinstance(front, str) or not re.search(
            r"{{\s*(?:[^{}:]+:)*cloze:(?:[^{}:]+:)*ContextCloze\s*}}", front
        ):
            raise RuntimeError("请在 Saladict Word 填空卡正面模板中使用 {{cloze:ContextCloze}}")
    return kind == 1


def clean(s):
    escaped = html.escape(s or "").replace("\n", "<br>")
    # Literal cloze examples from the source must render as text.
    return re.sub(r"\{\{(?=c\d+::)", "&#123;{", escaped)


# 按日期和单词去重，构造待导入的 Saladict 笔记。
def plan(rows, old, deck, *, is_cloze=False):
    dates = {n["Date"]["value"] for n in old}
    texts = {html.unescape(n["Text"]["value"]).strip().casefold() for n in old}
    out = []
    for x in sorted(rows, key=lambda x: x["date"], reverse=True):
        d = str(x["date"])
        t = x["text"].strip()
        k = t.casefold()
        if not t or d in dates or k in texts:
            continue
        dates.add(d)
        texts.add(k)
        c = clean(x.get("context"))
        w = clean(t)
        context_cloze = c
        if is_cloze:
            cl = "{{c1::" + w + "}}"
            context_cloze = c.replace(w, cl, 1) if w in c else cl + " " + c
        fields = dict(
            Date=d,
            Text=w,
            Translation=clean(x.get("trans")),
            Context=c,
            ContextCloze=context_cloze,
            Note=clean(x.get("note")),
            Title=clean(x.get("title")),
            Url=clean(x.get("url")),
            Favicon="",
            Audio="",
        )
        out.append(
            dict(
                deckName=deck,
                modelName=model,
                fields=fields,
                tags=["Saladict"],
                options={"allowDuplicate": False},
            )
        )
    return out


def main(profile, chrome_profile, deck):
    for name in (profile, deck):
        if not isinstance(name, str) or not name.strip() or not name.isprintable():
            raise ValueError("Anki 用户和牌组必须是非空可打印字符串")
    reader.validate_profile(chrome_profile)
    state = ROOT / "user_files"
    state.mkdir(exist_ok=True)
    with (state / "sync.lock").open("a+b") as lock:
        try:
            if sys.platform == "win32":
                lock.seek(0)
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            if exc.errno not in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
                raise
            raise RuntimeError("已有同步任务正在运行") from None
        sync_notes(profile, chrome_profile, deck)


def sync_notes(profile, chrome_profile, deck):
    rows = words(chrome_profile)
    if not rows:
        raise RuntimeError(f"未读到生词，请确认 Chrome {chrome_profile} 生词本")
    for _ in range(60):
        try:
            api("version")
            break
        except OSError:
            time.sleep(1)
    else:
        raise RuntimeError("AnkiConnect 未就绪，请检查 Anki 窗口")
    check_target(profile, deck)
    is_cloze = ensure_model(profile, deck)
    before = existing()
    todo = plan(rows, before.values(), deck, is_cloze=is_cloze)
    written = {}
    for j in range(0, len(todo), 50):
        batch = todo[j : j + 50]
        check_target(profile, deck)
        result = api("addNotes", notes=batch)
        if not isinstance(result, list) or len(result) != len(batch):
            raise RuntimeError("部分卡片未写入，请检查后重试")
        for nid, note in zip(result, batch):
            if type(nid) is not int or nid <= 0 or nid in before or nid in written:
                raise RuntimeError("部分卡片未写入或返回编号异常，请检查后重试")
            written[nid] = note["fields"]

    check_target(profile, deck)
    after = existing()
    # Anki may normalize Unicode on save. Verify the exact note returned for each write.
    for nid, fields in written.items():
        stored = after.get(nid, {})
        for key, value in fields.items():
            actual = stored.get(key, {}).get("value")
            if not isinstance(actual, str) or unicodedata.normalize(
                "NFC", actual
            ) != unicodedata.normalize("NFC", value):
                raise RuntimeError(f"写入核验失败：笔记 {nid} 的 {key} 字段不一致")
    if plan(rows, after.values(), deck, is_cloze=is_cloze):
        raise RuntimeError("写入核验失败")
    print(
        f"本地 Anki 已核对 {len(rows)} 条，新增 {len(todo)} 条，跳过 {len(rows)-len(todo)} 条。",
        flush=True,
    )
    print("保留原本已打开的 Anki。")


def parse_selection(pairs):
    selection = dict(pairs)
    if len(pairs) != 3 or selection.keys() != {"profile", "chrome_profile", "deck"}:
        raise ValueError("同步参数必须且只能包含 profile、chrome_profile、deck 各一次")
    return selection


if __name__ == "__main__":
    if (
        sys.implementation.name != "cpython"
        or not (
            (sys.platform == "darwin" and platform.machine() == "arm64")
            or (sys.platform == "win32" and sysconfig.get_platform() == "win-amd64")
        )
        or not (3, 9) <= sys.version_info[:2] <= (3, 14)
    ):
        sys.exit("需要 macOS arm64 或 Windows x64 CPython 3.9–3.14")
    if sys.argv[1:] == ["--check-runtime"]:
        # The menu defers the LevelDB import. Check its native library before selecting Python.
        from dfindexeddb.leveldb import record

        print("ready")
        sys.exit(0)
    if sys.argv[1:] != ["--sync"]:
        sys.exit("仅支持 --check-runtime 或 --sync")
    try:
        selection = json.load(sys.stdin, object_pairs_hook=parse_selection)
        if not isinstance(selection, dict):
            raise ValueError("同步参数必须是 JSON 对象")
        main(**selection)
    except Exception as e:
        # The already-loaded Anki menu supplies the error heading.
        print(str(e)[:180] or type(e).__name__)
        sys.exit(1)
