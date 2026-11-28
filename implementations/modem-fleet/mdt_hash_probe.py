#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: derived only from measured byte facts in read-only
vendor images and from public sources (linux mdt_loader.c/.h, pil-squasher.c,
foundriesio/lmp-tools qcom_ecdsa README, libreswan/librephone wpss.b12 notes).
No proprietary payload is embedded or copied; fixtures are synthetic. Stdlib
only; SHA-384 digests and DER parsing are implemented from public standards."""
import hashlib
import os
import struct
import sys

ELF_MAGIC = b"\x7fELF"
QCOM_MDT_TYPE_MASK = 7 << 24
QCOM_MDT_TYPE_HASH = 2 << 24
QCOM_MDT_RELOCATABLE = 1 << 27

HEADER_SIZE = 0x120
DIGEST_SIZE = 48
SIG_SIZE_DEFAULT = 104
CERT_SIZE_DEFAULT = 3360
TAIL_BASE = HEADER_SIZE + SIG_SIZE_DEFAULT + CERT_SIZE_DEFAULT

OID_SECP384R1 = bytes.fromhex("2b81040022")
OID_ECDSA_SHA384 = bytes.fromhex("2a8648ce3d040303")
OID_EC_PUBLIC_KEY = bytes.fromhex("2a8648ce3d0201")
OID_RSA_ENCRYPTION = bytes.fromhex("2a864886f70d010101")


class ProbeError(ValueError):
    pass


def u32(buf, off):
    if off < 0 or off + 4 > len(buf):
        raise ProbeError("u32 read past end at %d" % off)
    return struct.unpack_from("<I", buf, off)[0]


def parse_elf32(buf):
    if len(buf) < 52 or buf[:4] != ELF_MAGIC:
        raise ProbeError("not an ELF file")
    if buf[4] != 1 or buf[5] != 1:
        raise ProbeError("not 32-bit little-endian ELF")
    (e_type, e_machine, _e_version, e_entry, e_phoff, _e_shoff, e_flags,
     _e_ehsize, e_phentsize, e_phnum, _shentsize, _shnum,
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
            "is_relocatable": bool(p[6] & QCOM_MDT_RELOCATABLE),
        })
    return {
        "e_type": e_type, "e_machine": e_machine, "e_entry": e_entry,
        "e_phoff": e_phoff, "e_flags": e_flags, "e_phnum": e_phnum,
        "phdrs": phdrs, "size": len(buf),
    }


def parse_hash_header(buf):
    if len(buf) < HEADER_SIZE:
        raise ProbeError("hash segment shorter than %d bytes" % HEADER_SIZE)
    table_len = u32(buf, 0x14)
    sig_len = u32(buf, 0x20)
    cert_len = u32(buf, 0x24)
    if table_len % DIGEST_SIZE:
        raise ProbeError("digest table length %d not a multiple of 48"
                         % table_len)
    table_end = HEADER_SIZE + table_len
    total = table_end + sig_len + cert_len
    if total > len(buf):
        raise ProbeError("declared regions exceed buffer: %d > %d"
                         % (total, len(buf)))
    return {
        "w04": u32(buf, 0x04), "w08": u32(buf, 0x08),
        "w0c": u32(buf, 0x0c), "w10": u32(buf, 0x10),
        "table_length": table_len, "slot_count": table_len // DIGEST_SIZE,
        "sig_length": sig_len, "cert_length": cert_len,
        "table_offset": HEADER_SIZE, "table_end": table_end,
        "sig_offset": table_end, "cert_offset": table_end + sig_len,
        "declared_total": total, "actual_size": len(buf),
        "tail_matches": total == len(buf),
        "tail_slack": len(buf) - total,
    }


def extract_slots(buf, header):
    slots = []
    for i in range(header["slot_count"]):
        off = header["table_offset"] + i * DIGEST_SIZE
        digest = buf[off:off + DIGEST_SIZE]
        slots.append({
            "index": i, "offset": off, "digest": digest,
            "is_zero": not any(digest),
        })
    return slots


def slot_map(elf, slots):
    if len(slots) != len(elf["phdrs"]):
        raise ProbeError("slot count %d != phdr count %d"
                         % (len(slots), len(elf["phdrs"])))
    rows = []
    for phdr, slot in zip(elf["phdrs"], slots):
        if phdr["is_hash"]:
            expected = "hash-segment-itself"
        elif phdr["filesz"] == 0:
            expected = "zero-filesz-segment"
        else:
            expected = "segment"
        rows.append({
            "index": phdr["index"], "filesz": phdr["filesz"],
            "memsz": phdr["memsz"], "expected": expected,
            "is_zero": slot["is_zero"],
            "consistent": (expected != "segment") == slot["is_zero"],
        })
    return rows


def verify_slots(slots, segments):
    by_digest = {}
    for name, data in segments.items():
        by_digest.setdefault(hashlib.sha384(data).digest(), name)
    out = []
    for slot in slots:
        match = by_digest.get(slot["digest"])
        out.append({
            "index": slot["index"], "is_zero": slot["is_zero"],
            "matched_segment": match, "verified": match is not None,
        })
    return out


def der_read(buf, off):
    if off + 2 > len(buf):
        raise ProbeError("DER truncated at %d" % off)
    tag = buf[off]
    first = buf[off + 1]
    pos = off + 2
    if first & 0x80:
        count = first & 0x7F
        if count == 0 or count > 4:
            raise ProbeError("unsupported DER length form at %d" % off)
        if pos + count > len(buf):
            raise ProbeError("DER length past end at %d" % off)
        length = int.from_bytes(buf[pos:pos + count], "big")
        pos += count
    else:
        length = first
    end = pos + length
    if end > len(buf):
        raise ProbeError("DER content past end at %d" % off)
    return tag, pos, end


def der_children(buf, start, end):
    out = []
    off = start
    while off < end:
        tag, cstart, cend = der_read(buf, off)
        out.append({"tag": tag, "start": off, "content_start": cstart,
                    "content_end": cend, "end": cend})
        off = cend
    return out


def parse_der_signature(buf):
    tag, start, end = der_read(buf, 0)
    if tag != 0x30:
        raise ProbeError("signature is not a DER SEQUENCE")
    parts = der_children(buf, start, end)
    if len(parts) != 2 or any(p["tag"] != 0x02 for p in parts):
        raise ProbeError("signature is not SEQUENCE{INTEGER,INTEGER}")
    ints = []
    for part in parts:
        raw = buf[part["content_start"]:part["content_end"]]
        if raw[:1] == b"\x00":
            raw = raw[1:]
        ints.append(int.from_bytes(raw, "big"))
    return {
        "der_length": end, "declared_length": len(buf),
        "padding": len(buf) - end, "r": ints[0], "s": ints[1],
        "r_bits": ints[0].bit_length(), "s_bits": ints[1].bit_length(),
    }


def parse_certificates(buf):
    certs = []
    off = 0
    while off < len(buf) and buf[off] == 0x30:
        tag, start, end = der_read(buf, off)
        cert = buf[off:end]
        certs.append({
            "index": len(certs), "offset": off, "length": end - off,
            "sha256": hashlib.sha256(cert).hexdigest(),
            "self_signed": _is_self_signed(cert, start - off, end - off),
            "has_p384": OID_SECP384R1 in cert,
            "has_ecdsa_sha384": OID_ECDSA_SHA384 in cert,
            "has_ec_public_key": OID_EC_PUBLIC_KEY in cert,
            "has_rsa": OID_RSA_ENCRYPTION in cert,
        })
        off = end
    filler = buf[off:]
    return {
        "certs": certs, "count": len(certs), "consumed": off,
        "filler_length": len(filler),
        "filler_all_ff": all(b == 0xFF for b in filler) if filler else True,
    }


def _is_self_signed(cert, start, end):
    parts = der_children(cert, start, end)
    if len(parts) < 3:
        return False
    tbs = parts[0]
    if tbs["tag"] != 0x30:
        return False
    fields = der_children(cert, tbs["content_start"], tbs["content_end"])
    base = 1 if fields and fields[0]["tag"] == 0xA0 else 0
    if len(fields) < base + 5:
        return False
    issuer = fields[base + 2]
    subject = fields[base + 4]
    if issuer["tag"] != 0x30 or subject["tag"] != 0x30:
        return False
    return (cert[issuer["start"]:issuer["end"]]
            == cert[subject["start"]:subject["end"]])


def classify_tail(tail_size, phnum):
    known = {
        3752: "header288+ecdsa104+certs3360",
        6416: "header120+zeroslot48+ecdsa104+certs6144",
        6568: "header120+zeroslot48+rsa2048+certs6144",
    }
    name = known.get(tail_size)
    return {
        "tail_size": tail_size, "phnum": phnum,
        "predicted_total": tail_size + DIGEST_SIZE * phnum,
        "decomposition": name,
        "known": name is not None,
    }


def probe(mdt, hash_seg, segments=None):
    elf = parse_elf32(mdt)
    header = parse_hash_header(hash_seg)
    slots = extract_slots(hash_seg, header)
    b00_len = elf["phdrs"][0]["filesz"]
    hash_phdrs = [p for p in elf["phdrs"] if p["is_hash"]]
    report = {
        "elf": elf, "header": header, "slots": slots,
        "physical_mdt_is_b00_plus_hash": (
            b00_len + len(hash_seg) == len(mdt)
            and mdt[b00_len:] == hash_seg
        ),
        "hash_phdr_indexes": [p["index"] for p in hash_phdrs],
        "hash_phdr_sizes_match": all(
            p["filesz"] == len(hash_seg) for p in hash_phdrs),
        "logic_split": any(
            p["offset"] + p["filesz"] > len(mdt)
            for p in elf["phdrs"] if p["type"] == 1 and p["filesz"]),
    }
    try:
        report["slot_map"] = slot_map(elf, slots)
        report["slot_map_consistent"] = all(
            r["consistent"] for r in report["slot_map"])
    except ProbeError as exc:
        report["slot_map"] = None
        report["slot_map_consistent"] = None
        report["slot_map_error"] = str(exc)
    sig_end = header["sig_offset"] + header["sig_length"]
    if header["sig_length"] and sig_end <= len(hash_seg):
        try:
            report["signature"] = parse_der_signature(
                hash_seg[header["sig_offset"]:sig_end])
        except ProbeError as exc:
            report["signature"] = None
            report["signature_error"] = str(exc)
    else:
        report["signature"] = None
    cert_end = header["cert_offset"] + header["cert_length"]
    if header["cert_length"] and cert_end <= len(hash_seg):
        report["certificates"] = parse_certificates(
            hash_seg[header["cert_offset"]:cert_end])
    else:
        report["certificates"] = None
    report["signed_range"] = hash_seg[:header["table_end"]]
    if segments is not None:
        checks = verify_slots(slots, segments)
        report["slot_checks"] = checks
        report["verified_count"] = sum(1 for c in checks if c["verified"])
        report["zero_count"] = sum(1 for c in checks if c["is_zero"])
    return report


def brief(report):
    elf = report["elf"]
    header = report["header"]
    parts = [
        "mdt machine=%d phnum=%d hashph=%s join=%s" % (
            elf["e_machine"], elf["e_phnum"],
            ",".join(str(i) for i in report["hash_phdr_indexes"]) or "-",
            report["physical_mdt_is_b00_plus_hash"]),
        "table=%d slots=%d sig=%d cert=%d tail_ok=%s" % (
            header["table_length"], header["slot_count"],
            header["sig_length"], header["cert_length"],
            header["tail_matches"]),
    ]
    if report.get("signature"):
        sig = report["signature"]
        parts.append("ecdsa r=%db s=%db pad=%d" % (
            sig["r_bits"], sig["s_bits"], sig["padding"]))
    if report.get("certificates"):
        certs = report["certificates"]
        parts.append("certs=%d selfsigned=%d filler=%d/%s" % (
            certs["count"],
            sum(1 for c in certs["certs"] if c["self_signed"]),
            certs["filler_length"],
            "ff" if certs["filler_all_ff"] else "mixed"))
    if "verified_count" in report:
        parts.append("verified=%d/%d zero=%d" % (
            report["verified_count"], header["slot_count"],
            report["zero_count"]))
    return " ".join(parts)


def main(argv):
    if len(argv) < 3 or len(argv) > 4:
        raise SystemExit(
            "usage: mdt_hash_probe.py MDT HASH_SEGMENT [SEGMENT_DIR]")
    with open(argv[1], "rb") as handle:
        mdt = handle.read()
    with open(argv[2], "rb") as handle:
        hash_seg = handle.read()
    prefix = os.path.basename(argv[1])
    if prefix.endswith(".mdt"):
        prefix = prefix[:-4]
    segments = None
    if len(argv) == 4:
        segments = {}
        sibling = os.path.basename(argv[2])
        for name in sorted(os.listdir(argv[3])):
            if (name.startswith(prefix + ".b") and name != sibling
                    and name[len(prefix) + 1:][1:].isdigit()):
                with open(os.path.join(argv[3], name), "rb") as handle:
                    segments[name] = handle.read()
    report = probe(mdt, hash_seg, segments)
    print(argv[1], brief(report))
    if report.get("certificates"):
        for cert in report["certificates"]["certs"]:
            print("cert %d len=%d sha256=%s self_signed=%s p384=%s" % (
                cert["index"], cert["length"], cert["sha256"][:32],
                cert["self_signed"], cert["has_p384"]))
    if segments is not None:
        for check in report["slot_checks"]:
            print("slot %2d %s %s" % (
                check["index"],
                "ZERO" if check["is_zero"] else "sha384",
                check["matched_segment"] or "-"))


if __name__ == "__main__":
    main(sys.argv)
