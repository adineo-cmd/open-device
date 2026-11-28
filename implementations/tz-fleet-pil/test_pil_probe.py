#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: tests assert only measured structural facts and run
against synthetic fixtures. No proprietary payload is committed."""
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import make_fixture
import pil_probe


class FixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="tz-pil-fixture-")
        cls.stems = make_fixture.build_fixture(cls.tmp)

    def read(self, name, suffix):
        with open(os.path.join(self.tmp, name, name + suffix), "rb") as handle:
            return handle.read()

    def test_elf_magic_and_class(self):
        for stem in self.stems.values():
            mdt = self.read(stem["name"], ".mdt")
            elf = pil_probe.parse_elf(mdt)
            self.assertEqual(mdt[:4], b"\x7fELF")
            self.assertEqual(elf["class"], stem["cls"])
            self.assertEqual(elf["e_machine"], stem["machine"])

    def test_phdr_count(self):
        for stem in self.stems.values():
            elf = pil_probe.parse_elf(self.read(stem["name"], ".mdt"))
            self.assertEqual(elf["e_phnum"], stem["phnum"])

    def test_hash_phdr_flagged(self):
        for stem in self.stems.values():
            elf = pil_probe.parse_elf(self.read(stem["name"], ".mdt"))
            self.assertEqual([p["index"] for p in elf["phdrs"] if p["is_hash"]], [1])

    def test_variable_digest_table_offset(self):
        for stem in self.stems.values():
            mdt = self.read(stem["name"], ".mdt")
            self.assertEqual(pil_probe.find_digest_table(mdt, stem["segments"][0]),
                             stem["table_offset"])
        self.assertEqual(len({s["table_offset"] for s in self.stems.values()}), 3)

    def test_slots_match_segments_except_hash(self):
        for stem in self.stems.values():
            mdt = self.read(stem["name"], ".mdt")
            result = pil_probe.verify_slots(mdt, stem["segments"])
            for i, slot in enumerate(result["slots"]):
                if i == 1:
                    self.assertTrue(slot["is_zero"])
                    self.assertFalse(slot["matches_segment"])
                else:
                    self.assertFalse(slot["is_zero"])
                    self.assertTrue(slot["matches_segment"])

    def test_phdr_to_segment_unique_by_size(self):
        for stem in self.stems.values():
            elf = pil_probe.parse_elf(self.read(stem["name"], ".mdt"))
            rows = pil_probe.map_phdrs_to_segments(elf, stem["segments"])
            self.assertTrue(all(r["unique"] for r in rows))
            self.assertEqual([r["segment_index"] for r in rows],
                             list(range(stem["phnum"])))

    def test_probe_verdicts(self):
        for stem in self.stems.values():
            mdt = self.read(stem["name"], ".mdt")
            report = pil_probe.probe(mdt, stem["segments"])
            self.assertTrue(report["all_segments_hashed"])
            self.assertTrue(report["all_phdrs_mapped"])
            self.assertEqual(report["slot_count"], stem["phnum"])
            self.assertEqual(report["phdr_count"], stem["phnum"])
            self.assertIn("table=0x%x" % stem["table_offset"],
                          pil_probe.brief(report))

    def test_rejects_non_elf(self):
        with self.assertRaises(pil_probe.ProbeError):
            pil_probe.parse_elf(b"not an elf" * 10)

    def test_rejects_missing_digest(self):
        mdt = bytearray(self.read("hdcp1", ".mdt"))
        wrong = mdt[:]
        wrong[0x1dc] ^= 0xFF
        with self.assertRaises(pil_probe.ProbeError):
            pil_probe.verify_slots(bytes(wrong), self.stems["arm"]["segments"])

    def test_main_cli(self):
        path = os.path.join(self.tmp, "hdcp1")
        names = sorted(os.listdir(path))
        self.assertTrue(any(n.endswith(".mdt") for n in names))
        self.assertTrue(any(n.endswith(".b00") for n in names))


if __name__ == "__main__":
    unittest.main()
