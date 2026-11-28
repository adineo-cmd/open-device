#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: synthetic fixtures only, built from measured layout
facts. No proprietary bytes are embedded; every payload here is generated."""
import hashlib
import os
import struct

ELF_MAGIC = b"\x7fELF"
DIGEST_SIZE = 48


def segment(index, size):
    seed = ("tz-pil-segment-%02d" % index).encode("ascii")
    out = bytearray()
    counter = 0
    while len(out) < size:
        out.extend(hashlib.sha256(seed + struct.pack("<I", counter)).digest())
        counter += 1
    return bytes(out[:size])


def build_stem(directory, name, cls, machine, phnum, table_offset):
    segments = [segment(i, 64 + i * 37) for i in range(phnum)]
    phsize = 32 if cls == 1 else 56
    ehsize = 52 if cls == 1 else 64
    phoff = ehsize
    header = bytearray(phoff + phnum * phsize)
    header[:4] = ELF_MAGIC
    header[4] = cls
    header[5] = 1
    header[6] = 1
    if cls == 1:
        struct.pack_into("<HHIIIIIHHHHHH", header, 16, 3, machine, 1, 0,
                         phoff, 0, 0, ehsize, phsize, phnum, 0, 0, 0)
    else:
        struct.pack_into("<HHIQQQIHHHHHH", header, 16, 3, machine, 1, 0,
                         phoff, 0, 0, ehsize, phsize, phnum, 0, 0, 0)
    for i in range(phnum):
        off = phoff + i * phsize
        flags = (2 << 24) if i == 1 else 6
        if cls == 1:
            struct.pack_into("<IIIIIIII", header, off, 0, 0x1000 * i,
                             0x1000 * i, 0, len(segments[i]), 0, flags, 0x1000)
        else:
            struct.pack_into("<IIQQQQQQ", header, off, 0, flags, 0x1000 * i,
                             0, 0, len(segments[i]), len(segments[i]), 0x1000)
    mdt = bytearray(table_offset + phnum * DIGEST_SIZE)
    mdt[:len(header)] = header
    for i, data in enumerate(segments):
        digest = hashlib.sha384(data).digest()
        if i == 1:
            digest = bytes(DIGEST_SIZE)
        struct.pack_into("<48s", mdt, table_offset + i * DIGEST_SIZE, digest)
    stem_dir = os.path.join(directory, name)
    os.makedirs(stem_dir, exist_ok=True)
    with open(os.path.join(stem_dir, name + ".mdt"), "wb") as handle:
        handle.write(mdt)
    for i, data in enumerate(segments):
        with open(os.path.join(stem_dir, name + ".b%02d" % i), "wb") as handle:
            handle.write(data)
    return {"name": name, "cls": cls, "machine": machine,
            "phnum": phnum, "table_offset": table_offset,
            "segments": segments}


def build_fixture(directory):
    return {
        "arm": build_stem(directory, "hdcp1", 1, 40, 8, 0x1dc),
        "aarch64": build_stem(directory, "soter64", 2, 183, 8, 0x2a8),
        "six": build_stem(directory, "cmnlib64", 2, 183, 6, 0x2b0),
    }
