#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: derived only from measured byte facts and public GPL/BSD
sources (linux mdt_loader.c, mdt_loader.h, pil-squasher.c). No proprietary payload
is copied; fixtures are synthetic. stdlib only."""
import hashlib
import os
import struct
import sys

ELF_MAGIC = b"\x7fELF"
QCOM_MDT_TYPE_MASK = 7 << 24
QCOM_MDT_TYPE_HASH = 2 << 24
HASH_HEADER_SIZE = 24
DIGEST_SIZE = 48
DIGEST_TABLE_OFFSET = 0x120


class ProbeError(Exception):
    pass


def parse_elf32(buf):
    if len(buf) < 52 or buf[:4] != ELF_MAGIC:
        raise ProbeError("not an ELF file")
    if buf[4] != 1 or buf[5] != 1:
        raise ProbeError("not 32-bit little-endian ELF")
    (e_type, e_machine, e_version, e_entry, e_phoff, e_shoff, e_flags,
     e_ehsize, e_phentsize, e_phnum, _shentsize, _shnum,
     _shstrndx) = struct.unpack_from("<HHIIIIIHHHHHH", buf, 16)
    if e_phentsize != 32:
        raise ProbeError("unexpected e_phentsize %d" % e_phentsize)
    if e_phoff + e_phnum * 32 > len(buf):
        raise ProbeError("program header table past EOF")
    phdrs = []
    for i in range(e_phnum):
        p = struct.unpack_from("<8I", buf, e_phoff + i * 32)
        phdrs.append({
            "index": i, "type": p[0], "offset": p[1], "vaddr": p[2],
            "paddr": p[3], "filesz": p[4], "memsz": p[5],
            "flags": p[6], "align": p[7],
            "type_class": (p[6] & QCOM_MDT_TYPE_MASK) >> 24,
            "is_hash": (p[6] & QCOM_MDT_TYPE_MASK) == QCOM_MDT_TYPE_HASH,
            "is_relocatable": bool(p[6] & (1 << 27)),
        })
    return {
        "e_type": e_type, "e_machine": e_machine, "e_entry": e_entry,
        "e_phoff": e_phoff, "e_flags": e_flags, "e_phnum": e_phnum,
        "phdrs": phdrs, "size": len(buf),
    }


def parse_hash_segment(buf):
    if len(buf) < DIGEST_TABLE_OFFSET:
        raise ProbeError("hash segment too short")
    u = lambda o: struct.unpack_from("<I", buf, o)[0]
    if u(8) != HASH_HEADER_SIZE:
        raise ProbeError("unexpected hash header size %d" % u(8))
    table_len = u(0x14)
    table_off = DIGEST_TABLE_OFFSET
    if table_len % DIGEST_SIZE:
        raise ProbeError("digest table length not a multiple of 48")
    if table_off + table_len > len(buf):
        raise ProbeError("digest table past EOF")
    fields = {
        "u0": u(0), "u4": u(4), "header_size": u(8), "u12": u(12),
        "u16": u(0x10), "table_length": table_len,
        "u24": u(0x18), "u48": u(0x30), "u56": u(0x38),
        "u64": u(0x40), "u72": u(0x48), "u80": u(0x50),
        "u200": u(0xc8), "u204": u(0xcc), "u284": u(0x11c),
    }
    count = table_len // DIGEST_SIZE
    digests = []
    for i in range(count):
        off = DIGEST_TABLE_OFFSET + i * DIGEST_SIZE
        if off + DIGEST_SIZE > len(buf):
            raise ProbeError("slot %d past EOF" % i)
        digests.append({
            "index": i, "offset": off,
            "digest": buf[off:off + DIGEST_SIZE],
            "is_zero": not any(buf[off:off + DIGEST_SIZE]),
        })
    return {"fields": fields, "slot_count": count, "slots": digests}


def slot_map(elf, hash_seg):
    if len(elf["phdrs"]) != hash_seg["slot_count"]:
        raise ProbeError("slot count %d != phdr count %d"
                         % (hash_seg["slot_count"], len(elf["phdrs"])))
    rows = []
    for phdr, slot in zip(elf["phdrs"], hash_seg["slots"]):
        if phdr["is_hash"]:
            expected = "hash-segment-itself"
        elif phdr["filesz"] == 0:
            expected = "zero-filesz-segment"
        else:
            expected = "segment"
        rows.append({
            "index": phdr["index"], "filesz": phdr["filesz"],
            "expected": expected, "is_zero": slot["is_zero"],
            "consistent": (expected != "segment") == slot["is_zero"],
        })
    return rows


def verify_slots(hash_seg, segments):
    digests = {hashlib.sha384(data).digest(): name
               for name, data in segments.items()}
    result = []
    for slot in hash_seg["slots"]:
        match = digests.get(slot["digest"])
        result.append({
            "index": slot["index"], "offset": slot["offset"],
            "is_zero": slot["is_zero"], "matched_segment": match,
            "verified": match is not None,
        })
    return result


def probe(mdt, hash_seg, segments=None):
    elf = parse_elf32(mdt)
    h = parse_hash_segment(hash_seg)
    b00_len = elf["phdrs"][0]["filesz"]
    hash_phdrs = [p for p in elf["phdrs"] if p["is_hash"]]
    report = {
        "elf": elf, "hash": h,
        "physical_mdt_is_b00_plus_hash": (
            b00_len + len(hash_seg) == len(mdt)
            and mdt[b00_len:] == hash_seg
        ),
        "hash_phdr_count": len(hash_phdrs),
        "hash_phdr_indexes": [p["index"] for p in hash_phdrs],
        "hash_phdr_sizes_match": all(
            p["filesz"] == len(hash_seg) for p in hash_phdrs),
        "logic_split": any(
            p["offset"] + p["filesz"] > len(mdt)
            for p in elf["phdrs"] if p["type"] == 1 and p["filesz"]),
    }
    try:
        report["slot_map"] = slot_map(elf, h)
        report["slot_map_consistent"] = all(
            row["consistent"] for row in report["slot_map"])
    except ProbeError as exc:
        report["slot_map"] = None
        report["slot_map_consistent"] = None
        report["slot_map_error"] = str(exc)
    if segments is not None:
        report["slot_checks"] = verify_slots(h, segments)
        report["verified_count"] = sum(
            1 for c in report["slot_checks"] if c["verified"])
        report["zero_count"] = sum(
            1 for c in report["slot_checks"] if c["is_zero"])
    return report


def brief(report):
    elf = report["elf"]
    h = report["hash"]
    parts = [
        "mdt machine=%d phnum=%d hashph=%s join=%s" % (
            elf["e_machine"], elf["e_phnum"],
            ",".join(str(i) for i in report["hash_phdr_indexes"]),
            report["physical_mdt_is_b00_plus_hash"]),
        "hash slots=%d table_len=%d u16=0x%x" % (
            h["slot_count"], h["fields"]["table_length"],
            h["fields"]["u16"]),
    ]
    if "verified_count" in report:
        parts.append("verified=%d/%d zero=%d" % (
            report["verified_count"], h["slot_count"],
            report["zero_count"]))
    return " ".join(parts)


def main(argv):
    if len(argv) < 3 or len(argv) > 4:
        raise SystemExit("usage: mdt_hash_probe.py MDT HASH_SEGMENT [SEGMENT_DIR]")
    mdt = open(argv[1], "rb").read()
    hash_seg = open(argv[2], "rb").read()
    prefix = os.path.basename(argv[1]).replace(".mdt", "")
    segments = None
    if len(argv) == 4:
        segments = {}
        for name in sorted(os.listdir(argv[3])):
            if name.startswith(prefix + ".b") and name != os.path.basename(argv[2]):
                segments[name] = open(os.path.join(argv[3], name), "rb").read()
    report = probe(mdt, hash_seg, segments)
    if len(argv) == 4:
        print(brief(report))
        for c in report["slot_checks"]:
            print("slot %2d 0x%04x %s %s" % (
                c["index"], c["offset"],
                "ZERO" if c["is_zero"] else "sha384",
                c["matched_segment"] or "-"))
    else:
        print(argv[1], brief(report))


if __name__ == "__main__":
    main(sys.argv)
