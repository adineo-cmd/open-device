#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: tests assert only measured structural facts and run
against synthetic fixtures. No proprietary payload is committed."""
import hashlib
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import make_mdt_fixture as fixtures
import mdt_hash_probe as probe

REAL_DIR = "/home/aditya/.zcode/workspace/draft-6b0eaffc-c308-4302-94d4-244a23b47158/downloads/lineage-fp6/extracted/trees/modem/image"


def real_available():
    return all(os.path.exists(os.path.join(REAL_DIR, name)) for name in (
        "adsp.mdt", "adsp.b47", "adsp_dtb.mdt", "adsp_dtb.b02"))


class ElfTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="mdt-probe-elf-")
        cls.paths = fixtures.build_fixture(cls.tmp)
        with open(cls.paths["adsp_dtb.mdt"], "rb") as handle:
            cls.mdt = handle.read()

    def test_magic(self):
        self.assertEqual(self.mdt[:4], b"\x7fELF")

    def test_class_and_endianness(self):
        self.assertEqual((self.mdt[4], self.mdt[5]), (1, 1))

    def test_header_fields(self):
        elf = probe.parse_elf32(self.mdt)
        self.assertEqual(elf["e_type"], 2)
        self.assertEqual(elf["e_machine"], 1)
        self.assertEqual(elf["e_entry"], 0x9E580000)
        self.assertEqual(elf["e_phnum"], 3)

    def test_phdr_count_matches(self):
        elf = probe.parse_elf32(self.mdt)
        self.assertEqual(len(elf["phdrs"]), 3)

    def test_hash_phdr_flagged(self):
        elf = probe.parse_elf32(self.mdt)
        self.assertEqual([p["is_hash"] for p in elf["phdrs"]],
                         [False, False, True])

    def test_type_class_mask(self):
        elf = probe.parse_elf32(self.mdt)
        self.assertEqual([p["type_class"] for p in elf["phdrs"]], [7, 1, 2])

    def test_hash_phdr_filesz(self):
        elf = probe.parse_elf32(self.mdt)
        with open(self.paths["adsp_dtb.hash"], "rb") as handle:
            hash_size = len(handle.read())
        self.assertEqual(elf["phdrs"][2]["filesz"], hash_size)

    def test_bad_magic_rejected(self):
        with self.assertRaises(probe.ProbeError):
            probe.parse_elf32(b"NOTELF" + bytes(64))

    def test_truncated_header_rejected(self):
        with self.assertRaises(probe.ProbeError):
            probe.parse_elf32(self.mdt[:20])

    def test_phdr_table_past_eof(self):
        bad = bytearray(self.mdt)
        bad[44:46] = (200).to_bytes(2, "little")
        with self.assertRaises(probe.ProbeError):
            probe.parse_elf32(bytes(bad))


class HashSegmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="mdt-probe-hash-")
        cls.paths = fixtures.build_fixture(cls.tmp)
        with open(cls.paths["adsp_dtb.hash"], "rb") as handle:
            cls.hash_seg = handle.read()

    def test_header_size(self):
        parsed = probe.parse_hash_segment(self.hash_seg)
        self.assertEqual(parsed["fields"]["header_size"], 24)

    def test_table_length_field(self):
        parsed = probe.parse_hash_segment(self.hash_seg)
        self.assertEqual(parsed["fields"]["table_length"], 144)

    def test_slot_count(self):
        parsed = probe.parse_hash_segment(self.hash_seg)
        self.assertEqual(parsed["slot_count"], 3)

    def test_slot_offsets_consecutive(self):
        parsed = probe.parse_hash_segment(self.hash_seg)
        offsets = [s["offset"] for s in parsed["slots"]]
        self.assertEqual(offsets, [0x120, 0x150, 0x180])

    def test_zero_slot_detected(self):
        parsed = probe.parse_hash_segment(self.hash_seg)
        self.assertEqual([s["is_zero"] for s in parsed["slots"]],
                         [False, False, True])

    def test_table_length_matches_slots(self):
        parsed = probe.parse_hash_segment(self.hash_seg)
        self.assertEqual(parsed["fields"]["table_length"],
                         parsed["slot_count"] * 48)

    def test_short_buffer_rejected(self):
        with self.assertRaises(probe.ProbeError):
            probe.parse_hash_segment(bytes(64))

    def test_bad_header_size_rejected(self):
        bad = bytearray(self.hash_seg)
        bad[8:12] = (99).to_bytes(4, "little")
        with self.assertRaises(probe.ProbeError):
            probe.parse_hash_segment(bytes(bad))

    def test_non_multiple_table_rejected(self):
        bad = bytearray(self.hash_seg)
        bad[0x14:0x18] = (100).to_bytes(4, "little")
        with self.assertRaises(probe.ProbeError):
            probe.parse_hash_segment(bytes(bad))

    def test_table_past_eof_rejected(self):
        bad = bytearray(self.hash_seg)
        bad[0x14:0x18] = (48 * 100).to_bytes(4, "little")
        with self.assertRaises(probe.ProbeError):
            probe.parse_hash_segment(bytes(bad))


class VerifyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="mdt-probe-verify-")
        cls.paths = fixtures.build_fixture(cls.tmp)
        with open(cls.paths["adsp_dtb.mdt"], "rb") as handle:
            cls.mdt = handle.read()
        with open(cls.paths["adsp_dtb.hash"], "rb") as handle:
            cls.hash_seg = handle.read()
        cls.segments = {}
        for name in ("adsp_dtb.b00", "adsp_dtb.b01"):
            with open(cls.paths[name], "rb") as handle:
                cls.segments[name] = handle.read()

    def test_slots_verified(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertEqual(report["verified_count"], 2)

    def test_zero_slot_count(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertEqual(report["zero_count"], 1)

    def test_matched_names(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        names = [c["matched_segment"] for c in report["slot_checks"]]
        self.assertEqual(names, ["adsp_dtb.b00", "adsp_dtb.b01", None])

    def test_physical_join(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertTrue(report["physical_mdt_is_b00_plus_hash"])

    def test_tampered_segment_fails(self):
        tampered = dict(self.segments)
        tampered["adsp_dtb.b01"] = b"\x00" + tampered["adsp_dtb.b01"][1:]
        report = probe.probe(self.mdt, self.hash_seg, tampered)
        self.assertEqual(report["verified_count"], 1)

    def test_join_false_when_hash_mismatched(self):
        report = probe.probe(self.mdt, self.hash_seg + bytes(4), self.segments)
        self.assertFalse(report["physical_mdt_is_b00_plus_hash"])

    def test_slot_map_consistent(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertTrue(report["slot_map_consistent"])
        self.assertEqual(len(report["slot_map"]), 3)

    def test_slot_map_hash_segment_row(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        last = report["slot_map"][-1]
        self.assertEqual(last["expected"], "hash-segment-itself")
        self.assertTrue(last["is_zero"])

    def test_brief_runs(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        text = probe.brief(report)
        self.assertIn("verified=2/3", text)


@unittest.skipUnless(real_available(), "real FP6 dump not present")
class RealFp6Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def read(name):
            with open(os.path.join(REAL_DIR, name), "rb") as handle:
                return handle.read()
        cls.mdt = read("adsp.mdt")
        cls.hash_seg = read("adsp.b47")
        cls.dtb_mdt = read("adsp_dtb.mdt")
        cls.dtb_hash = read("adsp_dtb.b02")
        cls.segments = {}
        for name in sorted(os.listdir(REAL_DIR)):
            if name.startswith("adsp.b") and name != "adsp.b47":
                cls.segments[name] = read(name)

    def test_adsp_machine_hexagon(self):
        elf = probe.parse_elf32(self.mdt)
        self.assertEqual(elf["e_machine"], 164)

    def test_adsp_phnum(self):
        elf = probe.parse_elf32(self.mdt)
        self.assertEqual(elf["e_phnum"], 48)

    def test_adsp_hash_phdr_index(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertEqual(report["hash_phdr_indexes"], [47])

    def test_adsp_join(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertTrue(report["physical_mdt_is_b00_plus_hash"])

    def test_adsp_slots(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertEqual(report["hash"]["slot_count"], 48)
        self.assertEqual(report["verified_count"], 45)
        self.assertEqual(report["zero_count"], 3)

    def test_adsp_first_two_slots_are_b00_b01(self):
        with open(os.path.join(REAL_DIR, "adsp.b00"), "rb") as handle:
            b00 = handle.read()
        with open(os.path.join(REAL_DIR, "adsp.b01"), "rb") as handle:
            b01 = handle.read()
        parsed = probe.parse_hash_segment(self.hash_seg)
        self.assertEqual(parsed["slots"][0]["digest"],
                         hashlib.sha384(b00).digest())
        self.assertEqual(parsed["slots"][1]["digest"],
                         hashlib.sha384(b01).digest())

    def test_dtb_machine(self):
        elf = probe.parse_elf32(self.dtb_mdt)
        self.assertEqual(elf["e_machine"], 1)

    def test_dtb_slots(self):
        report = probe.probe(self.dtb_mdt, self.dtb_hash)
        self.assertEqual(report["hash"]["slot_count"], 3)
        self.assertEqual(report["hash_phdr_indexes"], [2])

    def test_dtb_first_two_slots_are_b00_b01(self):
        with open(os.path.join(REAL_DIR, "adsp_dtb.b00"), "rb") as handle:
            b00 = handle.read()
        with open(os.path.join(REAL_DIR, "adsp_dtb.b01"), "rb") as handle:
            b01 = handle.read()
        parsed = probe.parse_hash_segment(self.dtb_hash)
        self.assertEqual(parsed["slots"][0]["digest"],
                         hashlib.sha384(b00).digest())
        self.assertEqual(parsed["slots"][1]["digest"],
                         hashlib.sha384(b01).digest())

    def test_dtb_join(self):
        report = probe.probe(self.dtb_mdt, self.dtb_hash)
        self.assertTrue(report["physical_mdt_is_b00_plus_hash"])

    def test_adsp_slot_map_consistent(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertTrue(report["slot_map_consistent"])
        zeroes = [r["index"] for r in report["slot_map"] if r["is_zero"]]
        self.assertEqual(zeroes, [24, 46, 47])

    def test_dtb_slot_map_consistent(self):
        report = probe.probe(self.dtb_mdt, self.dtb_hash)
        self.assertTrue(report["slot_map_consistent"])
        zeroes = [r["index"] for r in report["slot_map"] if r["is_zero"]]
        self.assertEqual(zeroes, [2])

    def test_logic_split_detected(self):
        report = probe.probe(self.dtb_mdt, self.dtb_hash)
        self.assertTrue(report["logic_split"])


if __name__ == "__main__":
    unittest.main()
