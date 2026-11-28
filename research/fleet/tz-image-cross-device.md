# `tz.img` across SDM845 / SM8250 / QCM6490 — ELF skeleton, metadata-signature split, and the `seg[10]` entropy question

**Issue:** #835 · **Analysis date:** 2026-11-29 · **Evidence classes:** `[F]` measured from bytes with command output · `[I]` inference from stated facts · `[N]` honest negative · `[U]` unresolved.

CLEAN-ROOM STATEMENT: written from bytes read in place on three real dumps. No proprietary payload is reproduced; only sizes, offsets, public header fields, hashes and already-committed subject strings are recorded. Nothing here is disassembled or decompressed.

## 0. Gate -1 — committed work this extends

- `research/fleet/dsp-tz-map.md` (16,566 B) — enchilada QSEE ELF64 segment map, identity strings, `seg[10]` entropy 6.640 open question, generic cert-chain strings. **Kept in place.**
- `research/qualcomm/docs/trustzone-census.md` (9,355 B) — FP6 census of monolithic AArch64 ELF partition images (45 phdrs). **Kept in place.**
- Parsers: `implementations/hexagon-qdsp6/`, `implementations/pil-manifests/`. Not rebuilt.

This document adds the **cross-device** comparison and resolves the `seg[10]` question from the issue statement. The single-device enchilada map and FP6 census remain the authorities for their own details.

## 1. Gate 0 — prior art

Exact GitHub code-search queries, counts read from the API, access 2026-11-28:

| # | query | hits |
|---|---|---:|
| 1 | `"TZ.XF.5" "QSEE"` | 49 |
| 2 | `"QSEE" "seg[10]" entropy` | 0 |
| 3 | `"QSEE Attestation Root CA"` | 204 |
| 4 | `"QSEE" "ELF64" "phnum" "tz.img"` | 0 |
| 5 | `"qsee" "hash table" "certificate" "metadata"` | 201 |
| 6 | `"LANAIAAAAANAZT"` | 51 |
| 7 | `"tz.img" "AArch64" "ET_EXEC"` | 1 |
| 8 | `"QSEE" "PT_NULL" "metadata" "signing"` | 1 |
| 9 | `"qualcomm" "trustzone" "tz.img" segment table` | 19 |
| 10 | `"QSEE" "OEM_ID_INDEPENDENT" "SW_ID" "HW_ID"` | 1 |

**Decision: PARTIAL.** Four smallest hits inspected at source: `gta4lunix/UniXNU-gta4l` `docs/stock-firmware-analysis-audit.md` (generic audit), `CrimsonGlory/wairz` `.planning/knowledge/hw-firmware-research-formats.md` (generic `.mdt`/`.bNN` glossary), `arzekrasr/MPSS.HA.1.1` `secboot.h` (secboot structures), `1shin-7/aosp-porting-guide` (partition list). None contains a cross-device `tz.img` comparison, a signature-rule derivation, or an answer to the `seg[10]` entropy question. Gate 0 is comment 7244098560.

## 2. Three real images

Read in place, ELF64 LSB `ET_EXEC`, `e_machine = 183` (AArch64), `e_ehsize = 64`, `e_phentsize = 56`, `e_phoff = 64`, no section headers (`e_shoff = 0`, `e_shnum = 0`) on all three.

| device / SoC | file | size B | md5 | phnum | `e_entry` | next RX segment vaddr |
|---|---|---:|---|---:|---|---|
| enchilada / SDM845 | `data-fetch/enchilada/tz.img` | 2,056,192 | `785583b96d12cb39cb3e64363863000e` | 17 | `0x14680000` | `0x14680000` = `e_entry` |
| instantnoodle / SM8250 | `data-fetch/second-device/instantnoodle/tz.img` | 3,194,880 | `e94b9b1b3a67066902cc5c730d07e7bb` | 23 | `0x14680000` | `0x14680000` = `e_entry` |
| FP6 / QCM6490 | extracted `partitions-tzbt/tz.img` | 4,034,560 | `c8fabd7a3166099ab1a9a247965d0c80` | 45 | `0x14693000` | `0x146a2000` ≠ `e_entry` |

`[F]` Segment 0 is `PT_NULL` with `p_offset = 0`, `p_filesz = 64 + 56·phnum` **exactly**, and its content is the ELF header plus the entire program-header table: 1,016 B (17 phdrs), 1,352 B (23), 2,584 B (45). Measured equality `b[0:p_filesz] == seg0[:p_filesz]` on all three. This gives the first cross-device invariant:

```
seg[0].p_filesz == e_phoff + e_phnum · e_phentsize = 64 + 56·phnum
```

`[F]` Identity strings move with the generation:

| device | `QC_IMAGE_VERSION_STRING` | variant | OEM image |
|---|---|---|---|
| enchilada | `TZ.XF.5.0.1.C5-00083.1` | `WAXAANAAA` | `CRM` |
| instantnoodle | `TZ.XF.5.8-00274` | `DARAANAAA` | `CRM` |
| FP6 | `TZ.XF.5.28.0-00021-LANAIAAAAANAZT-1` | `BAFAANAAA` | `be6181077ac3` |

The FP6 build ID matches the already-committed `trustzone-census.md`; this is corroboration, not a discovery.

## 3. The metadata segment is not a fixed `seg[1]` across generations

`[F]` enchilada and instantnoodle both place a large metadata blob at `seg[1]` (`p_type = PT_NULL`, flags `0x2200000`, `p_vaddr` in the `0x1c1e8000` / `0x1c3d6000` range), 19,992 B and 20,800 B. It begins with a small header whose `u32[1]` is 5 / 6, `u32[2] = 256`, `u32[3] = 6144`, `u32[4]` = 19,744 / 20,304, `u32[5]` = 544 / 1,104, `u32[6] = u32[8] = 0xffffffff`, `u32[7] = 256`. No file-format signature was found at its start; its internal layout remains `[U]`.

`[F]` FP6 has **no** `PT_NULL` metadata segment at all. Instead `seg[1]` is a normal `PT_LOAD` RX segment (flags 7, vaddr `0x14693000`, 8,192 B) and the certificate/hash material lives in the **last** program header, `seg[44]`, a `PT_NULL` with `p_flags = 0x02000000` (`QCOM_MDT_TYPE_HASH` mask) at `p_offset 0x3d5000`, `p_filesz = 12,960` B.

`[I]` This is the same `0x02000000` type marker used by split `.mdt` hash segments (`research/fleet/qualcomm-modem-mdt-hash-attestation.md`), reused inside a monolithic `tz.img`. The position moved from `seg[1]` to the final segment, so a parser must **search by flag mask**, not by index.

## 4. FP6 `seg[44]` — a full hash segment with two signature blocks

`[F]` The 12,960-B blob starts with the familiar hash-segment word group at offset **+4** (there is a leading zero u32):

```
u32[0x04] = 7      u32[0x08] = 24     u32[0x0c] = 224
u32[0x10] = 224    u32[0x14] = 2160   u32[0x18] = 104
u32[0x1c] = 3360   u32[0x20] = 104    u32[0x24] = 3360
u32[0x30] = 7      u32[0x38] = 3      u32[0x40] = 3
u32[0x50] = 0xa018
```

`[F]` The digest table starts at blob offset **0x200** (not 0x120 — the FP6 TZ variant shifts the header by 0xe0 relative to the compact modem variant). It has `2160/48 = 45` slots, exactly `phnum`. SHA-384 of each nonempty segment occupies slot `i` for `i = 0..43` — **42/42 matching** (one segment has `p_filesz = 0`). Slot 44 (the hash segment itself) is all-zero. No SHA-256 slot matched (0/43), so the digest algorithm is SHA-384 on this generation too.

`[F]` After the table, two successive 104-B signature regions and 3,360-B certificate regions tile the blob:

| block | signature offset | cert offset | leaf length | leaf SHA-256 (first 24 hex) | leaf subject |
|---|---:|---:|---:|---|---|
| A | 0xa70 (2,672) | 0xad8 (2,776) | 630 | `9a857fd4d7305482c63fff5b` | `C=US, ST=CA, L=San Diego, O=QUALCOMM, CN=CASS - SBL4` |
| B | 0x17f8 (6,136) | 0x1860 (6,240) | 604 | `c505a963a4651c95b9753de4` | `C=US, ST=California, O=SecTools, L=San Diego` |

`[F]` Block A's 3-certificate chain is the **Qualcomm production chain** (`CASS - SBL4` leaf, issued by `SRoT MBNv7 Image Signing Root CA 6 SubCA 1`, validity 2025-05-21 → 2027-05-21) — the same family of names already documented in `dsp-tz-map.md` §5 for enchilada's embedded chain. Block B's chain is the **Fairphone production chain**: its intermediate SHA-256 is `9538b9ce43da2bd5…` and its root `9dda957ad47e1ac4…`, byte-identical to the values measured for FP6 `modem`/`adsp` in `research/fleet/qualcomm-modem-mdt-hash-attestation.md` and published by `librephone` `docs/wpss.b12.md`. The leaf differs (`c505a963…` for TZ vs `b3d4a72a…` for modem): one OEM root, one OEM CA, a distinct leaf per image.

`[F]` After block B there is a final 3,360-B `0xff`-filled region. Total tiling: `0x200 + 2160 + (104 + 3360) × 2 + 3360 = 12,960` B — exact.

`[N]` **Signature verification failed for both blocks** against every plausible message I tried: header+table, table alone, `h[:0x120]+table`, multiple header prefixes (0x0 … 0x21c in 4-B steps) combined with the table, the whole blob prefix, `sha384(header+table)` fed as raw message, and SHA-1/SHA-256/SHA-384/SHA-512 variants. `openssl dgst -verify` returned `Verification failure` in every case. The signed message for `tz.img` is therefore **not** the same `header ++ table` range as on split `.mdt` images, or it includes additional fields whose geometry is not yet understood. This is the honest answer to the issue's "signature rules" item; the rule is *not* the one the modem work established. `[U]` The exact signed range remains open.

## 5. `seg[10]` entropy: answered

The issue asked what the `seg[10]` entropy 6.640 means. Measuring the same phdr index across three generations:

| device | `seg[10]` flags | `p_filesz` | nonzero B | Shannon entropy B/byte | interpretation |
|---|---:|---:|---:|---:|---|
| enchilada | `0x5` (RX) | 782,192 | 688,801 (88.1%) | **6.640** | dense AArch64 code |
| instantnoodle | `0x7` (RWX) | 915,988 | 812,790 (88.7%) | **6.612** | dense AArch64 code |
| FP6 | `0x6` (RW) | 643,072 | 89,907 (14.0%) | **1.266** | identity-string/config data block |

`[F]` Enchilada `seg[10]` begins with the AArch64 instructions `88 08 00 f0 f9 03 e5 f9 c0 03 5f d6` (`adrp`, `ldr`, `ret`); all 256 byte values occur, top byte 0x00 at 93,391 B (11.9%); only 231 ASCII runs ≥6 B and every one is binary noise. FP6 `seg[10]` starts with `QC_IMAGE_VERSION_STRING=TZ.XF.5.28.0-00021-LANAIAAAAANAZT-1` at offset 0, is 86.0% zero bytes, and has only 22 ASCII runs — the three identity strings plus noise.

`[F]` The committed enchilada doc's puzzle is therefore an **artifact of indexing**: `seg[10]` is not a universal "main RX segment" slot. Instantnoodle's main RX is `seg[17]` (entropy 7.133), enchilada's is `seg[10]` (6.640), FP6's largest RX is `seg[8]` (6.602). The high entropy reflects dense code, not encryption or compression: direct AArch64 instruction decoding at the segment start succeeds and no compression magic appears. `[I]` The earlier "compressed-vs-dense-code" open item is resolved in favour of **dense code**, with the caveat that only the first few instructions were decoded.

## 6. Corpus reach

Authority: `upstream-contribution/blob-database/coverage-matrix.csv`, measured 2026-11-29.

`[F]` `blob_family == tz`: 4,264 rows, 665,173,154 B, 87 devices, 1,826 md5, 171 filenames. `tz.img`: 63 rows / 63 devices / 58 md5, 20 distinct sizes from 2,007,040 B to 4,194,304 B.

`[N]` Of the three images measured here, only instantnoodle's md5 (`e94b9b1b3a67066902cc5c730d07e7bb`) appears in the CSV. Enchilada (`785583b9…`) and FP6 (`c8fabd7a…`) do not — the same absence already recorded for FP6 modem files in the modem spec. This is a database-slice limitation, not a claim about those devices.

## 7. Parser and tests

`implementations/tz-fleet/tz_probe.py` implements only the measured invariants: ELF64 header/phdr parse; `seg[0]` table-length identity; flag-mask discovery of the hash/metadata segment; FP6 hash-header word group and 0x200-based SHA-384 table with slot↔phdr map; DER signature/certificate segmentation; byte classification of the three signature/certificate blocks; and entropy/nonzero measurement for the `seg[10]` question. It does **not** claim to verify the two signatures — that is the `[N]` in §4 — and does not disassemble anything. Fixtures are synthetic; no image bytes are stored.

## 8. Honest negatives and unresolved

- `[N]` Both FP6 `seg[44]` signatures fail verification against every candidate message tested (§4). The modem rule does not transfer.
- `[N]` The enchilada/instantnoodle metadata segment at `seg[1]` has no recognised header magic; its field meanings remain `[U]` though the word values are recorded.
- `[N]` No signature block was found in enchilada/instantnoodle by the same DER-structure scan that found two in FP6 `seg[44]`; their signing material is not in a comparable blob in those dumps.
- `[U]` The full parse of the Qualcomm production chain's certificate fields in block A is not revisited here; name and validity are quoted from the DER subject/issuer strings and the committed enchilada map.
- `[U]` Whether block A and block B sign different ranges (e.g. block B signing block A's output) is not established by the failed-search evidence.
- `[N]` No proprietary payload, disassembly or decompression is included.

## 9. Cross-links

- `research/fleet/dsp-tz-map.md` — enchilada QSEE map; §5 cert strings and §6 open items are kept; this document resolves the entropy item.
- `research/qualcomm/docs/trustzone-census.md` — FP6 census.
- `research/fleet/qualcomm-modem-mdt-hash-attestation.md` — shared Fairphone production chain and the `.mdt` signed-range rule that does **not** transfer here.
- `implementations/tz-fleet/` — parser, synthetic fixture generator, tests.
