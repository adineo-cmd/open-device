#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: synthetic fixtures only, built from measured layout
facts. No proprietary bytes are embedded; every payload here is generated from
a deterministic local PRNG-free expansion of SHA-256 output."""
import hashlib
import os
import struct
import sys

ELF_MAGIC = b"\x7fELF"
HEADER_SIZE = 0x120
DIGEST_SIZE = 48


def make_segment(index, size):
    seed = ("segment-%02d" % index).encode("ascii")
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


def der_int(value, width):
    raw = value.to_bytes(width, "big")
    if raw[0] & 0x80:
        raw = b"\x00" + raw
    return der_tlv(0x02, raw)


def make_signature(r_value, s_value, pad=0):
    body = der_int(r_value, 48) + der_int(s_value, 48)
    der = der_tlv(0x30, body)
    return der + b"\x00" * pad


def make_certificate(serial, issuer_name, subject_name, key_seed):
    key_point = b"\x04" + make_segment(key_seed, 96)
    algorithm = der_tlv(0x30, der_tlv(0x06, bytes.fromhex("2a8648ce3d0201"))
                        + der_tlv(0x06, bytes.fromhex("2b81040022")))
    spki = der_tlv(0x30, algorithm + der_tlv(0x03, b"\x00" + key_point))
    name_issuer = der_tlv(0x30, der_tlv(0x31,
                                        der_tlv(0x30, der_tlv(0x0C, issuer_name))))
    name_subject = der_tlv(0x30, der_tlv(0x31,
                                         der_tlv(0x30,
                                                 der_tlv(0x0C, subject_name))))
    validity = der_tlv(0x30, der_tlv(0x17, b"250305073959Z")
                       + der_tlv(0x17, b"450228073959Z"))
    tbs = der_tlv(0x30, der_tlv(0xA0, der_tlv(0x02, b"\x02"))
                  + der_int(serial, 1)
                  + algorithm
                  + name_issuer
                  + validity
                  + name_subject
                  + spki)
    outer_alg = der_tlv(0x30, der_tlv(0x06, bytes.fromhex("2a8648ce3d040303")))
    sig = der_tlv(0x30, der_int(0x1122334455667788, 48)
                  + der_int(0x99AABBCCDDEEFF00, 48))
    return der_tlv(0x30, tbs + outer_alg + sig)


def make_hash_segment(digests, sig_len=104, cert_len=3360):
    table_len = len(digests) * DIGEST_SIZE
    header = bytearray(HEADER_SIZE)
    struct.pack_into("<I", header, 0x04, 7)
    struct.pack_into("<I", header, 0x08, 24)
    struct.pack_into("<I", header, 0x10, 0xE0)
    struct.pack_into("<I", header, 0x14, table_len)
    struct.pack_into("<I", header, 0x20, sig_len)
    struct.pack_into("<I", header, 0x24, cert_len)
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
        if len(digest) != DIGEST_SIZE:
            raise ValueError("digest must be 48 bytes")
        body.extend(digest)
    signature = make_signature(0x1234567890ABCDEF, 0x0FEDCBA098765432)
    signature = signature + b"\x00" * (sig_len - len(signature))
    certs = bytearray()
    certs.extend(make_certificate(1, b"Generated OEM Attestation CA",
                                  b"SecTools Device", 11))
    certs.extend(make_certificate(1, b"Generated OEM Root CA",
                                  b"Generated OEM Attestation CA", 12))
    certs.extend(make_certificate(1, b"Generated OEM Root CA",
                                  b"Generated OEM Root CA", 13))
    if len(certs) > cert_len:
        raise ValueError("certs overflow %d" % cert_len)
    certs.extend(b"\xff" * (cert_len - len(certs)))
    return bytes(header) + bytes(body) + signature + bytes(certs)


def make_header_block(phdrs):
    blob = bytearray(52 + 32 * len(phdrs))
    blob[0:16] = ELF_MAGIC + b"\x01\x01\x01\x00" + b"\x00" * 8
    struct.pack_into("<HHIIIIIHHHHHH", blob, 16,
                     2, 1, 1, 0x9E580000, 52, 0, 5, 52, 32,
                     len(phdrs), 0, 0, 0)
    for i, phdr in enumerate(phdrs):
        struct.pack_into("<8I", blob, 52 + 32 * i, *phdr)
    return bytes(blob)


def build_fixture(directory, load_segments=2):
    os.makedirs(directory, exist_ok=True)
    segments = [make_segment(i, 64 + 16 * i) for i in range(load_segments)]
    phnum = 2 + load_segments
    header_len = 52 + 32 * phnum
    phdrs = [(0, 0, 0, 0, header_len, 0, 0x07000000, 0)]
    for i, data in enumerate(segments):
        phdrs.append((1, 0x10000 * (i + 1), 0x9E580000, 0x9E580000,
                      len(data), len(data), 0x9000007, 1))
    phdrs.append((0, 0x17000, 0, 0, 0, 0, 0x02000000, 4096))
    b00 = make_header_block(phdrs)
    digests = [hashlib.sha384(b00).digest()]
    digests.extend(hashlib.sha384(data).digest() for data in segments)
    digests.append(bytes(DIGEST_SIZE))
    hash_segment = make_hash_segment(digests)
    phdrs[-1] = (0, 0x17000, 0, 0, len(hash_segment), len(hash_segment),
                 0x02000000, 4096)
    b00 = make_header_block(phdrs)
    digests = [hashlib.sha384(b00).digest()]
    digests.extend(hashlib.sha384(data).digest() for data in segments)
    digests.append(bytes(DIGEST_SIZE))
    hash_segment = make_hash_segment(digests)
    mdt = b00 + hash_segment
    paths = {}
    for i, data in enumerate(segments):
        name = "modem.b%02d" % (i + 1)
        path = os.path.join(directory, name)
        with open(path, "wb") as handle:
            handle.write(data)
        paths[name] = path
    extra = {"modem.mdt": mdt, "modem.hash": hash_segment, "modem.b00": b00}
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
