# Qualcomm ADSP MDT hash segment — SHA-384 slot layout, physical/logical image split, and fleet reach

Evidence classes: `[F]` fact measured from bytes; `[I]` inference from measured facts; `[N]` honest negative; `[U]` unresolved meaning. Analysis date 2026-11-28. Access date for all public sources 2026-11-28.

CLEAN-ROOM STATEMENT: this document is written from format observations on real bytes read in place and from public GPL/BSD sources cited below. No proprietary payload, disassembly, or decrypted content is reproduced. Hash values are recorded only as digest comparisons; no raw segment bytes appear here.

## 0. Relation to committed work (Gate -1)

This document **extends**, and does not replace, the committed ADSP work:

- `research/laptop/qualcomm-adsp-bm2n-container-header.md` (48/48 `bm2nNN.bin` container header, five invariants, segment table)
- `research/laptop/qualcomm-adsp-bm2n-fleet-content.md`
- `research/laptop/qualcomm-adsp-bm2n-variant-matrix.md`
- parser `implementations/adsp-fleet/bm2n_probe.py` with 86 tests in `test_bm2n_probe.py`

Those cover the `bm2nNN.bin` QNN/HTP container family only. The measured delta here is the **PIL MDT hash/attestation segment** for the `adsp` and `adsp_dtb` firmware quartets, which none of those documents covers.

## 1. Gate 0 — prior art

Exact GitHub code-search query strings and hit counts recorded 2026-11-28:

| query | hits |
|---|---:|
| `"adsp" "bm2n" "hash"` | 3504 |
| `"milos" "adsp" "dtb"` | 2864 |
| `"adsp_dtb" "CFGL"` | 13 |
| `"qcom" "adsp" "mbn" "hash" "sha256"` | 4096 |
| `"qcom_common" "adsp" "hash"` | 6536 |
| `"pil-squasher" "adsp"` | 216 |
| `"adsp" "qdsp6" "signature" "hash"` | 11104 |
| `"audisp" "adsp" "dtb"` | 73 |
| `"adsp" "milos" "CFGL"` | 61 |
| `"qcom" "adsp" "segment" "hash"` | 7024 |

Sources read at source on 2026-11-28:

- `https://raw.githubusercontent.com/linux-msm/pil-squasher/master/pil-squasher.c` — 3,055 B, BSD-3-Clause. Reads the hash chunk directly after the ELF header for type-2 flags; otherwise opens `.bNN` siblings.
- `https://raw.githubusercontent.com/torvalds/linux/master/drivers/soc/qcom/mdt_loader.c` — GPL-2.0-only. `qcom_mdt_read_metadata()` assembles ELF header + hash segment for PAS; `QCOM_MDT_TYPE_HASH` is excluded from loadable segments.
- `https://raw.githubusercontent.com/torvalds/linux/master/include/linux/soc/qcom/mdt_loader.h` — defines `QCOM_MDT_TYPE_MASK (7<<24)`, `QCOM_MDT_TYPE_HASH (2<<24)`, `QCOM_MDT_RELOCATABLE BIT(27)`.
- `https://raw.githubusercontent.com/torvalds/linux/master/drivers/remoteproc/qcom_common.c` — GPL-2.0-only. `qcom_register_dump_segments()` skips hash segments.
- Vendor-independent ADSP hash-record layout, SHA-384 slot offsets, and the physical/logical MDT split were **not** found in public sources: prior art PARTIAL. The issue-828 Gate 0 DELTA comment records the precise delta.

## 2. Input and headline invariants

Primary evidence: read-only Lineage FP6 modem dump at `adsp.*`, `adsp_dtb.*`, and (as a cross-check) `cdsp_dtb.*`. Only measured values, hashes, sizes, offsets, counts and short hex samples are recorded.

| family | `.mdt` size | md5 | ELF class/machine | `e_entry` | phnum | hash sibling | hash sibling size |
|---|---:|---|---|---:|---:|---|---:|
| `adsp` | 7,644 B | `0471cbb10fb16fb869d7cd793f64d470` | ELF32 LE / 164 (Hexagon) | `0x9e600000` | 48 | `adsp.b47` | 6,056 B |
| `adsp_dtb` | 4,044 B | `a7d0057a0a27198e7fbed9da30fc3285` | ELF32 LE / 1 | `0x9e580000` | 3 | `adsp_dtb.b02` | 3,896 B |

`[F]` `adsp.mdt == adsp.b00 (1,588 B) ++ adsp.b47 (6,056 B)` — exact byte equality, `1588+6056 == 7644`.
`[F]` `adsp_dtb.mdt == adsp_dtb.b00 (148 B) ++ adsp_dtb.b02 (3,896 B)` — exact byte equality, `148+3896 == 4044`.
`[F]` `cdsp_dtb.mdt == cdsp_dtb.b00 (148 B) ++ cdsp_dtb.b02 (3,896 B)` — cross-family check.

`[I]` The PIL MDT is a **physical container**: header and hash segment are contiguous at the front; the program headers describe a **logical** reassembled image whose load segments live in `.bNN` siblings. This is why most `p_offset` values exceed the `.mdt` file size. This matches `pil-squasher.c`'s type-2 special case and `qcom_mdt_bins_are_split()` in the kernel.

`[F]` The hash-bearing phdr is the last one: `adsp` ph47 and `adsp_dtb` ph2 have `p_flags` with `(flags >> 24) & 7 == 2` (values `0x02000000`); `p_filesz` equals the hash sibling size (6,056 / 3,896).

## 3. Hash segment header and SHA-384 slot table

All offsets in this section are relative to the start of the hash sibling (`adsp.b47` / `adsp_dtb.b02` / `cdsp_dtb.b02`), which is also `.mdt + ph0.p_filesz`.

`[F]` First 32 bytes, measured: `adsp.b47` = `00000000070000001800000000000000e0000000000900000000000000000000`; `adsp_dtb.b02` = `00000000070000001800000000000000e0000000900000000000000000000000`; `cdsp_dtb.b02` = `00000000070000001800000000000000e0000000900000000000000000000000`. The first 12 bytes are identical in all three; `0x14` differs (0x900 vs 0x90) because the digest-table length differs. In decimal fields:

| offset | width | field | adsp | adsp_dtb | evidence |
|---|---:|---|---:|---:|---|
| `0x00` | u32 | unknown, constant 0 | 0 | 0 | `[F]`, both files |
| `0x04` | u32 | count/version word | 7 | 7 | `[F]`; meaning `[U]` |
| `0x08` | u32 | header size | 24 | 24 | `[F]` |
| `0x0c` | u32 | reserved | 0 | 0 | `[F]` |
| `0x10` | u32 | unknown | 224 (`0xe0`) | 224 | `[F]`; **not** the table offset, `[U]` |
| `0x14` | u32 | digest-table byte length | 2304 (`0x900`) | 144 (`0x90`) | `[F]` |
| `0x18` | u32 | reserved | 0 | 0 | `[F]` |

`[F]` The digest table begins at a **fixed** `0x120` in all three families, not at the value of the `0x10` field (224 = `0xe0`). Slot count = `u32[0x14] / 48` = 48 (`adsp`), 3 (`adsp_dtb`), 3 (`cdsp_dtb`). The `0x10` field's meaning is `[U]`; it is recorded because it is constant across families, not because it is understood.

`[F]` **Slot-to-phdr 1:1 rule (the strongest structural result).** The digest table has exactly `e_phnum` slots, and slot `i` corresponds to program header `i`, not to segment-file numbering. Slot `i` is all-zero exactly when phdr `i` has `p_filesz == 0` **or** phdr `i` is the hash segment itself; otherwise slot `i` equals `SHA-384` of the segment file `b<i>`. Verified `[F]` on all three families:

| family | phnum | zero-slot indexes observed | phdr `p_filesz==0` | hash phdr | rule holds |
|---|---:|---|---|---|---|
| `adsp` | 48 | 24, 46, 47 | 24, 46 | 47 | yes |
| `adsp_dtb` | 3 | 2 | none | 2 | yes |
| `cdsp_dtb` | 3 | 2 | none | 2 | yes |

`[I]` This explains why `adsp.b24` and `adsp.b46` are absent from the dump: their program headers have `p_filesz == 0` (BSS-only segments: `p_memsz` 6,250,496 and 2,060,288 respectively), so there is nothing to hash and nothing to ship. The last slot being zero is the hash segment's own slot — the digest table does not hash itself.

`[F]` SHA-384 equality results (all command-verified, full 48-byte digests):

| family | slot 0 (`+0x120`) | slot 1 (`+0x150`) | remaining |
|---|---|---|---|
| `adsp` | `SHA-384(adsp.b00)` | `SHA-384(adsp.b01)` | slots 2..45 hash `adsp.b02`..`adsp.b45`; slots 24, 46, 47 are all-zero `[N]` |
| `adsp_dtb` | `SHA-384(adsp_dtb.b00)` | `SHA-384(adsp_dtb.b01)` | slot 2 is zero `[N]` |
| `cdsp_dtb` | `SHA-384(cdsp_dtb.b00)` | `SHA-384(cdsp_dtb.b01)` | slot 2 is zero `[N]` |

`[F]` `adsp`: 45 of 48 slots match an on-disk `adsp.bNN` segment; exactly 3 slots are all-zero. `[F]` Both dtb families: 2 of 3 slots match, 1 zero slot.

`[F]` **CORRECTION (2026-11-28, issue #833).** An earlier revision of this section claimed `[N]` that "the hash segment contains no RSA/ECDSA signature over the digest table that could be located by digest matching". That was wrong, and it is corrected here rather than left standing. The signature is present and it verifies:

- `u32[0x20] == 104` is the DER signature length and `u32[0x24] == 3360` is the cert-region length.
- At `0x120 + u32[0x14]` sits a DER `SEQUENCE { INTEGER, INTEGER }` (104 B padded), i.e. **ECDSA P-384**.
- `openssl dgst -sha384 -verify <leaf-pubkey> -signature <sig> <header(0x120) ++ digest-table>` returns **`Verified OK`** for `adsp`, `adsp_dtb`, `cdsp_dtb` and `modem`. It fails against the table alone and against the header alone.

So the signed message is `header ++ digest table`, the algorithm is ECDSA P-384 over SHA-384, and the 3-cert chain in the 3,360-byte region validates to a Fairphone production root. The tail layout `288-byte header + 48·phnum table + 104-byte signature + 3,360-byte certs` is exactly `3,752 + 48·phnum` bytes, which reproduces `6,056` and `3,896` exactly. Full treatment in `research/fleet/qualcomm-modem-mdt-hash-attestation.md`.

`[F]` Header words beyond the digest-table length are structurally identical across the three families at these offsets: `+0x30` varies (`0x00000004` adsp, `0x00000053` adsp_dtb — `[U]`), `+0x38 == 3`, `+0x40 == 3`, `+0x48 == 1`, `+0x50 == 0x0000a018`, `+0xc8 == 0x00000289`, `+0xcc == 1`, `+0x11c == 0x00155a56`. Meaning `[U]`.

## 4. Fleet reach (`coverage-matrix.csv`)

Authority: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 rows total; measured 2026-11-28).

`[F]` `blob_family == adsp`: 3,281 rows, 3,978,415,757 bytes, 73 devices, 1,889 distinct md5.
`[F]` `adsp.mdt`: 59 rows, 59 devices, 55 md5, sizes `{5,104, 5,404, 5,884, 7,564, 7,644}`.
`[F]` `adsp.b47`: 11 rows, 11 devices, 8 md5, sizes `{4,972, 5,600, 6,056, 31,184, 237,256}`.
`[F]` `adsp_dtb.*`: 48 rows (12 each for `.mdt`, `.b00`, `.b01`, `.b02`) over 12 devices; `.mdt` 12 md5 all 4,044 B; `.b02` 12 md5 all 3,896 B; `.b00` 6 md5 all 148 B; `.b01` 6 md5 with sizes `{512, 8,376, 56,884, 93,132, 157,388}`.

`[N]` None of the four FP6 hashes (`adsp.mdt` `0471cbb1…`, `adsp.b47` `86927411…`, `adsp_dtb.mdt` `a7d0057a…`, `adsp_dtb.b02` `052369b4…`) matches any row of `coverage-matrix.csv`. They are real bytes from the FP6 dump but not represented in that database slice.

## 5. What the parser does and does not do

`implementations/adsp-fleet/mdt_hash_probe.py` implements the measured structural rules only: ELF32 header/phdr parse, physical MDT = b00 ++ hash-sibling check, hash header fields, SHA-384 slot extraction, and verification of each slot against supplied segment bytes. It reports hash-bearing phdrs using the public `QCOM_MDT_TYPE_HASH` mask. It does **not** claim to verify signatures, decode header words with `[U]` meaning, or infer key material.

## 6. Honest negatives and unresolved fields

- `[N]` No public spec for the ADSP hash-record header was found; only the generic MDT loader contract and pil-squasher's type-2 heuristic.
- `[N]` `e_machine == 1` on `adsp_dtb`/`cdsp_dtb` is not Hexagon; meaning `[U]`. `adsp` has `e_machine == 164` (Hexagon) as expected.
- `[U]` `u32[0x04] == 7`, `u32[0x30]` variation, and the `0xc8/0xcc/0x11c` constants are recorded, not explained.
- `[N]` Zero digest slots exist (`adsp` 3, dtb 1 each); no "all segments hashed" claim is made.
- `[N]` No disassembly, decompression, signature verification, or proprietary payload is included.
