# SPDX-License-Identifier: AGPL-3.0-or-later
"""LevelDB Zstandard decoder using the bundled, Python-independent C library."""

import sys
from ctypes import CDLL, c_char_p, c_size_t, c_uint, c_ulonglong, c_void_p, create_string_buffer
from pathlib import Path


_MAX_OUTPUT = 64 * 1024 * 1024
_UNKNOWN = (1 << 64) - 1
_DST_TOO_SMALL = 70  # ZSTD_error_dstSize_tooSmall, zstd_errors.h
_suffix = "dll" if sys.platform == "win32" else "dylib"
_lib = CDLL(str(Path(__file__).resolve().with_name(f"libzstd.1.5.7.{_suffix}")))
_lib.ZSTD_getFrameContentSize.argtypes = [c_char_p, c_size_t]
_lib.ZSTD_getFrameContentSize.restype = c_ulonglong
_lib.ZSTD_decompress.argtypes = [c_void_p, c_size_t, c_char_p, c_size_t]
_lib.ZSTD_decompress.restype = c_size_t
_lib.ZSTD_getErrorCode.argtypes = [c_size_t]
_lib.ZSTD_getErrorCode.restype = c_uint
_lib.ZSTD_getErrorName.argtypes = [c_size_t]
_lib.ZSTD_getErrorName.restype = c_char_p


def decompress(data: bytes) -> bytes:
    size = _lib.ZSTD_getFrameContentSize(data, len(data))
    if size == _UNKNOWN - 1:
        raise ValueError("Zstandard 数据头无效")
    # Streaming frames can omit the original size. Grow only on a capacity error.
    capacity = 65536 if size == _UNKNOWN else size
    while capacity <= _MAX_OUTPUT:
        output = create_string_buffer(capacity)
        result = _lib.ZSTD_decompress(output, capacity, data, len(data))
        error = _lib.ZSTD_getErrorCode(result)
        if not error:
            return output[:result]
        if error != _DST_TOO_SMALL:
            raise ValueError("Zstandard 解压失败：" + _lib.ZSTD_getErrorName(result).decode())
        if capacity == _MAX_OUTPUT:
            break
        capacity = min(_MAX_OUTPUT, max(65536, capacity * 2))
    raise ValueError("Zstandard 数据块解压超过 64 MiB")
