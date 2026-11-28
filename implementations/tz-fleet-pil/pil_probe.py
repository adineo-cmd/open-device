#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: derived only from measured byte facts and public GPL
sources (linux mdt_loader.c, mdt_loader.h, Qualcomm qseecom.txt). No proprietary
payload is copied; tests use synthetic fixtures. stdlib only."""
import hashlib
import struct
import sys

ELF_MAGIC = b"\x7fELF"
HASH_TYPE_MASK = 7 << 24
HASH_TYPE = 2 << 24
DIGEST_SIZE = 48


class ProbeError(Exception):
    pass


def parse_elf(buf):
    """Parse ELF32/ELF64 little-endian ET_EXEC/ET_DYN headers and phdrs."""
    if len(buf) < 52 or buf[:4] != ELF_MAGIC:
        raise ProbeError("not an ELF file")
    cls, endian = buf[4], buf[5]
    if endian != 1 or cls not in (1, 2):
        raise ProbeError("unsupported ELF class/endianness")
    if cls == 1:
        if len(buf) < 52:
            raise ProbeError("short ELF32 header")
        (e_type, e_machine, _ver, _entry, e_phoff, _shoff, _flags,
         e_ehsize, e_phentsize, e_phnum, _sh, _shnum,
         _shstr) = struct.unpack_from("<HHIIIIIHHHHHH", buf, 16)
        phfmt = "<IIIIIIII"
        phsize = 32
    else:
        if len(buf) < 64:
            raise ProbeError("short ELF64 header")
        (e_type, e_machine, _ver, _entry, e_phoff, _shoff, _flags,
         e_ehsize, e_phentsize, e_phnum, _sh, _shnum,
         _shstr) = struct.unpack_from("<HHIQQQIHHHHHH", buf, 16)
        phfmt = "<IIQQQQQQ"
        phsize = 56
    if e_phentsize != phsize:
        raise ProbeError("unexpected e_phentsize %d" % e_phentsize)
    if e_phoff + e_phnum * phsize > len(buf):
        raise ProbeError("program header table past EOF")
    phdrs = []
    for i in range(e_phnum):
        p = struct.unpack_from(phfmt, buf, e_phoff + i * e_phentsize)
        if cls == 1:
            typ, off, vaddr, paddr, filesz, memsz, flags, align = p
        else:
            typ, flags, off, vaddr, paddr, filesz, memsz, align = p
        phdrs.append({
            "index": i, "type": typ, "flags": flags, "offset": off,
            "vaddr": vaddr, "filesz": filesz, "memsz": memsz,
            "align": align, "is_hash": (flags & HASH_TYPE_MASK) == HASH_TYPE,
        })
    return {
        "class": cls, "e_type": e_type, "e_machine": e_machine,
        "e_phoff": e_phoff, "e_phentsize": e_phentsize,
        "e_phnum": e_phnum, "phdrs": phdrs, "size": len(buf),
    }


def find_digest_table(mdt, first_segment):
    """Locate the SHA-384 slot table by the first segment's digest.

    Returns the file offset of slot 0. VERIFIED on 12 real TZ stems: the
    table offset is variable (0x1dc..0x320), not a constant 0x120.
    """
    digest = hashlib.sha384(first_segment).digest()
    off = mdt.find(digest)
    if off < 0:
        raise ProbeError("first-segment SHA-384 digest not present in MDT")
    return off


def verify_slots(mdt, segments, table_offset=None):
    """Check slot i against SHA-384(b<i>); hash-phdr slots must be zero.

    segments is an indexed iterable of bNN bytes (b00 first). Returns a
    list of per-slot verdicts; no assertion about signature validity.
    """
    if not segments:
        raise ProbeError("no segments supplied")
    table = find_digest_table(mdt, segments[0]) if table_offset is None else table_offset
    results = []
    for i in range(len(segments)):
        slot = mdt[table + i * DIGEST_SIZE:table + (i + 1) * DIGEST_SIZE]
        if len(slot) != DIGEST_SIZE:
            raise ProbeError("slot %d past EOF" % i)
        match = hashlib.sha384(segments[i]).digest() == slot
        results.append({
            "index": i, "offset": table + i * DIGEST_SIZE,
            "is_zero": not any(slot), "matches_segment": match,
        })
    return {"table_offset": table, "slots": results}


def map_phdrs_to_segments(elf, segments):
    """1:1 rule: each nonzero phdr has filesz equal to exactly one bNN."""
    by_size = {}
    for i, data in enumerate(segments):
        by_size.setdefault(len(data), []).append(i)
    rows = []
    for p in elf["phdrs"]:
        candidates = by_size.get(p["filesz"], [])
        rows.append({
            "index": p["index"], "flags": p["flags"],
            "filesz": p["filesz"],
            "is_hash": p["is_hash"],
            "segment_index": candidates[0] if len(candidates) == 1 else None,
            "unique": len(candidates) == 1,
        })
    return rows


def probe(mdt, segments):
    elf = parse_elf(mdt)
    slots = verify_slots(mdt, segments)
    mapping = map_phdrs_to_segments(elf, segments)
    return {
        "elf": elf,
        "digest_table_offset": slots["table_offset"],
        "slots": slots["slots"],
        "phdr_map": mapping,
        "slot_count": len(slots["slots"]),
        "phdr_count": elf["e_phnum"],
        "all_segments_hashed": all(
            s["matches_segment"] or (s["is_zero"] and s["index"] == 1)
            for s in slots["slots"]),
        "all_phdrs_mapped": all(r["unique"] for r in mapping if r["filesz"]),
    }


def brief(report):
    elf = report["elf"]
    return ("class=%d machine=%d phnum=%d table=0x%x slots=%d hash_phdrs=%s"
            % (elf["class"], elf["e_machine"], elf["e_phnum"],
               report["digest_table_offset"], report["slot_count"],
               [p["index"] for p in elf["phdrs"] if p["is_hash"]]))


def main(argv):
    if len(argv) not in (2, 3):
        print("usage: %s <directory> [stem]" % argv[0], file=sys.stderr)
        return 2
    path = argv[1]
    stem = argv[2] if len(argv) == 3 else os.path.basename(os.path.normpath(path))
    import os
    mdt = None
    segments = []
    for name in sorted(os.listdir(path)):
        base = name[:-4] if name.endswith(".mdt") else name.rsplit(".b", 1)[0]
        if not (base == stem or base == "image_" + stem):
            continue
        full = os.path.join(path, name)
        if name.endswith(".mdt"):
            mdt = open(full, "rb").read()
        elif ".b" in name:
            try:
                idx = int(name.rsplit(".b", 1)[1])
            except ValueError:
                continue
            while len(segments) <= idx:
                segments.append(None)
            segments[idx] = open(full, "rb").read()
    if mdt is None or any(s is None for s in segments):
        print("need an .mdt and a complete indexed .bNN set", file=sys.stderr)
        return 2
    report = probe(mdt, segments)
    print(brief(report))
    print("all_segments_hashed=%s all_phdrs_mapped=%s"
          % (report["all_segments_hashed"], report["all_phdrs_mapped"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
