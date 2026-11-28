#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: synthetic fixtures only, built from measured layout
facts. No proprietary bytes are embedded; every payload here is generated."""
import hashlib
import os
import struct
import sys

ELF_MAGIC = b"\x7fELF"


def make_segment(index, size):
    seed = ("segment-%02d" % index).encode("ascii")
    out = bytearray()
    counter = 0
    while len(out) < size:
        out.extend(hashlib.sha256(seed + struct.pack("<I", counter)).digest())
        counter += 1
    return bytes(out[:size])


def make_hash_segment(digests):
    table_len = len(digests) * 48
    header = bytearray(0x120)
    struct.pack_into("<I", header, 0x04, 7)
    struct.pack_into("<I", header, 0x08, 24)
    struct.pack_into("<I", header, 0x10, 0xE0)
    struct.pack_into("<I", header, 0x14, table_len)
    struct.pack_into("<I", header, 0x30, 4)
    struct.pack_into("<I", header, 0x38, 3)
    struct.pack_into("<I", header, 0x40, 3)
    struct.pack_into("<I", header, 0x48, 1)
    struct.pack_into("<I", header, 0x50, 0xA018)
    struct.pack_into("<I", header, 0xC8, 0x289)
    struct.pack_into("<I", header, 0xCC, 1)
    struct.pack_into("<I", header, 0x11C, 0x155A56)
    body = bytearray()
    for digest in digests:
        if len(digest) != 48:
            raise ValueError("digest must be 48 bytes")
        body.extend(digest)
    return bytes(header) + bytes(body)


def make_header_block(phdrs):
    blob = bytearray(52 + 32 * len(phdrs))
    blob[0:16] = ELF_MAGIC + b"\x01\x01\x01\x00" + b"\x00" * 8
    struct.pack_into("<HHIIIIIHHHHHH", blob, 16,
                     2, 1, 1, 0x9E580000, 52, 0, 5, 52, 32,
                     len(phdrs), 0, 0, 0)
    for i, phdr in enumerate(phdrs):
        struct.pack_into("<8I", blob, 52 + 32 * i, *phdr)
    return bytes(blob)


def build_fixture(directory, load_segments=1):
    os.makedirs(directory, exist_ok=True)
    segments = [make_segment(i, 64 + 16 * i) for i in range(load_segments)]
    phnum = 2 + load_segments
    header_len = 52 + 32 * phnum
    phdrs = [(0, 0, 0, 0, header_len, 0, 0x07000000, 0)]
    offset = header_len
    for data in segments:
        phdrs.append((1, offset, 0x9E580000, 0x9E580000, len(data),
                      len(data), 0x9000007, 1))
        offset += len(data)
    phdrs.append((0, 0x17000, 0, 0, 0, 0, 0x02000000, 4096))
    b00 = make_header_block(phdrs)
    digests = [hashlib.sha384(b00).digest()]
    digests.extend(hashlib.sha384(data).digest() for data in segments)
    digests.append(bytes(48))
    hash_segment = make_hash_segment(digests)
    phdrs[-1] = (0, 0x17000, 0, 0, len(hash_segment), len(hash_segment),
                 0x02000000, 4096)
    b00 = make_header_block(phdrs)
    digests = [hashlib.sha384(b00).digest()]
    digests.extend(hashlib.sha384(data).digest() for data in segments)
    digests.append(bytes(48))
    hash_segment = make_hash_segment(digests)
    mdt = b00 + hash_segment
    paths = {}
    for i, data in enumerate(segments):
        name = "adsp_dtb.b%02d" % (i + 1)
        path = os.path.join(directory, name)
        with open(path, "wb") as handle:
            handle.write(data)
        paths[name] = path
    extra = {"adsp_dtb.mdt": mdt, "adsp_dtb.hash": hash_segment,
             "adsp_dtb.b00": b00}
    for name, data in extra.items():
        path = os.path.join(directory, name)
        with open(path, "wb") as handle:
            handle.write(data)
        paths[name] = path
    return paths


def main(argv):
    if len(argv) != 2:
        raise SystemExit("usage: make_mdt_fixture.py DIRECTORY")
    for name, path in sorted(build_fixture(argv[1]).items()):
        print(name, os.path.getsize(path), path)


if __name__ == "__main__":
    main(sys.argv)
