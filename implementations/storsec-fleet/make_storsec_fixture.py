#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: synthetic fixture only. No proprietary bytes are
copied; DER-like headers use invented content, and the ELF geometry mirrors
only measured structural facts."""
import os
import struct


def der_len(n):
    if n < 0x80:
        return bytes([n])
    body = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return bytes([0x80 | len(body)]) + body


def fake_cert(seed):
    inner = (b"\x02\x01\x01" + bytes([0x30, 0x00])
             + b"\x06\x09\x2a\x86\x48\x86\xf7\x0d\x01\x01\x0a"
             + bytes([(seed * 37) & 0xFF]) * 96)
    body = b"\xa0\x03\x02\x01\x02" + inner
    tbs = b"\x30\x82\x00" + bytes([len(body)]) + body
    return b"\x30\x82\x00" + bytes([len(tbs)]) + tbs


def build_fixture(directory):
    buf = bytearray(6 * 4096)
    struct.pack_into("<16sHHIIIIIHHHHHH", buf, 0,
                     b"\x7fELF\x01\x01\x01" + bytes(9), 3, 40, 1, 0, 52, 0,
                     0x05000000, 52, 32, 8, 0, 0, 0)
    phdrs = [
        (0, 0, 0, 0, 0, 117440512, 0, 0),
        (0, 0x1000, 0x6000, 0x6000, 6696, 8192, 0, 4096),
        (1, 0x3000, 0, 0, 5000, 5000, 5, 4),
        (1, 0x44EC, 0x2000, 0x2000, 128, 67108870, 0x3000, 4),
        (1, 0x456C, 0x3000, 0x3000, 600, 6, 0x4000, 4),
        (1, 0x4890, 0x4000, 0x4000, 144, 6, 0x5000, 4),
        (2, 0x4920, 0x5000, 0x5000, 152, 6, 0x5000, 4),
        (1, 0x4920, 0x5000, 0x5000, 1600, 6, 0x5000, 4),
    ]
    for i, row in enumerate(phdrs):
        struct.pack_into("<8I", buf, 52 + i * 32, *row)
    pos = 0x1200
    for k in range(3):
        cert = fake_cert(k + 1)
        buf[pos:pos + len(cert)] = cert
        pos += len(cert)
    path = os.path.join(directory, "storsec.img")
    with open(path, "wb") as handle:
        handle.write(buf)
    return path


if __name__ == "__main__":
    import sys
    print(build_fixture(sys.argv[1]))
