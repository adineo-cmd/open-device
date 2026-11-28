#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: synthetic ELF64 fixtures built from measured field
values only. No proprietary bytes, certificate bytes or payload are stored;
all generated content comes from SHA-256 expansion."""
import hashlib
import os
import struct
import sys

ELF_MAGIC = b"\x7fELF"
DIGEST_SIZE = 48


def expand(seed, size):
    out = bytearray()
    counter = 0
    while len(out) < size:
        out.extend(hashlib.sha256(seed + struct.pack("<I", counter)).digest())
        counter += 1
    return bytes(out[:size])


def der_len(n):
    if n < 0x80:
        return bytes([n])
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return bytes([0x80 | len(raw)]) + raw


def der_tlv(tag, body):
    return bytes([tag]) + der_len(len(body)) + body


def der_int(value, width=48):
    raw = value.to_bytes(width, "big")
    if raw[0] & 0x80:
        raw = b"\x00" + raw
    return der_tlv(0x02, raw)


def make_signature(sig_len):
    r_value = int.from_bytes(expand(b"synthetic-r", 48), "big") | (1 << 380)
    s_value = int.from_bytes(expand(b"synthetic-s", 48), "big") | (1 << 380)
    der = der_tlv(0x30, der_int(r_value, 48) + der_int(s_value, 48))
    return der + b"\x00" * (sig_len - len(der))


def make_certificate(seed, subject):
    point = b"\x04" + expand(("key-%02d" % seed).encode("ascii"), 96)
    alg = der_tlv(0x30, der_tlv(0x06, bytes.fromhex("2a8648ce3d0201"))
                  + der_tlv(0x06, bytes.fromhex("2b81040022")))
    spki = der_tlv(0x30, alg + der_tlv(0x03, b"\x00" + point))
    name = der_tlv(0x30, der_tlv(0x31,
                                 der_tlv(0x30, der_tlv(0x0c, subject))))
    validity = der_tlv(0x30, der_tlv(0x17, b"250521064640Z")
                       + der_tlv(0x17, b"270521064640Z"))
    tbs = der_tlv(0x30, der_tlv(0xa0, der_tlv(0x02, b"\x02"))
                  + der_int(1, 1) + alg + name + validity + name + spki)
    sig = der_tlv(0x30, der_int(0x1122334455667788)
                  + der_int(0x99aabbccddeeff00))
    return der_tlv(0x30, tbs
                   + der_tlv(0x30, der_tlv(0x06,
                                           bytes.fromhex("2a8648ce3d040303")))
                   + sig)


def make_cert_region(cert_len):
    certs = b"".join(make_certificate(seed, subject) for seed, subject in (
        (21, b"synthetic-leaf"),
        (22, b"synthetic-intermediate"),
        (23, b"synthetic-root"),
    ))
    if len(certs) > cert_len:
        raise ValueError("certificates overflow region")
    return certs + b"\xff" * (cert_len - len(certs))


def make_fp6_hash_blob(phnum, digests):
    table_len = DIGEST_SIZE * phnum
    sig_len = 104
    cert_len = 3360
    blob = bytearray(0x200)
    struct.pack_into("<I", blob, 0x04, 7)
    struct.pack_into("<I", blob, 0x08, 24)
    struct.pack_into("<I", blob, 0x0c, 224)
    struct.pack_into("<I", blob, 0x10, 224)
    struct.pack_into("<I", blob, 0x14, table_len)
    struct.pack_into("<I", blob, 0x18, sig_len)
    struct.pack_into("<I", blob, 0x1c, cert_len)
    struct.pack_into("<I", blob, 0x20, sig_len)
    struct.pack_into("<I", blob, 0x24, cert_len)
    struct.pack_into("<I", blob, 0x30, 7)
    struct.pack_into("<I", blob, 0x38, 3)
    struct.pack_into("<I", blob, 0x40, 3)
    struct.pack_into("<I", blob, 0x50, 0xa018)
    for digest in digests:
        blob.extend(digest)
    for seed in (31, 32):
        blob.extend(make_signature(sig_len))
        blob.extend(make_cert_region(cert_len))
    blob.extend(b"\xff" * cert_len)
    return bytes(blob)


def build_fixture(directory, phnum=45):
    header = bytearray(64)
    header[0:16] = ELF_MAGIC + b"\x02\x01\x01\x03" + bytes(8)
    struct.pack_into("<HHIQQQIHHHHHH", header, 16,
                     2, 183, 1, 0x14680000, 64, 0, 0, 64, 56,
                     phnum, 0, 0, 0)
    table_size = 64 + 56 * phnum
    blob_phdr = phnum - 1
    segments = []
    for index in range(1, phnum - 1):
        segments.append(expand(("segment-%02d" % index).encode("ascii"), 4096))
    offset = table_size
    layout = []
    for data in segments:
        layout.append(offset)
        offset += len(data)
    blob_offset = offset
    fields = [(0, 0x7000000, 0, 0, table_size, 0)]
    for index, data in enumerate(segments, 1):
        fields.append((1, 6, layout[index - 1],
                       0x14680000 + 0x1000 * index, len(data), len(data)))
    fields.append((0, 0x2000000, blob_offset, 0, 0, 0))
    out = bytearray(header)
    for p_type, p_flags, p_offset, p_vaddr, p_filesz, p_memsz in fields:
        out.extend(struct.pack("<IIQQQQQQ", p_type, p_flags, p_offset,
                               p_vaddr, 0, p_filesz, p_memsz, 4096))
    table_bytes = bytes(out)
    digests = [hashlib.sha384(table_bytes).digest()]
    digests.extend(hashlib.sha384(data).digest() for data in segments)
    digests.append(bytes(DIGEST_SIZE))
    placeholder = make_fp6_hash_blob(phnum, digests)
    fields[blob_phdr] = (0, 0x2000000, blob_offset, 0,
                         len(placeholder), len(placeholder))
    out = bytearray(header)
    for p_type, p_flags, p_offset, p_vaddr, p_filesz, p_memsz in fields:
        out.extend(struct.pack("<IIQQQQQQ", p_type, p_flags, p_offset,
                               p_vaddr, 0, p_filesz, p_memsz, 4096))
    table_bytes = bytes(out)
    digests[0] = hashlib.sha384(table_bytes).digest()
    blob = make_fp6_hash_blob(phnum, digests)
    out = bytearray(table_bytes)
    for data in segments:
        out.extend(data)
    out.extend(blob)
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "tz.img")
    with open(path, "wb") as handle:
        handle.write(out)
    return path


def main(argv):
    if len(argv) != 2:
        raise SystemExit("usage: make_tz_fixture.py DIRECTORY")
    path = build_fixture(argv[1])
    print(path, os.path.getsize(path))


if __name__ == "__main__":
    main(sys.argv)
