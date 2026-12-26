import shutil
import tempfile
from pathlib import Path


DATABASE = "chrome-extension_cdonnmffkdaoajfknoeeecmchibpmkmg_0.indexeddb.leveldb"


def _chrome_root():
    return Path.home() / "Library/Application Support/Google/Chrome"


def validate_profile(chrome_profile):
    if (
        not isinstance(chrome_profile, str)
        or not chrome_profile.strip()
        or not chrome_profile.isprintable()
        or chrome_profile in (".", "..")
        or "/" in chrome_profile
        or "\\" in chrome_profile
    ):
        raise ValueError("Chrome 配置必须是单个目录名")


def _database(chrome_profile):
    validate_profile(chrome_profile)
    path = _chrome_root()
    for component in (chrome_profile, "IndexedDB", DATABASE):
        path = path / component
        if path.is_symlink() or not path.is_dir():
            return None
    return path


def available_profiles():
    root = _chrome_root()
    if not root.is_dir():
        return []
    profiles = []
    for path in root.iterdir():
        try:
            if _database(path.name) is not None:
                profiles.append(path.name)
        except (ValueError, OSError):
            continue
    return sorted(profiles)


def read(chrome_profile):
    source = _database(chrome_profile)
    if source is None:
        raise RuntimeError("所选 Chrome 配置中找不到可用的沙拉生词数据库")

    from dfindexeddb.leveldb import record

    with tempfile.TemporaryDirectory() as directory:
        snapshot = Path(directory) / source.name
        shutil.copytree(source, snapshot, symlinks=True)
        if any(path.is_symlink() for path in snapshot.rglob("*")):
            raise ValueError("沙拉生词数据库包含符号链接")
        # Metadata files such as MANIFEST and LOCK contain no word records.
        return [
            item
            for path in snapshot.iterdir()
            if path.suffix in (".log", ".ldb") and path.is_file()
            for item in record.LevelDBRecord.FromFile(path)
        ]
