# SPDX-License-Identifier: AGPL-3.0-or-later
"""Decode raw Snappy blocks (without stream framing)."""

_MAX_OUTPUT = 64 * 1024 * 1024


class UncompressError(ValueError):
    """Invalid raw block or decompressed size above the safety limit."""


def decompress(data: bytes) -> bytes:
    if not isinstance(data, bytes):
        raise TypeError("expected bytes")

    size = 0
    pos = 0
    for shift in range(0, 35, 7):
        if pos == len(data):
            raise UncompressError("truncated length")
        octet = data[pos]
        pos += 1
        size |= (octet & 127) << shift
        if octet < 128:
            break
    else:
        raise UncompressError("invalid length varint")
    if size > _MAX_OUTPUT:
        raise UncompressError("output exceeds 64 MiB")

    output = bytearray()
    while pos < len(data):
        remaining = size - len(output)
        if not remaining:
            raise UncompressError("trailing data")
        tag = data[pos]
        pos += 1
        kind = tag & 3
        if kind == 0:
            length = (tag >> 2) + 1
            if length > 60:
                width = length - 60
                if pos + width > len(data):
                    raise UncompressError("truncated literal length")
                length = int.from_bytes(data[pos:pos + width], "little") + 1
                pos += width
            if length > remaining or pos + length > len(data):
                raise UncompressError("invalid literal length")
            output.extend(data[pos:pos + length])
            pos += length
            continue

        width = 1 << (kind - 1)
        if pos + width > len(data):
            raise UncompressError("truncated copy offset")
        offset = int.from_bytes(data[pos:pos + width], "little")
        pos += width
        if kind == 1:
            offset |= (tag & 0xE0) << 3
            length = 4 + ((tag >> 2) & 7)
        else:
            length = 1 + (tag >> 2)
        if not 0 < offset <= len(output) or length > remaining:
            raise UncompressError("invalid copy offset or length")

        # Overlapping copies repeat the preceding offset bytes periodically.
        start = len(output) - offset
        pattern = output[start:start + length]
        if length > offset:
            pattern *= (length + offset - 1) // offset
        output.extend(pattern[:length])

    if len(output) != size:
        raise UncompressError("incomplete output")
    return bytes(output)
