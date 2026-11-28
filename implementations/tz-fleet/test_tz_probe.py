#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: tests assert only measured structural facts and use
synthetic fixtures. No proprietary payload is committed."""
import hashlib
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import make_tz_fixture as fixtures
import tz_probe as probe

BASE = ("/home/aditya/.zcode/workspace/draft-edfb884f-51a0-40a6-"
        "ae53-6cf6375c0730")
REAL = {
    "enchilada": (os.path.join(BASE, "data-fetch/enchilada/tz.img"),
                  2_056_192, "785583b96d12cb39cb3e64363863000e", 17, 0x14680000,
                  782_192, 6.640),
    "instantnoodle": (os.path.join(BASE, "data-fetch/second-device/"
                                   "instantnoodle/tz.img"),
                      3_194_880, "e94b9b1b3a67066902cc5c730d07e7bb", 23,
                      0x14680000, 915_988, 6.612),
    "fp6": ("/home/aditya/.zcode/workspace/draft-6b0eaffc-c308-4302-94d4-"
            "244a23b47158/downloads/lineage-fp6/extracted/partitions-tzbt/"
            "tz.img",
            4_034_560, "c8fabd7a3166099ab1a9a247965d0c80", 45, 0x14693000,
            643_072, 1.266),
}


def read_bytes(path):
    with open(path, "rb") as handle:
        return handle.read()


class ElfTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="tz-probe-elf-")
        cls.path = fixtures.build_fixture(cls.tmp)
        cls.buf = read_bytes(cls.path)

    def test_magic(self):
        self.assertEqual(self.buf[:4], b"\x7fELF")

    def test_class_endian(self):
        self.assertEqual((self.buf[4], self.buf[5]), (2, 1))

    def test_header_geometry(self):
        elf = probe.parse_elf64(self.buf)
        self.assertEqual(elf["e_machine"], 183)
        self.assertEqual(elf["e_type"], 2)
        self.assertEqual(elf["e_phoff"], 64)
        self.assertEqual(elf["e_phentsize"], 56)
        self.assertEqual(elf["e_ehsize"], 64)
        self.assertEqual(elf["e_shoff"], 0)

    def test_bad_magic(self):
        with self.assertRaises(probe.ProbeError):
            probe.parse_elf64(b"NOTELF" + bytes(120))

    def test_wrong_class(self):
        bad = bytearray(self.buf)
        bad[4] = 1
        with self.assertRaises(probe.ProbeError):
            probe.parse_elf64(bytes(bad))

    def test_truncated(self):
        with self.assertRaises(probe.ProbeError):
            probe.parse_elf64(self.buf[:20])

    def test_phdr_past_eof(self):
        bad = bytearray(self.buf)
        bad[56:58] = (200).to_bytes(2, "little")
        with self.assertRaises(probe.ProbeError):
            probe.parse_elf64(bytes(bad))


class IdentityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="tz-probe-id-")
        cls.buf = read_bytes(fixtures.build_fixture(cls.tmp))
        cls.elf = probe.parse_elf64(cls.buf)

    def test_seg0_is_pt_null(self):
        self.assertEqual(self.elf["phdrs"][0]["type"], 0)

    def test_seg0_filesz_formula(self):
        ident = probe.phdr_table_identity(self.elf, self.buf)
        self.assertTrue(ident["matches"])
        self.assertEqual(ident["seg0_filesz"], 64 + 56 * self.elf["e_phnum"])

    def test_seg0_content(self):
        ident = probe.phdr_table_identity(self.elf, self.buf)
        content = probe.verify_content_is_header_table(self.buf, self.elf)
        self.assertTrue(ident["content_is_header_table"])
        self.assertTrue(content["equal"])
        self.assertEqual(content["expected"], 64 + 56 * 45)

    def test_hash_segment_found_by_flag(self):
        report = probe.probe_tz(self.buf)
        self.assertEqual(report["hash_segment_indexes"], [44])


class EntropyTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(probe.shannon(b""), 0.0)

    def test_uniform(self):
        self.assertAlmostEqual(probe.shannon(bytes(range(256))), 8.0, places=10)

    def test_all_zero(self):
        self.assertEqual(probe.shannon(bytes(1000)), 0.0)

    def test_two_symbols(self):
        self.assertAlmostEqual(probe.shannon(b"\x00" * 500 + b"\x01" * 500),
                               1.0, places=10)

    def test_profile(self):
        phdr = {"index": 10, "flags": 5, "type": 1, "filesz": 1000,
                "bytes": b"\x00" * 500 + b"\x01" * 500}
        result = probe.segment_profile(phdr)
        self.assertEqual(result["nonzero"], 500)
        self.assertAlmostEqual(result["entropy"], 1.0, places=10)


class DerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="tz-probe-der-")
        cls.buf = read_bytes(fixtures.build_fixture(cls.tmp))
        cls.report = probe.probe_tz(cls.buf)
        cls.hash = cls.report["fp6_hash"]

    def test_der_length_short(self):
        self.assertEqual(probe.der_length(b"\x05abc", 0), (5, 1))

    def test_der_length_long(self):
        self.assertEqual(probe.der_length(b"\x81\x80" + bytes(128), 0),
                         (128, 2))

    def test_der_bad_length(self):
        with self.assertRaises(probe.ProbeError):
            probe.der_length(b"\x85\x00\x00\x00\x00\x01", 0)

    def test_der_not_sequence(self):
        with self.assertRaises(probe.ProbeError):
            probe.der_end(b"\x02\x01\x01", 0)

    def test_signature_pair(self):
        sig = self.hash["signature_a"]
        self.assertTrue(sig["valid_pair"])
        self.assertEqual(sig["der_length"], 103)
        self.assertEqual(sig["padding"], 1)

    def test_signature_p384(self):
        self.assertTrue(self.hash["signature_a"]["p384_consistent"])
        self.assertTrue(self.hash["signature_b"]["p384_consistent"])

    def test_signature_rejects_bad(self):
        with self.assertRaises(probe.ProbeError):
            probe.parse_signature(b"\x02\x01\x01")

    def test_three_certs_each(self):
        self.assertEqual(self.hash["certificates_a"]["count"], 3)
        self.assertEqual(self.hash["certificates_b"]["count"], 3)

    def test_filler_all_ff(self):
        self.assertTrue(self.hash["certificates_a"]["filler_all_ff"])
        self.assertTrue(self.hash["certificates_b"]["filler_all_ff"])

    def test_p384_oids_present(self):
        for key in ("certificates_a", "certificates_b"):
            for cert in self.hash[key]["certs"]:
                self.assertTrue(cert["has_p384"])
                self.assertTrue(cert["has_ecdsa_sha384"])
                self.assertFalse(cert["has_rsa"])

    def test_sha256_stable(self):
        cert = self.hash["certificates_a"]["certs"][0]
        blob = probe.parse_elf64(self.buf)["phdrs"][44]["bytes"]
        start = self.hash["header"]["cert_offset_a"]
        raw = blob[start:start + cert["length"]]
        self.assertEqual(cert["sha256"], hashlib.sha256(raw).hexdigest())


class HashSegmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="tz-probe-hash-")
        cls.buf = read_bytes(fixtures.build_fixture(cls.tmp))
        cls.report = probe.probe_tz(cls.buf)
        cls.hash = cls.report["fp6_hash"]

    def test_header_words(self):
        header = self.hash["header"]
        self.assertEqual(header["table_offset"], 0x200)
        self.assertEqual(header["slot_count"], 45)
        self.assertEqual(header["sig_length"], 104)
        self.assertEqual(header["cert_length"], 3360)

    def test_regions_tile_exactly(self):
        header = self.hash["header"]
        self.assertTrue(header["tail_matches"])
        self.assertEqual(header["tail_slack"], 0)
        self.assertEqual(header["declared_total"], 12_960)

    def test_bad_header_rejected(self):
        with self.assertRaises(probe.ProbeError):
            probe.parse_fp6_hash_segment(bytes(64))

    def test_bad_table_length_rejected(self):
        blob = bytearray(probe.parse_elf64(self.buf)["phdrs"][44]["bytes"])
        blob[0x14:0x18] = (100).to_bytes(4, "little")
        with self.assertRaises(probe.ProbeError):
            probe.parse_fp6_hash_segment(bytes(blob))

    def test_slot_map_consistent(self):
        self.assertTrue(self.hash["slot_map_consistent"])
        self.assertEqual(len(self.hash["slot_rows"]), 45)

    def test_hash_phdr_slot_zero(self):
        row = self.hash["slot_rows"][44]
        self.assertEqual(row["expected"], "hash-segment-itself")
        self.assertTrue(row["is_zero"])
        self.assertTrue(row["consistent"])

    def test_digest_slot(self):
        row = self.hash["slot_rows"][1]
        self.assertEqual(row["expected"], "sha384-of-segment")
        self.assertTrue(row["consistent"])

    def test_signature_verification_unresolved(self):
        self.assertEqual(self.hash["signature_verification"], "unresolved")

    def test_brief(self):
        text = probe.brief(self.report)
        self.assertIn("phnum=45", text)
        self.assertIn("slotmap=True", text)
        self.assertIn("certA=3", text)


@unittest.skipUnless(all(os.path.exists(v[0]) for v in REAL.values()),
                     "real dumps not present")
class RealImageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reports = {}
        for name, (path, *_) in REAL.items():
            cls.reports[name] = probe.probe_tz(read_bytes(path))

    def test_sizes_and_hashes(self):
        for name, (path, size, md5, *_rest) in REAL.items():
            data = read_bytes(path)
            self.assertEqual(len(data), size, name)
            self.assertEqual(hashlib.md5(data).hexdigest(), md5, name)

    def test_phnum(self):
        for name, (_p, _s, _m, phnum, *_r) in REAL.items():
            self.assertEqual(self.reports[name]["elf"]["e_phnum"], phnum, name)

    def test_phdr_table_identity(self):
        for name in REAL:
            self.assertTrue(self.reports[name]["phdr_table_identity"]["matches"],
                            name)

    def test_seg0_content(self):
        for name in REAL:
            self.assertTrue(
                self.reports[name]["phdr_table_identity"][
                    "content_is_header_table"], name)

    def test_entry(self):
        for name, (_p, _s, _m, _n, entry, *_r) in REAL.items():
            self.assertEqual(self.reports[name]["elf"]["e_entry"], entry, name)

    def test_seg10_profile(self):
        for name, (_p, _s, _m, _n, _e, size, entropy) in REAL.items():
            profile = self.reports[name]["segment_profiles"][10]
            self.assertEqual(profile["filesz"], size, name)
            self.assertAlmostEqual(profile["entropy"], entropy, places=3,
                                   msg=name)

    def test_hash_segment_indexes(self):
        for name in REAL:
            expected = [44] if name == "fp6" else [1]
            self.assertEqual(self.reports[name]["hash_segment_indexes"],
                             expected, name)

    def test_fp6_hash_details(self):
        fp6 = self.reports["fp6"]["fp6_hash"]
        self.assertTrue(fp6["header"]["tail_matches"])
        self.assertTrue(fp6["slot_map_consistent"])
        self.assertEqual(fp6["header"]["slot_count"], 45)
        self.assertEqual(fp6["certificates_a"]["count"], 3)
        self.assertEqual(fp6["certificates_b"]["count"], 3)
        self.assertTrue(fp6["signature_a"]["p384_consistent"])
        self.assertTrue(fp6["signature_b"]["p384_consistent"])

    def test_fp6_identity_strings(self):
        data = read_bytes(REAL["fp6"][0])
        self.assertIn(b"TZ.XF.5.28.0-00021-LANAIAAAAANAZT-1", data)
        self.assertIn(b"IMAGE_VARIANT_STRING=BAFAANAAA", data)
        self.assertIn(b"OEM_IMAGE_VERSION_STRING=be6181077ac3", data)


if __name__ == "__main__":
    unittest.main()
