# SPDX-License-Identifier: AGPL-3.0-or-later
"""Decode the Chrome IndexedDB / V8 subset used by Saladict records."""

import math
import struct
from datetime import datetime, timedelta, timezone

import snappy


MAX_BYTES = 16 * 1024 * 1024
UNDEFINED = object()
TEXT_FIELDS = ("context", "trans", "note", "title", "url")


class Decoder:
    def __init__(self, data):
        self.data = data
        self.pos = 0
        self.remaining_values = 100_000

    def take(self, size):
        end = self.pos + size
        if end > len(self.data):
            raise ValueError(f"偏移 {self.pos} 数据截断或长度无效")
        start = self.pos
        self.pos = end
        return self.data[start:end]

    def uint(self, bits=32):
        value = 0
        for shift in range(0, bits, 7):
            byte = self.take(1)[0]
            value |= (byte & 127) << shift
            if byte < 128:
                if value >= 1 << bits or (shift and byte == 0):
                    break
                return value
        raise ValueError(f"偏移 {self.pos} 变长整数无效")

    def tag(self):
        # V8 inserts padding before two-byte strings for alignment.
        tag = self.take(1)
        while tag == b"\0":
            tag = self.take(1)
        return tag

    def value(self, depth=0):
        if depth > 32 or self.remaining_values <= 0:
            raise ValueError("V8 嵌套深度或元素数量超限")
        self.remaining_values -= 1
        tag = self.tag()
        if tag == b"o":
            return self.properties(depth)
        if tag == b"A":
            size = self.uint()
            if size > self.remaining_values:
                raise ValueError("V8 数组过长")
            items = []
            for _ in range(size):
                item = self.value(depth + 1)
                items.append(None if item is UNDEFINED else item)
            if self.tag() != b"$" or self.uint() != 0 or self.uint() != size:
                raise ValueError("V8 数组包含附加属性或长度不符")
            return items
        if tag in (b'"', b"c", b"S"):
            encoding = {b'"': "latin-1", b"c": "utf-16-le", b"S": "utf-8"}[tag]
            return self.take(self.uint()).decode(encoding)
        if tag == b"I":
            encoded = self.uint()
            return (encoded >> 1) ^ -(encoded & 1)
        if tag == b"U":
            return self.uint()
        if tag in (b"N", b"D"):
            number = struct.unpack("<d", self.take(8))[0]
            if not math.isfinite(number):
                raise ValueError("V8 数值非有限")
            if tag == b"D":
                if not number.is_integer():
                    raise ValueError("V8 Date 毫秒数无效")
                try:
                    instant = datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(milliseconds=int(number))
                except OverflowError:
                    raise ValueError("V8 Date 超出支持范围") from None
                return instant.isoformat(timespec="milliseconds").replace("+00:00", "Z")
            # Match JSON.stringify for integral doubles, especially epoch milliseconds.
            if number.is_integer() and abs(number) < 1e21:
                if abs(number) >= 2**53:
                    raise ValueError("V8 整数超出安全精度范围")
                return int(number)
            return number
        if tag == b"_":
            return UNDEFINED
        if tag == b"0":
            return None
        if tag in (b"T", b"F"):
            return tag == b"T"
        raise ValueError(f"偏移 {self.pos - 1} 不支持的 V8 标签 0x{tag.hex()}")

    def properties(self, depth):
        result = {}
        keys = set()
        while self.tag() != b"{":
            self.pos -= 1
            key = self.value(depth + 1)
            if type(key) is int:
                key = str(key)
            if not isinstance(key, str) or key in keys:
                raise ValueError("V8 对象属性名无效或重复")
            keys.add(key)
            value = self.value(depth + 1)
            if value is not UNDEFINED:
                result[key] = value
        if self.uint() != len(keys):
            raise ValueError("V8 对象属性数量不符")
        return result


def decode_record(data):
    record = Decoder(data)
    record.uint(64)  # IndexedDB record version
    payload = data[record.pos:]
    if payload.startswith(b"\xff\x11\x02"):
        compressed = payload[3:]
        size = Decoder(compressed).uint()
        if size > MAX_BYTES:
            raise ValueError("Snappy 解压长度超过 16 MiB")
        try:
            payload = snappy.decompress(compressed)
        except snappy.UncompressError:
            raise ValueError("Snappy 压缩记录损坏") from None
        if len(payload) != size:
            raise ValueError("Snappy 解压长度不符")
    if len(payload) > MAX_BYTES:
        raise ValueError("单条生词超过 16 MiB")
    decoder = Decoder(payload)
    if decoder.take(3) != b"\xff\x15\xfe":
        raise ValueError("不支持的 Chrome 数据头，要求 Blink 21")
    if decoder.take(12) != bytes(12):
        raise ValueError("不支持带附加尾部数据的 Chrome 记录")
    if decoder.take(1) != b"\xff":
        raise ValueError("缺少 V8 版本标记")
    version = decoder.uint()
    # V8 16 widens ArrayBuffer and view sizes. We reject those tags in both versions.
    if version not in (15, 16):
        raise ValueError(f"不支持 V8 版本 {version}，支持版本 15 和 16")
    row = decoder.value()
    if decoder.pos != len(payload):
        raise ValueError("V8 对象后存在未解析数据")
    if not isinstance(row, dict) or not isinstance(row.get("text"), str):
        raise ValueError("生词对象缺少 text 或类型错误")
    date = row.get("date")
    if type(date) is not int and not (isinstance(date, str) and date.strip()):
        raise ValueError("生词 date 必须为整数或非空字符串")
    for field in TEXT_FIELDS:
        if row.get(field) is not None and not isinstance(row[field], str):
            raise ValueError(f"生词 {field} 必须为字符串或空值")
    return row
