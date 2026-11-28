#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: generated from format observations only. No proprietary
payload is copied, embedded, or committed; all bytes here are synthetic.
Deterministic fixture generator for dtb_probe.py tests."""
import hashlib
import os
import struct
import sys


def align4(n):
    return (n + 3) & ~3


def make_dtb(name="fixture-soc.dtb"):
    value = name.encode("ascii") + b"\x00"
    strings = b"compatible\x00"
    struct_blob = b"".join([
        struct.pack(">I", 1), b"\x00" * 4,
        struct.pack(">I", 1), b"soc\x00",
        struct.pack(">I", 3), struct.pack(">II", len(value), 0),
        value, b"\x00" * ((-len(value)) % 4),
        struct.pack(">I", 2), struct.pack(">I", 2),
        struct.pack(">I", 9),
    ])
    rsvmap = b"\x00" * 16
    off_struct = 56
    off_strings = off_struct + len(struct_blob)
    total = off_strings + len(strings)
    hdr = struct.pack(">10I", 0xD00DFEED, total, off_struct, off_strings,
                      40, 17, 16, 0, len(strings), len(struct_blob))
    return hdr + rsvmap + struct_blob + strings


def make_cfgl(dtb, dtb_name="default_process-milos-1.0-cdsp.dtb"):
    name = dtb_name.encode("ascii")
    first_off = 40 + 4 + align4(len(name)) + 8
    header = struct.pack("<10I", 0x4C474643, (1 << 16) | 2, first_off, 0,
                         first_off, len(dtb), 0x01000000, 0x009B0000, 0, 0)
    blob = bytearray(header)
    blob += struct.pack("<I", len(name)) + name
    blob += b"\x00" * (align4(len(name)) - len(name))
    blob += b"\x00" * 8
    assert len(blob) == first_off, (len(blob), first_off)
    return bytes(blob) + dtb


def make_b02(b00, b01):
    out = bytearray(3896)
    out[:8] = b"\x00\x00\x00\x00\x07\x00\x00\x00"
    out[8:16] = struct.pack("<I", 24) + b"\x00" * 4
    out[0x120:0x150] = hashlib.sha384(b00).digest()
    out[0x150:0x180] = hashlib.sha384(b01).digest()
    for i in range(0x218, len(out)):
        out[i] = 0xFF
    return bytes(out)


def make_mdt(b00, b01_len, b02):
    blob = bytearray(4044)
    blob[0:16] = b"\x7fELF\x01\x01\x01\x00" + b"\x00" * 8
    struct.pack_into("<HHIIIIIHHHHHH", blob, 16, 2, 1, 1, 0x9E500000,
                     52, 0, 5, 52, 32, 3, 0, 0, 0)
    phdrs = b"".join([
        struct.pack("<8I", 0, 0, 0, 0, 148, 0, 0x07000000, 0),
        struct.pack("<8I", 1, 0x94, 0x9E500000, 0x9E500000, b01_len,
                    b01_len, 0x09000007, 1),
        struct.pack("<8I", 0, 0x10000, 0, 0, len(b02), len(b02),
                    0x02000000, 4096),
    ])
    blob[52:52 + len(phdrs)] = phdrs
    blob[148:148 + len(b02)] = bytes(b02)
    return bytes(blob)


def write_fixture(directory):
    os.makedirs(directory, exist_ok=True)
    b01 = make_cfgl(make_dtb())
    blank = bytes(148)
    b00 = make_mdt(blank, len(b01), bytes(3896))[:148]
    b02 = make_b02(b00, b01)
    mdt = make_mdt(b00, len(b01), b02)
    out = {}
    for suffix, blob in (("b00", b00), ("b01", b01), ("b02", b02), ("mdt", mdt)):
        path = os.path.join(directory, "cdsp_dtb." + suffix)
        with open(path, "wb") as handle:
            handle.write(blob)
        out[suffix] = path
    return out


def main(argv):
    if len(argv) != 2:
        raise SystemExit("usage: make_dtb_fixture.py DIRECTORY")
    for suffix, path in sorted(write_fixture(argv[1]).items()):
        print(suffix, os.path.getsize(path), path)


if __name__ == "__main__":
    main(sys.argv)
