#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: derived only from measured byte facts in read-only
vendor images and from the public ELF64/AArch64/DER standards. No proprietary
payload is embedded; synthetic fixtures are generated locally. Stdlib only.
This parser does not claim to verify the two embedded signatures: the signed
range was not recovered and is reported as unresolved."""
import hashlib
import math
import os
import struct
import sys

ELF_MAGIC = b"\x7fELF"
QCOM_MDT_TYPE_MASK = 7 << 24
QCOM_MDT_TYPE_HASH = 2 << 24
DIGEST_SIZE = 48
OID_SECP384R1 = bytes.fromhex("2b81040022")
OID_ECDSA_SHA384 = bytes.fromhex("2a8648ce3d040303")
OID_RSA_ENCRYPTION = bytes.fromhex("2a864886f70d010101")


class ProbeError(ValueError):
    pass


def u32(buf, off):
    if off < 0 or off + 4 > len(buf):
        raise ProbeError("u32 read past end at %d" % off)
    return struct.unpack_from("<I", buf, off)[0]


def parse_elf64(buf):
    if len(buf) < 64 or buf[:4] != ELF_MAGIC:
        raise ProbeError("not ELF64")
    if buf[4] != 2 or buf[5] != 1:
        raise ProbeError("not ELF64 LSB")
    fields = struct.unpack_from("<HHIQQQIHHHHHH", buf, 16)
    e_type, e_machine = fields[0], fields[1]
    e_entry, e_phoff, e_shoff = fields[3], fields[4], fields[5]
    e_ehsize, e_phentsize, e_phnum = fields[7], fields[8], fields[9]
    if e_ehsize != 64 or e_phentsize != 56 or e_phnum == 0:
        raise ProbeError("unexpected ELF header geometry")
    if e_phoff + 56 * e_phnum > len(buf):
        raise ProbeError("phdr table past EOF")
    phdrs = []
    for i in range(e_phnum):
        raw = struct.unpack_from("<IIQQQQQQ", buf, e_phoff + 56 * i)
        p_type, p_flags, p_offset, p_vaddr, p_paddr = raw[:5]
        p_filesz, p_memsz, p_align = raw[5:8]
        if p_filesz and p_offset + p_filesz > len(buf):
            raise ProbeError("phdr %d filesz past EOF" % i)
        phdrs.append({
            "index": i,
            "type": p_type,
            "flags": p_flags,
            "type_class": (p_flags & QCOM_MDT_TYPE_MASK) >> 24,
            "offset": p_offset,
            "vaddr": p_vaddr,
            "filesz": p_filesz,
            "memsz": p_memsz,
            "align": p_align,
            "bytes": buf[p_offset:p_offset + p_filesz] if p_filesz else b"",
        })
    return {
        "e_type": e_type,
        "e_machine": e_machine,
        "e_entry": e_entry,
        "e_phoff": e_phoff,
        "e_shoff": e_shoff,
        "e_ehsize": e_ehsize,
        "e_phentsize": e_phentsize,
        "e_phnum": e_phnum,
        "phdrs": phdrs,
    }


def phdr_table_identity(elf, buf=None):
    seg0 = elf["phdrs"][0]
    expected = elf["e_phoff"] + elf["e_phnum"] * elf["e_phentsize"]
    content = False
    if buf is not None and len(buf) >= expected:
        content = buf[:expected] == seg0["bytes"][:expected]
    return {
        "seg0_type": seg0["type"],
        "seg0_offset": seg0["offset"],
        "seg0_filesz": seg0["filesz"],
        "expected_filesz": expected,
        "matches": seg0["filesz"] == expected and seg0["offset"] == 0,
        "content_is_header_table": content,
    }


def shannon(buf):
    if not buf:
        return 0.0
    counts = [0] * 256
    for byte in buf:
        counts[byte] += 1
    total = len(buf)
    result = 0.0
    for count in counts:
        if count:
            probability = count / total
            result -= probability * math.log2(probability)
    return result


def segment_profile(phdr):
    data = phdr["bytes"]
    return {
        "index": phdr["index"],
        "flags": phdr["flags"],
        "type": phdr["type"],
        "filesz": phdr["filesz"],
        "nonzero": sum(1 for byte in data if byte),
        "entropy": shannon(data),
    }


def verify_content_is_header_table(buf, elf):
    seg0 = elf["phdrs"][0]
    expected = elf["e_phoff"] + elf["e_phnum"] * elf["e_phentsize"]
    return {
        "expected": expected,
        "equal": buf[:expected] == seg0["bytes"][:expected],
    }


def der_length(buf, off):
    if off >= len(buf):
        raise ProbeError("DER length past EOF")
    first = buf[off]
    off += 1
    if first < 0x80:
        return first, off
    width = first & 0x7f
    if width == 0 or width > 4 or off + width > len(buf):
        raise ProbeError("bad DER length width")
    return int.from_bytes(buf[off:off + width], "big"), off + width


def der_end(buf, off):
    if off >= len(buf) or buf[off] != 0x30:
        raise ProbeError("not a DER SEQUENCE")
    length, start = der_length(buf, off + 1)
    end = start + length
    if end > len(buf):
        raise ProbeError("DER SEQUENCE past EOF")
    return end


def parse_signature(blob):
    end = der_end(blob, 0)
    body = blob[2:end]
    cursor = 0
    ints = []
    while cursor < len(body) and body[cursor] == 0x02:
        length, start = der_length(body, cursor + 1)
        ints.append(int.from_bytes(body[start:start + length], "big"))
        cursor = start + length
    if len(ints) != 2 or cursor != len(body):
        return {"der_length": end, "valid_pair": False, "declared_length": len(blob)}
    r_bits = ints[0].bit_length()
    s_bits = ints[1].bit_length()
    return {
        "der_length": end,
        "declared_length": len(blob),
        "padding": len(blob) - end,
        "r": ints[0],
        "s": ints[1],
        "r_bits": r_bits,
        "s_bits": s_bits,
        "valid_pair": True,
        "p384_consistent": 370 <= r_bits <= 384 and 370 <= s_bits <= 384,
    }


def parse_certificates(blob):
    certs = []
    off = 0
    while off < len(blob) and blob[off] == 0x30:
        end = der_end(blob, off)
        raw = blob[off:end]
        certs.append({
            "index": len(certs),
            "offset": off,
            "length": end - off,
            "sha256": hashlib.sha256(raw).hexdigest(),
            "has_p384": OID_SECP384R1 in raw,
            "has_ecdsa_sha384": OID_ECDSA_SHA384 in raw,
            "has_rsa": OID_RSA_ENCRYPTION in raw,
        })
        off = end
    return {
        "count": len(certs),
        "certs": certs,
        "consumed": off,
        "filler_length": len(blob) - off,
        "filler_all_ff": all(byte == 0xff for byte in blob[off:]),
    }


def parse_fp6_hash_segment(blob):
    if len(blob) < 0x200 or u32(blob, 0x04) != 7 or u32(blob, 0x08) != 24:
        raise ProbeError("not the FP6 TZ hash header")
    table_length = u32(blob, 0x14)
    sig_length = u32(blob, 0x20)
    cert_length = u32(blob, 0x24)
    if table_length % DIGEST_SIZE:
        raise ProbeError("table length not a multiple of 48")
    slots = table_length // DIGEST_SIZE
    table_offset = 0x200
    table_end = table_offset + table_length
    sig_offset = table_end
    cert_offset = sig_offset + sig_length
    block_b_sig = sig_offset + sig_length + cert_length
    block_b_cert = block_b_sig + sig_length
    total = block_b_cert + cert_length + cert_length
    if total > len(blob):
        raise ProbeError("declared regions past EOF")
    return {
        "table_offset": table_offset,
        "table_length": table_length,
        "table_end": table_end,
        "slot_count": slots,
        "sig_length": sig_length,
        "cert_length": cert_length,
        "sig_offset_a": sig_offset,
        "cert_offset_a": cert_offset,
        "sig_offset_b": block_b_sig,
        "cert_offset_b": block_b_cert,
        "declared_total": total,
        "tail_matches": total == len(blob),
        "tail_slack": len(blob) - total,
    }


def extract_slots(blob, header):
    slots = []
    for index in range(header["slot_count"]):
        start = header["table_offset"] + DIGEST_SIZE * index
        digest = blob[start:start + DIGEST_SIZE]
        slots.append({
            "index": index,
            "offset": start,
            "digest": digest,
            "is_zero": not any(digest),
        })
    return slots


def slot_map(elf, slots):
    if len(slots) != elf["e_phnum"]:
        raise ProbeError("slot count does not equal phnum")
    rows = []
    hash_indexes = [p["index"] for p in elf["phdrs"]
                    if (p["flags"] & QCOM_MDT_TYPE_MASK) >> 24 == 2]
    for phdr, slot in zip(elf["phdrs"], slots):
        if slot["index"] in hash_indexes:
            expected = "hash-segment-itself"
            consistent = slot["is_zero"]
        elif not phdr["filesz"]:
            expected = "zero"
            consistent = slot["is_zero"]
        else:
            expected = "sha384-of-segment"
            consistent = hashlib.sha384(phdr["bytes"]).digest() == slot["digest"]
        rows.append({
            "index": slot["index"],
            "filesz": phdr["filesz"],
            "is_zero": slot["is_zero"],
            "expected": expected,
            "consistent": consistent,
        })
    return rows


def probe_tz(buf):
    elf = parse_elf64(buf)
    identity = phdr_table_identity(elf, buf)
    hash_indexes = [p["index"] for p in elf["phdrs"]
                    if p["type_class"] == 2]
    report = {
        "elf": elf,
        "phdr_table_identity": identity,
        "hash_segment_indexes": hash_indexes,
        "segment_profiles": [segment_profile(p) for p in elf["phdrs"]],
    }
    if 44 not in hash_indexes:
        report["fp6_hash"] = None
        return report
    blob = elf["phdrs"][44]["bytes"]
    header = parse_fp6_hash_segment(blob)
    slots = extract_slots(blob, header)
    rows = slot_map(elf, slots)
    block_a_sig = blob[header["sig_offset_a"]:header["cert_offset_a"]]
    block_a_cert = blob[header["cert_offset_a"]:
                         header["sig_offset_a"] + header["sig_length"]
                         + header["cert_length"]]
    block_b_sig = blob[header["sig_offset_b"]:header["cert_offset_b"]]
    block_b_cert = blob[header["cert_offset_b"]:
                         header["cert_offset_b"] + header["cert_length"]]
    report["fp6_hash"] = {
        "header": header,
        "slot_map_consistent": all(row["consistent"] for row in rows),
        "slot_rows": rows,
        "signature_a": parse_signature(block_a_sig),
        "signature_b": parse_signature(block_b_sig),
        "certificates_a": parse_certificates(block_a_cert),
        "certificates_b": parse_certificates(block_b_cert),
        "signature_verification": "unresolved",
    }
    return report


def brief(report):
    elf = report["elf"]
    text = ("tz machine=%d phnum=%d phdr_identity=%s hash_segments=%s"
            % (elf["e_machine"], elf["e_phnum"],
               report["phdr_table_identity"]["matches"],
               report["hash_segment_indexes"]))
    if report.get("fp6_hash"):
        h = report["fp6_hash"]
        text += (" slots=%d slotmap=%s sigA=%s sigB=%s certA=%d certB=%d"
                 % (h["header"]["slot_count"], h["slot_map_consistent"],
                    h["signature_a"]["p384_consistent"],
                    h["signature_b"]["p384_consistent"],
                    h["certificates_a"]["count"],
                    h["certificates_b"]["count"]))
    return text


def main(argv):
    if len(argv) != 2:
        raise SystemExit("usage: tz_probe.py IMAGE")
    with open(argv[1], "rb") as handle:
        report = probe_tz(handle.read())
    print(brief(report))
    for entry in report["segment_profiles"]:
        if entry["index"] == 10:
            print("seg[10] flags=%#x filesz=%d nonzero=%d entropy=%.3f"
                  % (entry["flags"], entry["filesz"], entry["nonzero"],
                     entry["entropy"]))


if __name__ == "__main__":
    main(sys.argv)
