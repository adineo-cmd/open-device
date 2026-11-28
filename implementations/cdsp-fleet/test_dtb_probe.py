#!/usr/bin/env python3
"""CLEAN-ROOM STATEMENT: tests written against observed byte layouts only;
no proprietary bytes are embedded or committed. Real-file checks read the
fp6 dump in place and skip when absent."""
import hashlib
import os
import struct
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dtb_probe as d
import make_dtb_fixture as f

REAL = "/home/aditya/.zcode/workspace/draft-6b0eaffc-c308-4302-94d4-244a23b47158/downloads/lineage-fp6/extracted/trees/modem/image"
HAS_FP6 = os.path.isfile(os.path.join(REAL, "cdsp_dtb.b01"))


class FixtureTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="dtb-probe-fixture-")
        cls.paths = f.write_fixture(cls.tmp)
        cls.b00 = open(cls.paths["b00"], "rb").read()
        cls.b01 = open(cls.paths["b01"], "rb").read()
        cls.b02 = open(cls.paths["b02"], "rb").read()
        cls.mdt = open(cls.paths["mdt"], "rb").read()

    def test_fixture_sizes(self):
        self.assertEqual((len(self.b00), len(self.b02), len(self.mdt)),
                         (148, 3896, 4044))

    def test_fixture_deterministic(self):
        again = f.write_fixture(tempfile.mkdtemp())
        for suffix in ("b00", "b01", "b02", "mdt"):
            with open(again[suffix], "rb") as handle:
                self.assertEqual(handle.read(), open(self.paths[suffix], "rb").read())
        self.assertEqual(self.mdt, f.make_mdt(self.b00, len(self.b01), self.b02))

    def test_fixture_mdt_layout(self):
        self.assertEqual(self.mdt[:148], self.b00)
        self.assertEqual(self.mdt[148:], self.b02)
        self.assertNotEqual(self.mdt[148:], self.b01)

    def test_fixture_digests(self):
        self.assertEqual(d.verify_digests(self.b02, self.b00, self.b01),
                         {"b00": True, "b01": True})

    def test_fixture_b02_layout(self):
        info = d.parse_hash_segment(self.b02)
        self.assertEqual(info["prefix_len"], 24)
        self.assertEqual(info["slot_count"], 16)
        self.assertEqual(info["der_offset"], 0x218)
        self.assertEqual(info["der_zone_len"], len(self.b02) - 0x218)

    def test_fixture_dtb(self):
        dtb = f.make_dtb()
        info = d.parse_fdt(dtb, 0)
        self.assertEqual(info["header"]["magic"], 0xD00DFEED)
        self.assertEqual(info["header"]["version"], 17)
        self.assertEqual(info["header"]["last_comp_version"], 16)
        self.assertEqual(info["header"]["off_dt_struct"], 56)
        self.assertEqual(info["top_level_nodes"], ["soc"])

    def test_fixture_cfgl(self):
        info = d.parse_cfgl(self.b01)
        self.assertEqual(info["fields"]["magic"], 0x4C474643)
        self.assertEqual(info["fields"]["u4_count"], 1)
        self.assertEqual(info["fields"]["u4_version"], 2)
        self.assertEqual(len(info["records"]), 1)

    def test_probe_file_fixture(self):
        info = d.probe_file(self.paths["b01"])
        self.assertEqual(info["kind"], "cfgl")
        self.assertEqual(len(info["dtbs"]), 1)


class ElfTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="dtb-probe-elf-")
        cls.paths = f.write_fixture(cls.tmp)
        cls.mdt = open(cls.paths["mdt"], "rb").read()

    def test_elf_magic(self):
        self.assertEqual(self.mdt[:4], b"\x7fELF")

    def test_elf_class(self):
        self.assertEqual(self.mdt[4], 1)

    def test_elf_endianness(self):
        self.assertEqual(self.mdt[5], 1)

    def test_elf_type(self):
        self.assertEqual(d.parse_elf32_mdt(self.mdt)["e_type"], 2)

    def test_elf_machine(self):
        self.assertEqual(d.parse_elf32_mdt(self.mdt)["e_machine"], 1)

    def test_elf_entry(self):
        self.assertEqual(d.parse_elf32_mdt(self.mdt)["e_entry"], 0x9E500000)

    def test_elf_phoff(self):
        self.assertEqual(d.parse_elf32_mdt(self.mdt)["e_phoff"], 52)

    def test_elf_phnum(self):
        self.assertEqual(d.parse_elf32_mdt(self.mdt)["e_phnum"], 3)

    def test_elf_flags(self):
        self.assertEqual(d.parse_elf32_mdt(self.mdt)["e_flags"], 5)

    def test_elf_ehsize(self):
        self.assertEqual(d.parse_elf32_mdt(self.mdt)["e_ehsize"], 52)

    def test_elf_phentsize(self):
        self.assertEqual(d.parse_elf32_mdt(self.mdt)["e_phentsize"], 32)

    def test_elf_phdr_zero(self):
        p = d.parse_elf32_mdt(self.mdt)["phdrs"][0]
        self.assertEqual((p["type"], p["flags"], p["filesz"], p["memsz"]),
                         (0, 0x07000000, 148, 0))

    def test_elf_phdr_one(self):
        p = d.parse_elf32_mdt(self.mdt)["phdrs"][1]
        self.assertEqual((p["type"], p["offset"], p["vaddr"], p["paddr"]),
                         (1, 0x94, 0x9E500000, 0x9E500000))

    def test_elf_phdr_two(self):
        p = d.parse_elf32_mdt(self.mdt)["phdrs"][2]
        self.assertEqual((p["type"], p["flags"], p["offset"], p["align"]),
                         (0, 0x02000000, 0x10000, 4096))

    def test_elf_phdr_two_past_eof(self):
        p = d.parse_elf32_mdt(self.mdt)["phdrs"][2]
        self.assertGreater(p["offset"], len(self.mdt))

    def test_elf_no_phdr_ends_at_eof(self):
        e = d.parse_elf32_mdt(self.mdt)
        self.assertFalse(any(p["offset"] + p["filesz"] == len(self.mdt)
                             for p in e["phdrs"]))

    def test_malformed_elf(self):
        with self.assertRaises(d.ProbeError):
            d.parse_elf32_mdt(b"NOPE")

    def test_malformed_cfgl(self):
        with self.assertRaises(d.ProbeError):
            d.parse_cfgl(b"NOPE" * 16)

    def test_malformed_fdt(self):
        with self.assertRaises(d.ProbeError):
            d.parse_fdt(b"NOPE" * 16, 0)


@unittest.skipUnless(HAS_FP6, "fp6 dump not present")
class RealFp6Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b00 = open(os.path.join(REAL, "cdsp_dtb.b00"), "rb").read()
        cls.b01 = open(os.path.join(REAL, "cdsp_dtb.b01"), "rb").read()
        cls.b02 = open(os.path.join(REAL, "cdsp_dtb.b02"), "rb").read()
        cls.mdt = open(os.path.join(REAL, "cdsp_dtb.mdt"), "rb").read()

    def test_real_sizes(self):
        self.assertEqual((len(self.b00), len(self.b01), len(self.b02),
                          len(self.mdt)), (148, 62764, 3896, 4044))

    def test_real_md5s(self):
        self.assertEqual(hashlib.md5(self.mdt).hexdigest(),
                         "3a25707a0b09aaf9fce2b7062769bac1")
        self.assertEqual(hashlib.md5(self.b00).hexdigest(),
                         "b393577dd7f6bf3db64967b14a2eb64b")
        self.assertEqual(hashlib.md5(self.b01).hexdigest(),
                         "bf3927bda4798daed7813ce2d099c401")
        self.assertEqual(hashlib.md5(self.b02).hexdigest(),
                         "0cdf8e39455407f80493a852072942c8")

    def test_real_mdt_prefix(self):
        self.assertEqual(self.mdt[:148], self.b00)

    def test_real_mdt_suffix(self):
        self.assertEqual(self.mdt[148:], self.b02)

    def test_real_mdt_not_b01(self):
        self.assertNotEqual(self.mdt[148:], self.b01)

    def test_real_mdt_size_invariant(self):
        self.assertEqual(148 + len(self.b02), len(self.mdt))

    def test_real_elf(self):
        e = d.parse_elf32_mdt(self.mdt)
        self.assertEqual((e["e_machine"], e["e_type"], e["e_entry"],
                          e["e_phoff"], e["e_phnum"], e["e_flags"],
                          e["e_ehsize"], e["e_phentsize"]),
                         (1, 2, 0x9E500000, 52, 3, 5, 52, 32))

    def test_real_phdr_hashes(self):
        p = d.parse_elf32_mdt(self.mdt)["phdrs"]
        self.assertEqual(p[0]["flags"], 0x07000000)
        self.assertEqual((p[1]["offset"], p[1]["flags"], p[1]["filesz"]),
                         (0x94, 0x09000007, 62764))
        self.assertEqual((p[2]["offset"], p[2]["flags"], p[2]["filesz"]),
                         (0x10000, 0x02000000, 3896))

    def test_real_digests(self):
        self.assertEqual(d.verify_digests(self.b02, self.b00, self.b01),
                         {"b00": True, "b01": True})

    def test_real_hash_segment(self):
        h = d.parse_hash_segment(self.b02)
        self.assertEqual((h["slot_count"], h["nonzero_slots"],
                          h["der_offset"], h["der_zone_len"]),
                         (16, 11, 0x218, 3360))

    def test_real_cfgl_fields(self):
        f = d.parse_cfgl(self.b01)["fields"]
        self.assertEqual((f["magic"], f["u4_count"], f["u4_version"],
                          f["u8_header_len"], f["u16_first_offset"],
                          f["u20_first_length"], f["u24"], f["u28"],
                          f["u32"], f["u36"]),
                         (0x4C474643, 1, 2, 84, 84, 62680,
                          0x01000000, 0x009B0000, 0, 0))

    def test_real_cfgl_record(self):
        r = d.parse_cfgl(self.b01)["records"][0]
        self.assertEqual((r["offset"], r["length"], r["name_len"], r["name"],
                          r["descriptor_offset"], r["end_of_descriptor"]),
                         (84, 62680, 34,
                          "default_process-milos-1.0-cdsp.dtb", 16, 80))

    def test_real_fdt_header(self):
        h = d.parse_fdt(self.b01, 84)["header"]
        self.assertEqual((h["magic"], h["totalsize"], h["off_dt_struct"],
                          h["off_dt_strings"], h["off_mem_rsvmap"],
                          h["version"], h["last_comp_version"],
                          h["boot_cpuid_phys"], h["size_dt_strings"],
                          h["size_dt_struct"]),
                         (0xD00DFEED, 62680, 56, 52548, 40, 17, 16, 0,
                          10131, 52492))

    def test_real_fdt_ends_at_eof(self):
        self.assertTrue(d.parse_fdt(self.b01, 84)["ends_at_eof"])

    def test_real_probe(self):
        info = d.probe_file(os.path.join(REAL, "cdsp_dtb.b01"))
        self.assertEqual(info["kind"], "cfgl")
        self.assertEqual(len(info["dtbs"]), 1)

    def test_real_adsp_mdt(self):
        m = open(os.path.join(REAL, "adsp_dtb.mdt"), "rb").read()
        e = d.parse_elf32_mdt(m)
        self.assertEqual((len(m), e["e_entry"]), (4044, 0x9E580000))
        self.assertEqual(e["phdrs"][2]["offset"], 0x17000)
        self.assertEqual(e["phdrs"][1]["filesz"], 93164)

    def test_real_adsp_cfgl(self):
        b = open(os.path.join(REAL, "adsp_dtb.b01"), "rb").read()
        c = d.parse_cfgl(b)
        self.assertEqual(c["fields"]["u4_count"], 4)
        self.assertEqual([r["offset"] for r in c["records"]],
                         [284, 86540, 88540, 90852])
        self.assertEqual([r["length"] for r in c["records"]],
                         [86256, 2000, 2312, 2312])


if __name__ == "__main__":
    unittest.main(verbosity=2)
