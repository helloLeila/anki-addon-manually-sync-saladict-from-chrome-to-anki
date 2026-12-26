# SPDX-License-Identifier: AGPL-3.0-or-later
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from aqt import mw
from aqt.qt import (
    QAction, QComboBox, QDialog, QDialogButtonBox, QFormLayout, QHBoxLayout,
    QLabel, QPushButton, Qt,
)
from aqt.utils import showInfo, showWarning

from .reader import available_profiles

ROOT = Path(__file__).resolve().parent
PYTHON_FLAGS = ("-I", "-S", "-B", "-X", "utf8")
VERSIONS = ("3.13", "3.14", "3.12", "3.11", "3.10", "3.9")


def windows_candidates(executable, versions):
    import winreg

    yield executable.with_name("python.exe")
    yield Path(sys.base_prefix) / "python.exe"
    for version in versions:
        key = rf"Software\Python\PythonCore\{version}\InstallPath"
        for hive in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
            try:
                with winreg.OpenKey(hive, key) as entry:
                    directory = winreg.QueryValueEx(entry, "")[0]
            except OSError:
                continue
            if isinstance(directory, str) and Path(directory).is_absolute():
                yield Path(directory) / "python.exe"
    for directory in os.get_exec_path():
        path = Path(directory)
        if path.is_absolute() and path.name.casefold() != "windowsapps":
            yield path / "python.exe"


def python_candidates():
    executable = Path(sys.executable).resolve()
    frameworks = executable.parent.parent / "Frameworks/Python.framework/Versions"
    host = f"{sys.version_info.major}.{sys.version_info.minor}"
    versions = sorted(VERSIONS, key=lambda version: version != host)
    if sys.platform == "win32":
        yield from windows_candidates(executable, versions)
        return
    for version in versions:
        yield frameworks / version / "bin" / f"python{version}"
    for version in versions:
        name = f"python{version}"
        yield Path(sys.base_prefix) / "bin" / name
    if executable.name in ("python", "python3", f"python{host}"):
        yield executable
    for version in VERSIONS:
        name = f"python{version}"
        yield Path("/Library/Frameworks/Python.framework/Versions") / version / "bin" / name
        yield Path("/opt/homebrew/bin") / name
        yield Path("/usr/local/bin") / name
    for version in (*VERSIONS, "3"):
        name = f"python{version}"
        found = shutil.which(name)
        if found:
            yield Path(found)
    # Check an already installed interpreter directly, bypassing macOS installer shims.
    tools = Path("/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework")
    yield tools / "Versions/Current/bin/python3"


def run_sync(selection):
    if (platform.system(), platform.machine().lower()) not in {
        ("Darwin", "arm64"), ("Windows", "amd64"), ("Windows", "x86_64")
    }:
        raise RuntimeError("此版本支持 Apple Silicon Mac 和 Windows x64")
    flags = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
    seen = set()
    for candidate in python_candidates():
        try:
            path = candidate.resolve(strict=True)
            if path in seen or not path.is_file() or path.parent == Path("/usr/bin"):
                continue
            seen.add(path)
            command = [str(path), *PYTHON_FLAGS, str(ROOT / "sync.py")]
            probe = subprocess.run(
                [*command, "--check-runtime"], cwd=ROOT, capture_output=True, timeout=8,
                creationflags=flags,
            )
        except (OSError, RuntimeError, subprocess.TimeoutExpired):
            continue
        if probe.returncode or probe.stdout.strip() != b"ready":
            continue
        # After the first real attempt, propagate any failure without retrying writes.
        return subprocess.run(
            [*command, "--sync"], input=json.dumps(selection), cwd=ROOT,
            capture_output=True, encoding="utf-8", errors="replace", timeout=180,
            creationflags=flags,
        )
    raise RuntimeError("未找到可加载插件依赖的 CPython 3.9–3.14，请检查解释器架构和随包动态库")


def choose_target():
    if not mw.col or not mw.pm.name:
        raise RuntimeError("请先在 Anki 中打开要同步的用户。")
    profile = mw.pm.name
    dialog = QDialog(mw)
    dialog.setWindowTitle("同步沙拉生词")
    dialog.setMinimumWidth(420)
    form = QFormLayout(dialog)

    account = QHBoxLayout()
    name = QLabel(profile)
    name.setTextFormat(Qt.TextFormat.PlainText)
    account.addWidget(name, 1)
    switch = QPushButton("切换用户…")
    switch.setAutoDefault(False)
    switch.clicked.connect(lambda: dialog.done(2))
    account.addWidget(switch)
    form.addRow("Anki 用户", account)

    chrome = QComboBox()
    chrome.addItems(available_profiles())
    chrome.setPlaceholderText("选择 Chrome 配置" if chrome.count() else "未找到沙拉生词本")
    if chrome.count() != 1:
        chrome.setCurrentIndex(-1)
    form.addRow("Chrome 配置", chrome)

    decks = QComboBox()
    ordinary_decks = mw.col.decks.all_names_and_ids(include_filtered=False)
    decks.addItems([deck.name for deck in ordinary_decks])
    if decks.count():
        decks.setCurrentIndex(0)
    else:
        decks.setPlaceholderText("没有可用的普通牌组")
    form.addRow("目标牌组", decks)
    notice = QLabel(
        "开始同步后会读取整个生词本。例句、笔记、网页标题和完整网址会随新词写入 Anki，"
        "并可能随 Anki 云同步上传到 AnkiWeb。"
    )
    notice.setWordWrap(True)
    form.addRow(notice)
    if not chrome.count():
        form.addRow(QLabel("请先在 Chrome 的沙拉查词中收藏生词，再重新打开此窗口。"))
    if not decks.count():
        form.addRow(QLabel("请先在当前用户下创建一个普通牌组。"))

    buttons = QDialogButtonBox()
    start = buttons.addButton("开始同步", QDialogButtonBox.ButtonRole.AcceptRole)
    buttons.addButton("取消", QDialogButtonBox.ButtonRole.RejectRole)
    buttons.accepted.connect(dialog.accept)
    buttons.rejected.connect(dialog.reject)
    form.addRow(buttons)

    def update_button():
        start.setEnabled(chrome.currentIndex() >= 0 and decks.currentIndex() >= 0)

    chrome.currentIndexChanged.connect(update_button)
    decks.currentIndexChanged.connect(update_button)
    update_button()
    result = dialog.exec()
    if result == 2:
        mw.form.actionSwitchProfile.trigger()
        return None
    if not result:
        return None
    if not mw.col or mw.pm.name != profile:
        raise RuntimeError("Anki 用户已切换，请重新选择同步目标。")
    return {"profile": profile, "chrome_profile": chrome.currentText(), "deck": decks.currentText()}


def start_sync():
    try:
        selection = choose_target()
    except Exception as exc:
        showWarning(f"无法选择同步目标：{exc}")
        return
    if not selection:
        return
    action.setEnabled(False)

    def finished(future):
        action.setEnabled(True)
        try:
            result = future.result()
            message = result.stdout.strip()
            if result.returncode:
                message = (message + "\n" + result.stderr).strip() or f"进程退出码 {result.returncode}"
                showWarning("同步未完成：\n" + message[:2000])
            else:
                if mw.col and mw.pm.name == selection["profile"]:
                    mw.reset()
                showInfo(message or "同步完成。")
        except Exception as exc:
            showWarning("同步未完成：\n" + str(exc))

    try:
        mw.taskman.run_in_background(lambda: run_sync(selection), finished, uses_collection=False)
    except Exception as exc:
        action.setEnabled(True)
        showWarning("同步未完成：\n" + str(exc))


action = QAction("同步沙拉生词", mw)
action.triggered.connect(start_sync)
mw.form.menuTools.addAction(action)
