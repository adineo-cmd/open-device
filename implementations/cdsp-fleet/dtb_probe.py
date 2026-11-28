#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: format decoder derived solely from observed byte
layouts and published ELF/FDT/CFGL grammar; no proprietary payload is
embedded, copied, or committed. Stdlib only."""
import hashlib
import json
import os
import struct
import sys

FDT_MAGIC = 0xD00DFEED
CFGL_MAGIC = 0x4C474643
TOKENS = {1: "BEGIN_NODE", 2: "END_NODE", 3: "PROP", 4: "NOP", 9: "END"}


class ProbeError(ValueError):
    pass


def _u32(buf, off, endian="<"):
    if off < 0 or off + 4 > len(buf):
        raise ProbeError("u32 read past end of buffer at %d" % off)
    return struct.unpack_from(endian + "I", buf, off)[0]


def _align4(value):
    return (value + 3) & ~3


def parse_elf32_mdt(buf):
    if len(buf) < 52 or buf[:4] != b"\x7fELF":
        raise ProbeError("not an ELF file")
    if buf[4] != 1 or buf[5] != 1:
        raise ProbeError("not 32-bit little-endian ELF")
    (e_type, e_machine, e_version, e_entry, e_phoff, e_shoff, e_flags,
     e_ehsize, e_phentsize, e_phnum, e_shentsize, e_shnum,
     e_shstrndx) = struct.unpack_from("<HHIIIIIHHHHHH", buf, 16)
    if e_phentsize != 32:
        raise ProbeError("unexpected e_phentsize %d" % e_phentsize)
    if e_phoff + e_phnum * e_phentsize > len(buf):
        raise ProbeError("program header table past EOF")
    phdrs = []
    for i in range(e_phnum):
        p = struct.unpack_from("<8I", buf, e_phoff + i * 32)
        phdrs.append({
            "index": i, "type": p[0], "offset": p[1], "vaddr": p[2],
            "paddr": p[3], "filesz": p[4], "memsz": p[5],
            "flags": p[6], "align": p[7],
        })
    return {
        "elf_class": 32, "data": "little", "e_type": e_type,
        "e_machine": e_machine, "e_version": e_version, "e_entry": e_entry,
        "e_phoff": e_phoff, "e_shoff": e_shoff, "e_flags": e_flags,
        "e_ehsize": e_ehsize, "e_phentsize": e_phentsize, "e_phnum": e_phnum,
        "e_shentsize": e_shentsize, "e_shnum": e_shnum,
        "e_shstrndx": e_shstrndx, "phdrs": phdrs,
    }


def mdt_layout(buf, b00=None, b02=None):
    split_at = 148
    result = {
        "mdt_len": len(buf),
        "b00_len": len(b00) if b00 is not None else None,
        "b02_len": len(b02) if b02 is not None else None,
    }
    if b00 is not None:
        result["mdt_prefix_is_b00"] = buf[:split_at] == bytes(b00)
    if b02 is not None:
        result["mdt_suffix_is_b02"] = buf[split_at:] == bytes(b02)
        result["size_invariant"] = split_at + len(b02) == len(buf)
    return result


def parse_cfgl(buf):
    if len(buf) < 40 or _u32(buf, 0) != CFGL_MAGIC:
        raise ProbeError("not a CFGL container")
    packed = _u32(buf, 4)
    count = packed >> 16
    version = packed & 0xFFFF
    if count == 0:
        raise ProbeError("CFGL has zero records")
    header_len = _u32(buf, 8)
    if header_len > len(buf):
        raise ProbeError("CFGL header length past EOF")
    fields = {
        "magic": CFGL_MAGIC, "u4_count": count, "u4_version": version,
        "u8_header_len": header_len, "u12": _u32(buf, 12),
        "u16_first_offset": _u32(buf, 16),
        "u20_first_length": _u32(buf, 20),
        "u24": _u32(buf, 24), "u28": _u32(buf, 28),
        "u32": _u32(buf, 32), "u36": _u32(buf, 36),
    }
    records = []
    name_len = _u32(buf, 40)
    name_start = 44
    if name_start + name_len > len(buf):
        raise ProbeError("first CFGL name past EOF")
    name = bytes(buf[name_start:name_start + name_len]).decode("ascii")
    records.append({
        "index": 0, "descriptor_offset": 16, "offset": _u32(buf, 16),
        "length": _u32(buf, 20), "word2": _u32(buf, 24),
        "word3": _u32(buf, 28), "word4": _u32(buf, 32),
        "word5": _u32(buf, 36), "name_len": name_len, "name": name,
        "name_pad": _align4(name_len) - name_len,
        "end_of_descriptor": name_start + _align4(name_len),
    })
    cursor = name_start + _align4(name_len)
    while len(records) < count:
        found = None
        probe = cursor
        while probe + 28 <= len(buf):
            if (_u32(buf, probe + 8) == 0x01000000
                    and _u32(buf, probe + 12) == 0x009B0000):
                found = probe
                break
            probe += 4
        if found is None:
            raise ProbeError("CFGL record %d descriptor not found" % len(records))
        off, length = _u32(buf, found), _u32(buf, found + 4)
        name_len = _u32(buf, found + 24)
        name_start = found + 28
        padded = _align4(name_len)
        if name_start + name_len > len(buf):
            raise ProbeError("CFGL record %d name past EOF" % len(records))
        name = bytes(buf[name_start:name_start + name_len]).decode("ascii")
        if off + length > len(buf):
            raise ProbeError("CFGL record %d DTB past EOF" % len(records))
        records.append({
            "index": len(records), "descriptor_offset": found, "offset": off,
            "length": length, "word2": _u32(buf, found + 8),
            "word3": _u32(buf, found + 12), "word4": _u32(buf, found + 16),
            "word5": _u32(buf, found + 20), "name_len": name_len,
            "name": name, "name_pad": padded - name_len,
            "end_of_descriptor": name_start + padded,
        })
        cursor = name_start + padded
    return {"fields": fields, "records": records}


def parse_fdt(buf, off):
    if off < 0 or off + 40 > len(buf):
        raise ProbeError("FDT header past EOF")
    header = struct.unpack_from(">10I", buf, off)
    magic, totalsize, struct_off, strings_off, rsvmap, version, last, cpu, \
        size_strings, size_struct = header
    if magic != FDT_MAGIC:
        raise ProbeError("bad FDT magic at %d" % off)
    if totalsize < 40 or off + totalsize > len(buf):
        raise ProbeError("FDT totalsize past EOF")
    struct_start = off + struct_off
    struct_end = struct_start + size_struct
    if struct_end > off + totalsize:
        raise ProbeError("FDT struct block past DTB end")
    counts = {name: 0 for name in TOKENS.values()}
    top_level = []
    depth = 0
    pos = struct_start
    while pos < struct_end:
        token = _u32(buf, pos, ">")
        pos += 4
        if token not in TOKENS:
            raise ProbeError("unknown FDT token %d at %d" % (token, pos - 4))
        kind = TOKENS[token]
        counts[kind] += 1
        if token == 1:
            end = buf.find(b"\x00", pos, struct_end)
            if end < 0:
                raise ProbeError("unterminated node name")
            if depth == 1:
                top_level.append(bytes(buf[pos:end]).decode("utf-8", "replace"))
            pos = _align4(end + 1)
            depth += 1
        elif token == 2:
            depth -= 1
        elif token == 3:
            if pos + 8 > struct_end:
                raise ProbeError("truncated property header")
            length = _u32(buf, pos, ">")
            pos = _align4(pos + 8 + length)
            if pos > struct_end:
                raise ProbeError("property value past struct block")
        elif token == 9:
            break
    return {
        "offset": off,
        "header": {
            "magic": magic, "totalsize": totalsize, "off_dt_struct": struct_off,
            "off_dt_strings": strings_off, "off_mem_rsvmap": rsvmap,
            "version": version, "last_comp_version": last,
            "boot_cpuid_phys": cpu, "size_dt_strings": size_strings,
            "size_dt_struct": size_struct,
        },
        "token_counts": counts, "top_level_nodes": top_level,
        "ends_at_eof": off + totalsize == len(buf),
    }


def verify_digests(hash_bytes, b00, b01):
    blob = bytes(hash_bytes)
    if len(blob) < 0x180:
        raise ProbeError("hash segment too short for SHA-384 slots")
    return {
        "b00": blob[0x120:0x150] == hashlib.sha384(bytes(b00)).digest(),
        "b01": blob[0x150:0x180] == hashlib.sha384(bytes(b01)).digest(),
    }


def parse_hash_segment(buf):
    if len(buf) < 0x218:
        raise ProbeError("hash segment too short")
    rows = [struct.unpack_from("<8I", buf, 24 + 32 * i) for i in range(16)]
    return {
        "length": len(buf), "prefix_len": 24, "slot_count": 16,
        "nonzero_slots": sum(1 for row in rows if any(row)),
        "der_offset": 0x218, "der_zone_len": len(buf) - 0x218,
        "ff_padding": buf[0x218:].count(0xFF),
    }


def probe_bytes(buf, b00=None, b01=None, b02=None):
    result = {"size": len(buf)}
    if buf[:4] == b"\x7fELF":
        result["kind"] = "mdt"
        result["elf"] = parse_elf32_mdt(buf)
        result["layout"] = mdt_layout(buf, b00, b02)
        if b00 is not None and b01 is not None:
            result["digests"] = verify_digests(b02 or buf[148:], b00, b01)
        return result
    if _u32(buf, 0) == CFGL_MAGIC:
        result["kind"] = "cfgl"
        result["cfgl"] = parse_cfgl(buf)
        result["dtbs"] = [parse_fdt(buf, r["offset"])
                          for r in result["cfgl"]["records"]]
        return result
    if _u32(buf, 0, ">") == FDT_MAGIC:
        result["kind"] = "fdt"
        result["fdt"] = parse_fdt(buf, 0)
        return result
    raise ProbeError("unrecognised format")


def probe_file(path):
    with open(path, "rb") as handle:
        buf = handle.read()
    return probe_bytes(buf)


def main(argv):
    args = argv[1:]
    brief = "--brief" in args
    as_json = "--json" in args
    args = [a for a in args if a not in ("--brief", "--json")]
    if len(args) != 1:
        raise SystemExit("usage: dtb_probe.py FILE [--json] [--brief]")
    info = probe_file(args[0])
    if brief:
        if info["kind"] == "mdt":
            e = info["elf"]
            print("%s mdt machine=%d phnum=%d entry=0x%x flags=0x%x" %
                  (args[0], e["e_machine"], e["e_phnum"], e["e_entry"],
                   e["e_flags"]))
        elif info["kind"] == "cfgl":
            f = info["cfgl"]["fields"]
            print("%s cfgl records=%d dtbs=%d header_len=%d" %
                  (args[0], f["u4_count"], len(info["dtbs"]),
                   f["u8_header_len"]))
        else:
            h = info["fdt"]["header"]
            print("%s fdt total=%d version=%d" %
                  (args[0], h["totalsize"], h["version"]))
    if as_json:
        print(json.dumps(info, indent=2, sort_keys=True))
    return info


if __name__ == "__main__":
    main(sys.argv)
