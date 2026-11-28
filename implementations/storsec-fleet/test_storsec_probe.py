#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: tests assert only measured structural facts and use
synthetic fixtures plus optional local real images. No proprietary payload is
committed or emitted."""
import hashlib
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import make_storsec_fixture as fixtures
import storsec_probe as probe

BASE = ("/home/aditya/.zcode/workspace/draft-edfb884f-51a0-40a6-"
        "ae53-6cf6375c0730")
REAL = {
    "enchilada": ("data-fetch/enchilada/storsec.img", 24_576,
                  "e1f9511f27c597729e8ddba452fea355", 5_356, 0x1228, 0x2042,
                  3_610, (1_316, 1_133, 1_149), 7.124),
    "instantnoodle": ("data-fetch/second-device/instantnoodle/storsec.img",
                      24_576, "8595b2e7d40b9f4ebde995b243c86223", 5_185,
                      0x1328, 0x1FBD, 3_221, (1_033, 1_091, 1_085), 7.029),
}


def read_bytes(path):
    with open(path, "rb") as handle:
        return handle.read()


class ElfTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="storsec-elf-")
        cls.buf = read_bytes(fixtures.build_fixture(cls.tmp))
        cls.elf = probe.parse_elf32(cls.buf)

    def test_magic(self):
        self.assertEqual(self.buf[:4], b"\x7fELF")

    def test_header_geometry(self):
        self.assertEqual(self.elf["e_type"], 3)
        self.assertEqual(self.elf["e_machine"], 40)
        self.assertEqual(self.elf["e_flags"], 0x05000000)
        self.assertEqual(self.elf["e_ehsize"], 52)
        self.assertEqual(self.elf["e_phoff"], 52)
        self.assertEqual(self.elf["e_phentsize"], 32)
        self.assertEqual(self.elf["e_phnum"], 8)
        self.assertEqual(self.elf["e_shoff"], 0)
        self.assertEqual(self.elf["e_shnum"], 0)

    def test_bad_magic(self):
        with self.assertRaises(probe.ProbeError):
            probe.parse_elf32(b"NOTELF" + bytes(100))

    def test_wrong_class(self):
        bad = bytearray(self.buf)
        bad[4] = 2
        with self.assertRaises(probe.ProbeError):
            probe.parse_elf32(bytes(bad))

    def test_truncated(self):
        with self.assertRaises(probe.ProbeError):
            probe.parse_elf32(self.buf[:20])

    def test_phdr_past_eof(self):
        bad = bytearray(self.buf)
        bad[28:32] = (200).to_bytes(4, "little")
        with self.assertRaises(probe.ProbeError):
            probe.parse_elf32(bytes(bad))


class DerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="storsec-der-")
        cls.buf = read_bytes(fixtures.build_fixture(cls.tmp))
        cls.report = probe.probe_storsec(cls.buf)

    def test_der_length_short(self):
        self.assertEqual(probe.der_length(b"\x05abc", 0), (5, 1))

    def test_der_length_long(self):
        self.assertEqual(probe.der_length(b"\x82\x01\x00" + bytes(256), 0),
                         (256, 3))

    def test_der_bad_length(self):
        with self.assertRaises(probe.ProbeError):
            probe.der_length(b"\x85\x00\x00\x00\x00\x01", 0)

    def test_three_certs(self):
        self.assertEqual(len(self.report["certificates"]), 3)

    def test_chain_contiguous(self):
        certs = self.report["certificates"]
        for first, second in zip(certs, certs[1:]):
            self.assertEqual(first["end"], second["offset"])

    def test_chain_end(self):
        certs = self.report["certificates"]
        self.assertEqual(certs[-1]["end"], 0x1377)

    def test_sha256_prefix_length(self):
        for cert in self.report["certificates"]:
            self.assertEqual(len(cert["sha256_prefix"]), 16)

    def test_no_overrun(self):
        self.assertTrue(self.report["tail_zero"])

    def test_brief(self):
        text = probe.brief(self.report)
        self.assertIn("phnum=8", text)
        self.assertIn("certs=3", text)

    def test_shannon(self):
        self.assertEqual(probe.shannon(b""), 0.0)
        self.assertAlmostEqual(probe.shannon(bytes(range(256))), 8.0, places=10)


@unittest.skipUnless(
    all(os.path.exists(os.path.join(BASE, rel)) for rel, *_ in REAL.values()),
    "real dumps not present")
class RealImageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reports = {}
        for name, (rel, *_rest) in REAL.items():
            path = os.path.join(BASE, rel)
            cls.reports[name] = probe.probe_storsec(read_bytes(path))

    def test_size_and_hash(self):
        for name, (rel, size, md5, *_rest) in REAL.items():
            data = read_bytes(os.path.join(BASE, rel))
            self.assertEqual(len(data), size, name)
            self.assertEqual(hashlib.md5(data).hexdigest(), md5, name)

    def test_elf_geometry(self):
        for name, report in self.reports.items():
            elf = report["elf"]
            self.assertEqual((elf["e_type"], elf["e_machine"], elf["e_phnum"]),
                             (3, 40, 8), name)
            self.assertEqual(elf["e_flags"], 0x05000000, name)

    def test_ph2_span(self):
        for name, (_rel, _s, _m, ph2, *_rest) in REAL.items():
            self.assertEqual(self.reports[name]["ph2_filesz"], ph2, name)

    def test_ph1_zero(self):
        for name in REAL:
            self.assertTrue(self.reports[name]["tail_zero"], name)

    def test_cert_chain(self):
        for name, (_r, _s, _m, _p, start, end, span, lens, *_x) in REAL.items():
            report = self.reports[name]
            self.assertEqual(len(report["certificates"]), 3, name)
            self.assertEqual(report["chain_start"], start, name)
            self.assertEqual(report["chain_end"], end, name)
            self.assertEqual([c["der_length"] for c in report["certificates"]],
                             list(lens), name)
            self.assertTrue(report["tail_zero"], name)

    def test_page3_entropy(self):
        for name, (_r, _s, _m, _p, _a, _b, _c, _l, entropy) in REAL.items():
            profile = self.reports[name]["segment_entropies"][2]
            self.assertAlmostEqual(profile["entropy"], entropy, places=3,
                                   msg=name)

    def test_chain_sha256_prefixes(self):
        for name in REAL:
            for cert in self.reports[name]["certificates"]:
                self.assertEqual(len(cert["sha256_prefix"]), 16)


if __name__ == "__main__":
    unittest.main()
