# SPDX-License-Identifier: AGPL-3.0-or-later
import os
import shutil
import stat
import sys
import tempfile
from pathlib import Path


DATABASE = "chrome-extension_cdonnmffkdaoajfknoeeecmchibpmkmg_0.indexeddb.leveldb"


def _chrome_root():
    if sys.platform == "win32":
        local = Path(os.environ.get("LOCALAPPDATA", ""))
        if not local.is_absolute():
            raise RuntimeError("无法定位 Windows 本地应用数据目录 LOCALAPPDATA")
        return local / "Google/Chrome/User Data"
    return Path.home() / "Library/Application Support/Google/Chrome"


def validate_profile(chrome_profile):
    if (
        not isinstance(chrome_profile, str)
        or not chrome_profile.strip()
        or not chrome_profile.isprintable()
        or chrome_profile in (".", "..")
        or "/" in chrome_profile
        or "\\" in chrome_profile
        or (sys.platform == "win32" and (":" in chrome_profile or chrome_profile.endswith((" ", "."))))
    ):
        raise ValueError("Chrome 配置必须是单个目录名")


def _is_link(path):
    if sys.platform == "win32":
        return bool(path.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)
    return path.is_symlink()


def _database(chrome_profile):
    validate_profile(chrome_profile)
    path = _chrome_root()
    for component in (chrome_profile, "IndexedDB", DATABASE):
        path = path / component
        if not path.is_dir() or _is_link(path):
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
        snapshot.mkdir()
        # Windows may deny access to Chrome's LOCK. Only copy actual record files.
        for path in source.iterdir():
            if path.suffix not in (".log", ".ldb"):
                continue
            if _is_link(path) or not path.is_file():
                raise ValueError("沙拉生词数据库记录文件无效或包含链接")
            shutil.copyfile(path, snapshot / path.name)
        return [
            item
            for path in snapshot.iterdir()
            if path.suffix in (".log", ".ldb") and path.is_file()
            for item in record.LevelDBRecord.FromFile(path)
        ]
