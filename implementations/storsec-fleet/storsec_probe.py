#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: facts only, from local real images and synthetic
fixtures. No proprietary payload is committed or emitted; offsets, lengths,
counts, SHA-256 prefixes and subject/issuer strings only."""
import collections
import hashlib
import math
import struct


class ProbeError(Exception):
    pass


def parse_elf32(buf):
    if len(buf) < 52 or buf[:4] != b"\x7fELF" or buf[4] != 1 or buf[5] != 1:
        raise ProbeError("not ELF32 LSB")
    fields = struct.unpack_from("<HHIIIIIHHHHHH", buf, 16)
    (e_type, e_machine, e_version, e_entry, e_phoff, e_shoff, e_flags,
     e_ehsize, e_phentsize, e_phnum, e_shentsize, e_shnum, e_shstrndx) = fields
    if e_ehsize != 52 or e_phentsize != 32 or e_phnum == 0:
        raise ProbeError("ELF32 header geometry unsupported")
    if e_phoff + e_phnum * e_phentsize > len(buf):
        raise ProbeError("phdr table past EOF")
    phdrs = []
    for i in range(e_phnum):
        p_type, p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_flags, p_align = \
            struct.unpack_from("<8I", buf, e_phoff + i * e_phentsize)
        if p_offset + p_filesz > len(buf):
            raise ProbeError("segment %d past EOF" % i)
        phdrs.append({
            "index": i, "type": p_type, "flags": p_flags, "offset": p_offset,
            "vaddr": p_vaddr, "paddr": p_paddr, "filesz": p_filesz,
            "memsz": p_memsz, "align": p_align,
        })
    return {
        "size": len(buf), "e_type": e_type, "e_machine": e_machine,
        "e_version": e_version, "e_entry": e_entry, "e_flags": e_flags,
        "e_phoff": e_phoff, "e_phentsize": e_phentsize, "e_phnum": e_phnum,
        "e_ehsize": e_ehsize, "e_shoff": e_shoff, "e_shnum": e_shnum,
        "md5": hashlib.md5(buf).hexdigest(), "phdrs": phdrs,
    }


def sha256_prefix(buf, nbytes=8):
    return hashlib.sha256(buf).hexdigest()[:nbytes * 2]


def der_length(buf, at):
    if at >= len(buf):
        raise ProbeError("DER length past EOF")
    first = buf[at]
    if first < 0x80:
        return first, at + 1
    count = first & 0x7F
    if count == 0 or count > 4 or at + 1 + count > len(buf):
        raise ProbeError("bad DER length")
    return int.from_bytes(buf[at + 1:at + 1 + count], "big"), at + 1 + count


def find_certificates(buf):
    certs = []
    seen = set()
    for i in range(len(buf) - 12):
        if i in seen or buf[i] != 0x30 or buf[i + 1] != 0x82:
            continue
        try:
            length, body = der_length(buf, i + 1)
        except ProbeError:
            continue
        end = body + length
        if end > len(buf) or body + 5 >= len(buf):
            continue
        if buf[body] != 0x30 or buf[body + 1] != 0x82:
            continue
        try:
            _, tbs = der_length(buf, body + 1)
        except ProbeError:
            continue
        if (tbs + 5 >= len(buf) or buf[tbs] != 0xA0 or buf[tbs + 1] != 3
                or buf[tbs + 2] != 2 or buf[tbs + 3] != 1
                or buf[tbs + 4] != 2):
            continue
        certs.append({"offset": i, "der_length": length,
                      "total_length": end - i, "end": end,
                      "sha256_prefix": sha256_prefix(buf[i:end])})
        seen.update(range(i, end))
    chain = []
    pos = certs[0]["offset"] if certs else None
    by_start = {c["offset"]: c for c in certs}
    while pos is not None and pos in by_start:
        cert = dict(by_start[pos])
        chain.append(cert)
        pos = cert["end"]
    return chain


def shannon(data):
    if not data:
        return 0.0
    counts = collections.Counter(data)
    n = len(data)
    return -sum((v / n) * math.log2(v / n) for v in counts.values())


def segment_entropies(buf, elf):
    result = {}
    for phdr in elf["phdrs"]:
        if phdr["filesz"] == 0:
            continue
        seg = buf[phdr["offset"]:phdr["offset"] + phdr["filesz"]]
        result[phdr["index"]] = {
            "filesz": phdr["filesz"],
            "nonzero": sum(1 for x in seg if x),
            "distinct": len(set(seg)),
            "entropy": round(shannon(seg), 3),
        }
    return result


def probe_storsec(buf):
    elf = parse_elf32(buf)
    ph2 = next((p for p in elf["phdrs"] if p["index"] == 2), None)
    if ph2 is None:
        raise ProbeError("no phdr 2")
    chain = find_certificates(buf)
    return {
        "elf": elf,
        "ph2_filesz": ph2["filesz"],
        "tail_zero": not any(
            buf[max(p["offset"] + p["filesz"] for p in elf["phdrs"]):]),
        "certificates": chain,
        "chain_start": chain[0]["offset"] if chain else None,
        "chain_end": chain[-1]["end"] if chain else None,
        "chain_overruns_ph2": bool(chain and chain[-1]["end"] > ph2["filesz"]),
        "segment_entropies": segment_entropies(buf, elf),
    }


def brief(report):
    elf = report["elf"]
    return (
        "storsec size=%d md5=%s type=%d machine=%d phnum=%d flags=%#x "
        "ph2filesz=%d certs=%d chain=%s..%s tail_zero=%s"
        % (elf["size"], elf["md5"][:8], elf["e_type"], elf["e_machine"],
           elf["e_phnum"], elf["e_flags"], report["ph2_filesz"],
           len(report["certificates"]),
           hex(report["chain_start"]) if report["chain_start"] is not None else "-",
           hex(report["chain_end"]) if report["chain_end"] is not None else "-",
           report["tail_zero"])
    )


if __name__ == "__main__":
    import os
    import sys
    for path in sys.argv[1:]:
        with open(path, "rb") as handle:
            print(os.path.basename(path), brief(probe_storsec(handle.read())))
