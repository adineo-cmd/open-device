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

REAL_DIR = ("/home/aditya/.zcode/workspace/draft-6b0eaffc-c308-4302-94d4-"
            "244a23b47158/downloads/lineage-fp6/extracted/trees/modem/image")

REAL_PAIRS = (
    ("modem", "modem.mdt", "modem.b30", 164, 31, 27, 4),
    ("adsp", "adsp.mdt", "adsp.b47", 164, 48, 45, 3),
    ("adsp_dtb", "adsp_dtb.mdt", "adsp_dtb.b02", 1, 3, 2, 1),
    ("cdsp_dtb", "cdsp_dtb.mdt", "cdsp_dtb.b02", 1, 3, 2, 1),
)


def real_available():
    return all(os.path.exists(os.path.join(REAL_DIR, mdt))
               for _n, mdt, _h, _m, _p, _v, _z in REAL_PAIRS)


def read_bytes(path):
    with open(path, "rb") as handle:
        return handle.read()


class ElfTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="modem-probe-elf-")
        cls.paths = fixtures.build_fixture(cls.tmp)
        cls.mdt = read_bytes(cls.paths["modem.mdt"])

    def test_magic(self):
        self.assertEqual(self.mdt[:4], b"\x7fELF")

    def test_class_and_endianness(self):
        self.assertEqual((self.mdt[4], self.mdt[5]), (1, 1))

    def test_header_fields(self):
        elf = probe.parse_elf32(self.mdt)
        self.assertEqual(elf["e_type"], 2)
        self.assertEqual(elf["e_machine"], 1)
        self.assertEqual(elf["e_entry"], 0x9E580000)
        self.assertEqual(elf["e_phnum"], 4)

    def test_phdr_count_matches(self):
        elf = probe.parse_elf32(self.mdt)
        self.assertEqual(len(elf["phdrs"]), 4)

    def test_hash_phdr_flagged(self):
        elf = probe.parse_elf32(self.mdt)
        self.assertEqual([p["is_hash"] for p in elf["phdrs"]],
                         [False, False, False, True])

    def test_type_class_mask(self):
        elf = probe.parse_elf32(self.mdt)
        self.assertEqual([p["type_class"] for p in elf["phdrs"]],
                         [7, 1, 1, 2])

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


class HashHeaderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="modem-probe-hdr-")
        cls.paths = fixtures.build_fixture(cls.tmp)
        cls.hash_seg = read_bytes(cls.paths["modem.hash"])

    def test_header_is_288_bytes(self):
        self.assertEqual(probe.HEADER_SIZE, 0x120)

    def test_table_length(self):
        header = probe.parse_hash_header(self.hash_seg)
        self.assertEqual(header["table_length"], 192)

    def test_slot_count(self):
        header = probe.parse_hash_header(self.hash_seg)
        self.assertEqual(header["slot_count"], 4)

    def test_sig_and_cert_lengths(self):
        header = probe.parse_hash_header(self.hash_seg)
        self.assertEqual(header["sig_length"], 104)
        self.assertEqual(header["cert_length"], 3360)

    def test_region_offsets_tile(self):
        header = probe.parse_hash_header(self.hash_seg)
        self.assertEqual(header["table_offset"], 0x120)
        self.assertEqual(header["sig_offset"],
                         header["table_offset"] + header["table_length"])
        self.assertEqual(header["cert_offset"],
                         header["sig_offset"] + header["sig_length"])

    def test_tail_matches_exactly(self):
        header = probe.parse_hash_header(self.hash_seg)
        self.assertTrue(header["tail_matches"])
        self.assertEqual(header["tail_slack"], 0)
        self.assertEqual(header["declared_total"], len(self.hash_seg))

    def test_short_buffer_rejected(self):
        with self.assertRaises(probe.ProbeError):
            probe.parse_hash_header(bytes(64))

    def test_non_multiple_table_rejected(self):
        bad = bytearray(self.hash_seg)
        bad[0x14:0x18] = (100).to_bytes(4, "little")
        with self.assertRaises(probe.ProbeError):
            probe.parse_hash_header(bytes(bad))

    def test_regions_past_eof_rejected(self):
        bad = bytearray(self.hash_seg)
        bad[0x24:0x28] = (99999).to_bytes(4, "little")
        with self.assertRaises(probe.ProbeError):
            probe.parse_hash_header(bytes(bad))


class SlotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="modem-probe-slots-")
        cls.paths = fixtures.build_fixture(cls.tmp)
        cls.hash_seg = read_bytes(cls.paths["modem.hash"])
        cls.header = probe.parse_hash_header(cls.hash_seg)

    def test_slot_offsets_consecutive(self):
        slots = probe.extract_slots(self.hash_seg, self.header)
        self.assertEqual([s["offset"] for s in slots],
                         [0x120, 0x150, 0x180, 0x1B0])

    def test_zero_slot_detected(self):
        slots = probe.extract_slots(self.hash_seg, self.header)
        self.assertEqual([s["is_zero"] for s in slots],
                         [False, False, False, True])

    def test_slot_map_consistent(self):
        elf = probe.parse_elf32(read_bytes(self.paths["modem.mdt"]))
        slots = probe.extract_slots(self.hash_seg, self.header)
        rows = probe.slot_map(elf, slots)
        self.assertTrue(all(r["consistent"] for r in rows))
        self.assertEqual(len(rows), 4)

    def test_slot_map_hash_segment_row(self):
        elf = probe.parse_elf32(read_bytes(self.paths["modem.mdt"]))
        slots = probe.extract_slots(self.hash_seg, self.header)
        rows = probe.slot_map(elf, slots)
        self.assertEqual(rows[-1]["expected"], "hash-segment-itself")
        self.assertTrue(rows[-1]["is_zero"])

    def test_slot_map_count_mismatch_rejected(self):
        elf = probe.parse_elf32(read_bytes(self.paths["modem.mdt"]))
        slots = probe.extract_slots(self.hash_seg, self.header)
        with self.assertRaises(probe.ProbeError):
            probe.slot_map(elf, slots[:-1])


class DerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="modem-probe-der-")
        cls.paths = fixtures.build_fixture(cls.tmp)
        cls.hash_seg = read_bytes(cls.paths["modem.hash"])
        cls.header = probe.parse_hash_header(cls.hash_seg)

    def test_signature_is_sequence_of_two_ints(self):
        sig = self.hash_seg[self.header["sig_offset"]:
                            self.header["sig_offset"] + 104]
        parsed = probe.parse_der_signature(sig)
        self.assertEqual(parsed["der_length"], 102)
        self.assertEqual(parsed["declared_length"], 104)
        self.assertEqual(parsed["padding"], 2)

    def test_signature_integers_recovered(self):
        sig = self.hash_seg[self.header["sig_offset"]:
                            self.header["sig_offset"] + 104]
        parsed = probe.parse_der_signature(sig)
        self.assertEqual(parsed["r"], 0x1234567890ABCDEF)
        self.assertEqual(parsed["s"], 0x0FEDCBA098765432)

    def test_signature_not_sequence_rejected(self):
        with self.assertRaises(probe.ProbeError):
            probe.parse_der_signature(b"\x02\x01\x01")

    def test_signature_short_rejected(self):
        with self.assertRaises(probe.ProbeError):
            probe.parse_der_signature(b"\x30")

    def test_der_read_rejects_huge_length(self):
        with self.assertRaises(probe.ProbeError):
            probe.der_read(b"\x30\x85\x00\x00\x00\x00\x01", 0)

    def test_der_read_rejects_truncation(self):
        with self.assertRaises(probe.ProbeError):
            probe.der_read(b"\x30\x10\x00", 0)

    def test_three_certificates_parsed(self):
        certs = probe.parse_certificates(
            self.hash_seg[self.header["cert_offset"]:
                          self.header["cert_offset"] + 3360])
        self.assertEqual(certs["count"], 3)

    def test_certificates_consume_before_filler(self):
        certs = probe.parse_certificates(
            self.hash_seg[self.header["cert_offset"]:
                          self.header["cert_offset"] + 3360])
        self.assertLess(certs["consumed"], 3360)
        self.assertTrue(certs["filler_all_ff"])

    def test_certificates_carry_p384_oid(self):
        certs = probe.parse_certificates(
            self.hash_seg[self.header["cert_offset"]:
                          self.header["cert_offset"] + 3360])
        self.assertTrue(all(c["has_p384"] for c in certs["certs"]))

    def test_root_is_self_signed(self):
        certs = probe.parse_certificates(
            self.hash_seg[self.header["cert_offset"]:
                          self.header["cert_offset"] + 3360])
        self.assertEqual([c["self_signed"] for c in certs["certs"]],
                         [False, False, True])

    def test_certificate_sha256_is_stable(self):
        certs = probe.parse_certificates(
            self.hash_seg[self.header["cert_offset"]:
                          self.header["cert_offset"] + 3360])
        first = certs["certs"][0]
        raw = self.hash_seg[self.header["cert_offset"]:
                            self.header["cert_offset"] + first["length"]]
        self.assertEqual(first["sha256"], hashlib.sha256(raw).hexdigest())


class ProbeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="modem-probe-full-")
        cls.paths = fixtures.build_fixture(cls.tmp)
        cls.mdt = read_bytes(cls.paths["modem.mdt"])
        cls.hash_seg = read_bytes(cls.paths["modem.hash"])
        cls.segments = {}
        for name in ("modem.b00", "modem.b01", "modem.b02"):
            cls.segments[name] = read_bytes(cls.paths[name])

    def test_physical_join(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertTrue(report["physical_mdt_is_b00_plus_hash"])

    def test_join_false_when_hash_mismatched(self):
        report = probe.probe(self.mdt, self.hash_seg + bytes(4), self.segments)
        self.assertFalse(report["physical_mdt_is_b00_plus_hash"])

    def test_hash_phdr_index(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertEqual(report["hash_phdr_indexes"], [3])

    def test_verified_and_zero_counts(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertEqual(report["verified_count"], 3)
        self.assertEqual(report["zero_count"], 1)

    def test_matched_names(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertEqual([c["matched_segment"] for c in report["slot_checks"]],
                         ["modem.b00", "modem.b01", "modem.b02", None])

    def test_tampered_segment_detected(self):
        tampered = dict(self.segments)
        tampered["modem.b01"] = b"\x00" + tampered["modem.b01"][1:]
        report = probe.probe(self.mdt, self.hash_seg, tampered)
        self.assertEqual(report["verified_count"], 2)

    def test_signed_range_is_header_plus_table(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertEqual(len(report["signed_range"]),
                         probe.HEADER_SIZE + report["header"]["table_length"])
        self.assertEqual(report["signed_range"],
                         self.hash_seg[:report["header"]["table_end"]])

    def test_signed_range_excludes_signature(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertNotIn(self.hash_seg[report["header"]["sig_offset"]:],
                         [report["signed_range"]])

    def test_brief_runs(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        text = probe.brief(report)
        self.assertIn("verified=3/4", text)
        self.assertIn("tail_ok=True", text)

    def test_logic_split_detected(self):
        report = probe.probe(self.mdt, self.hash_seg, self.segments)
        self.assertTrue(report["logic_split"])


class TailClassTests(unittest.TestCase):
    def test_known_3752(self):
        result = probe.classify_tail(3752, 31)
        self.assertTrue(result["known"])
        self.assertEqual(result["predicted_total"], 3752 + 48 * 31)

    def test_known_6416(self):
        result = probe.classify_tail(6416, 30)
        self.assertTrue(result["known"])

    def test_known_6568(self):
        result = probe.classify_tail(6568, 31)
        self.assertTrue(result["known"])

    def test_unknown_tail_reported_not_guessed(self):
        result = probe.classify_tail(5228, 38)
        self.assertFalse(result["known"])
        self.assertIsNone(result["decomposition"])


@unittest.skipUnless(real_available(), "real FP6 dump not present")
class RealFp6Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reports = {}
        for name, mdt, hsh, _m, _p, _v, _z in REAL_PAIRS:
            mdt_bytes = read_bytes(os.path.join(REAL_DIR, mdt))
            hash_bytes = read_bytes(os.path.join(REAL_DIR, hsh))
            segments = {}
            prefix = mdt[:-4]
            for entry in sorted(os.listdir(REAL_DIR)):
                if (entry.startswith(prefix + ".b") and entry != hsh
                        and entry[len(prefix) + 1:][1:].isdigit()):
                    segments[entry] = read_bytes(os.path.join(REAL_DIR, entry))
            cls.reports[name] = probe.probe(mdt_bytes, hash_bytes, segments)

    def test_machine_and_phnum(self):
        for name, _mdt, _h, machine, phnum, _v, _z in REAL_PAIRS:
            elf = self.reports[name]["elf"]
            self.assertEqual(elf["e_machine"], machine, name)
            self.assertEqual(elf["e_phnum"], phnum, name)

    def test_tail_matches_on_every_family(self):
        for name, _mdt, _h, _m, _p, _v, _z in REAL_PAIRS:
            self.assertTrue(self.reports[name]["header"]["tail_matches"], name)

    def test_physical_join_on_every_family(self):
        for name, _mdt, _h, _m, _p, _v, _z in REAL_PAIRS:
            self.assertTrue(
                self.reports[name]["physical_mdt_is_b00_plus_hash"], name)

    def test_slot_map_on_every_family(self):
        for name, _mdt, _h, _m, _p, _v, _z in REAL_PAIRS:
            self.assertTrue(self.reports[name]["slot_map_consistent"], name)

    def test_verified_and_zero_counts(self):
        for name, _mdt, _h, _m, _p, verified, zeroes in REAL_PAIRS:
            report = self.reports[name]
            self.assertEqual(report["verified_count"], verified, name)
            self.assertEqual(report["zero_count"], zeroes, name)

    def test_signature_is_ecdsa_p384(self):
        for name, _mdt, _h, _m, _p, _v, _z in REAL_PAIRS:
            sig = self.reports[name]["signature"]
            self.assertIsNotNone(sig, name)
            self.assertGreaterEqual(sig["r_bits"], 380, name)
            self.assertGreaterEqual(sig["s_bits"], 380, name)
            self.assertLessEqual(sig["der_length"], 104, name)

    def test_three_certificates_with_p384(self):
        for name, _mdt, _h, _m, _p, _v, _z in REAL_PAIRS:
            certs = self.reports[name]["certificates"]
            self.assertEqual(certs["count"], 3, name)
            self.assertTrue(all(c["has_p384"] for c in certs["certs"]), name)
            self.assertTrue(
                all(c["has_ecdsa_sha384"] for c in certs["certs"]), name)

    def test_no_rsa_in_any_chain(self):
        for name, _mdt, _h, _m, _p, _v, _z in REAL_PAIRS:
            certs = self.reports[name]["certificates"]
            self.assertFalse(any(c["has_rsa"] for c in certs["certs"]), name)

    def test_root_self_signed_once(self):
        for name, _mdt, _h, _m, _p, _v, _z in REAL_PAIRS:
            certs = self.reports[name]["certificates"]
            self.assertEqual(
                sum(1 for c in certs["certs"] if c["self_signed"]), 1, name)

    def test_shared_root_and_intermediate_across_families(self):
        roots = set()
        intermediates = set()
        for name, _mdt, _h, _m, _p, _v, _z in REAL_PAIRS:
            certs = self.reports[name]["certificates"]["certs"]
            intermediates.add(certs[1]["sha256"])
            roots.add(certs[2]["sha256"])
        self.assertEqual(len(roots), 1)
        self.assertEqual(len(intermediates), 1)

    def test_leaf_certificate_differs_per_family(self):
        leaves = set()
        for name, _mdt, _h, _m, _p, _v, _z in REAL_PAIRS:
            leaves.add(self.reports[name]["certificates"]["certs"][0]["sha256"])
        self.assertEqual(len(leaves), 4)

    def test_modem_identity_string_is_milos(self):
        data = read_bytes(os.path.join(REAL_DIR, "modem.b19"))
        marker = b"IMAGE_VARIANT_STRING="
        start = data.find(marker)
        self.assertGreaterEqual(start, 0)
        variant = data[start + len(marker):].split(b"\x00")[0]
        self.assertEqual(variant, b"milos.genmag.prodQ")

    def test_cert_filler_is_ff(self):
        for name, _mdt, _h, _m, _p, _v, _z in REAL_PAIRS:
            self.assertTrue(
                self.reports[name]["certificates"]["filler_all_ff"], name)


if __name__ == "__main__":
    unittest.main()
