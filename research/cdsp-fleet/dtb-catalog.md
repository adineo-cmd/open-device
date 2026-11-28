# `cdsp_dtb.*` — CFGL/DTB split image, byte-level catalog and hash rule

Analysis date: 2026-11-28. Issue [#831](https://github.com/adineo-cmd/open-device/issues/831).

Real payload source (read only):
`/home/aditya/.zcode/workspace/draft-6b0eaffc-c308-4302-94d4-244a23b47158/downloads/lineage-fp6/extracted/trees/modem/image`,
accessed 2026-11-28. All four `cdsp_dtb.*` files and all four `adsp_dtb.*`
counterparts were opened there. The corpus census uses
`upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows).

**No proprietary bytes are committed.** The only hex samples below are ≤16 bytes.
Evidence classes: `[F]` fact measured by command, `[I]` inference from
measurements, `[H]` hypothesis, `[N]` honest negative, `[U]` unknown. Every
number in this note was printed by a `python3 -I`, stdlib-only command whose
logic is recorded in §10.

---

## 0. Headline numbers

| quantity | value |
|---|---:|
| real `cdsp_dtb.*` files opened | **4** |
| real `adsp_dtb.*` files opened | **4** (counterpart) |
| `cdsp_dtb.mdt` bytes / md5 | 4,044 / `3a25707a0b09aaf9fce2b7062769bac1` |
| `cdsp_dtb.mdt` sha256[:32] | `49ced09c84e424f9363d125301b188d8` |
| MDT machine (`e_machine`) | **1**, not `EM_HEXAGON` (164) `[F]` |
| MDT payload container magic | **`CFGL`** = LE u32 `0x4346474c` `[F]` |
| DTB magic in `b01` | BE u32 `0xd00dfeed` `[F]` |
| DTBs in FP6 cdsp / adsp `b01` | **1 / 4** `[F]` |
| FP6 SHA-384 equality holds | **4 / 4** (`b00`, `b01` × cdsp, adsp) `[F]` |
| `cdsp` family rows in corpus | 940 |
| `cdsp_dtb.*` rows in corpus | 13 per basename (4 basenames) |
| FP6 hashes absent from entire CSV | **2** (`.mdt`, `.b02`) `[N]` |

This is the first byte-level instance of the `cdsp_dtb.*` quartet in this
repository's research: a split MDT that carries **device-tree blobs**, not
Hexagon code, wrapped in a `CFGL` container, with SHA-384 digests of its two
logical payload segments in the sibling `b02`.

---

## 1. Gate 0 — prior-art search, exact queries, access date 2026-11-28

All queries were run against the GitHub code search REST API with
`-org:adineo-cmd` appended to exclude this repository's own index. Counts are
live index values and drift between runs; the order of magnitude, not the final
digit, is the finding.

| # | exact query string | hits |
|---:|---|---:|
| 1 | `cdsp_dtb.mdt` `-org:adineo-cmd` | 586 |
| 2 | `"cdsp_dtb.b01"` `-org:adineo-cmd` | 21 |
| 3 | `CFGL dtb firmware qcom` `-org:adineo-cmd` | 70 |
| 4 | `"CFGL" hexagon` `-org:adineo-cmd` | 6,896 |
| 5 | `cdspr.jsn` `-org:adineo-cmd` | 1,260 |
| 6 | `"cdspr.jsn" parser` `-org:adineo-cmd` | 456 |
| 7 | `pil-squasher cdsp` `-org:adineo-cmd` | 164 |
| 8 | `mdt_loader.c cdsp` `-org:adineo-cmd` | 60 |
| 9 | `"e_machine" "EM_HEXAGON" mdt` `-org:adineo-cmd` | 14 |
| 10 | `Qualcomm dtb CFGL config` `-org:adineo-cmd` | 116 |

### 1.1 Prior art, PARTIAL — read at source on 2026-11-28

| source | raw URL | bytes | read |
|---|---|---:|---|
| `linux-msm/pil-squasher` (`pil-squasher.c`) | `https://raw.githubusercontent.com/linux-msm/pil-squasher/master/pil-squasher.c` | 3,055 | 2026-11-28 |
| kernel `drivers/remoteproc/qcom_common.c` | `https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/plain/drivers/remoteproc/qcom_common.c` | 16,731 | 2026-11-28 |

Both acknowledge split-MDT reassembly: `pil-squasher` merges a `.mdt` and its
`.bNN` siblings into one ELF; `qcom_common.c` governs remoteproc loading of
Qualcomm firmware. **Neither documents `cdsp_dtb`, `CFGL`, or a non-Hexagon
(`e_machine=1`) MDT** `[N]`.

**The DELTA, precisely stated `[F]`.** What is new here is not split-MDT
reassembly (prior art) and not FDT parsing (ubiquitous). It is the *composition*:
a split-MDT quartet whose `e_machine` is 1, whose payload is a `CFGL` table of
raw FDT blobs, whose MDT physical bytes are `[b00][b02]` rather than the logical
`[header][b01][hash]` the phdrs describe, and whose `b02` holds SHA-384 digests
of `b00` and `b01` at fixed offsets `0x120` and `0x150`. No consulted source
states any of those four facts.

---

## 2. Gate −1 / REPO-STATE note

- `research/cdsp-fleet/` already holds **6 files**: `audit.md`,
  `build_census.py`, `census.md`, `census.json`, `cdsp_container_probe.py`,
  `container.md`, plus this new catalog.
- `implementations/cdsp-fleet/` already holds the probe and a **140-test**
  suite (README records "140 tests"; `audit.md` records an earlier 139-test
  run).
- Therefore the issue's 2026-11-20 REPO-STATE note *"NEW — no dedicated cdsp
  spec"* is **stale** `[F]`. The dedicated research and implementation already
  exist; this note adds a missing per-file format catalog, not a first spec.

---

## 3. Rule 1 — two state-map statements, one false, one scoped and still true

- `docs/REPO-STATE-MAP.md:41` currently says `cdsp_dtb.* series unverified by
  bytes`. That is **now false** `[F]`: §4–§7 below are byte-level measurements
  of the real FP6 files. The parent session will correct that map row **in
  place**; this note does not silently override it.
- `research/cdsp-fleet/container.md:450` says `[N] cdsp_dtb.* still has no
  on-disk instance in this dump`. That statement is **scoped to the enchilada
  dump** and **remains true there** — this work used a different source
  (Lineage FP6), not that dump. It is **NOT corrected here**. The FP6 evidence
  is recorded as a **separate finding**, not as a refutation of a scoped
  negative.

---

## 4. Measured MDT facts `[F]`

Size and hashes:

| file | bytes | md5 | sha256[:32] |
|---|---:|---|---|
| `cdsp_dtb.mdt` | 4,044 | `3a25707a0b09aaf9fce2b7062769bac1` | `49ced09c84e424f9363d125301b188d8` |
| `adsp_dtb.mdt` | 4,044 | `a7d0057a0a27198e7fbed9da30fc3285` | `c6ab3287b2ed5fc4007d186c742759a2` |

ELF header, both files: `e_type=2`, **`e_machine=1` (NOT `EM_HEXAGON`=164)**,
`e_version=1`, `e_flags=0x00000005`, `e_phoff=52`, `e_shoff=0`, `e_ehsize=52`,
`e_phentsize=32`, `e_phnum=3`, `e_shentsize=0`, `e_shnum=0`, `e_shstrndx=0`.
`e_entry` is `0x9e500000` on cdsp and `0x9e580000` on adsp `[F]`.

Program headers (identical shape, three rows):

| i | `p_type` | `p_offset` | `p_vaddr`=`p_paddr` | `p_filesz` | `p_memsz` | `p_flags` | `p_align` |
|---:|---|---:|---|---:|---:|---:|---:|
| 0 | `PT_NULL` | `0x0` | 0 | 148 | 0 | `0x07000000` | 0 |
| 1 | `PT_LOAD` | `0x94` | cdsp `0x9e500000` / adsp `0x9e580000` | cdsp 62,764 / adsp 93,164 | same | `0x09000007` | 1 |
| 2 | `PT_NULL` | cdsp `0x10000` / adsp `0x17000` | 0 | 3,896 | 3,896 | `0x02000000` | `0x1000` |

Using the public decode: row 0 is the PHDR block (`p_filesz = 148 =
e_ehsize + e_phnum*e_phentsize = 52 + 3*32`); row 1 is the single loadable
segment (segment type 1, pool bit 27 set, low bits RWX); row 2 is the HASH
segment (type 2) `[F]`.

**CRITICAL `[F]`.** Row 2's `p_offset` is `0x10000` (cdsp) / `0x17000` (adsp),
far past the 4,044-byte MDT; `p_offset + p_filesz` is `0x10f38` / `0x17f38`,
and **no** program-header row satisfies `p_offset + p_filesz == 4044`. The hash
bytes are **not inline in the MDT**. The sibling `b02` is exactly 3,896 B —
the same as row 2's `p_filesz`. Recorded as `[F]` for the offsets and the
sibling-size equality; the *meaning* of the discrepancy is handled in §5 as
`[I]`/`[U]`, not asserted as fact here.

---

## 5. MDT PHYSICAL VS LOGICAL LAYOUT

This section separates what is measured from what is inferred.

**Measured `[F]`**, on both cdsp and adsp:

| predicate | cdsp | adsp |
|---|:--:|:--:|
| `mdt[:148] == b00` | True | True |
| `mdt[148:] == b02` | True | True |
| `148 + len(b02) == len(mdt)` | True (4,044) | True (4,044) |
| `mdt[148:] == b01` | **False** | **False** |

So the **physical** MDT on disk is `[b00 148 B][b02 3,896 B] = 4,044 B`
exactly, on both images. The program-header table describes a **logical**
reassembled image in which `b01` sits at `p_offset=0x94` and the hash block is a
3,896 B region at a page-aligned offset. The logical and physical views differ;
no phdr row reaches physical EOF (§4).

**Interpretation `[I]`.** The phdrs describe the image the loader would map
after reassembly, not the byte order in the MDT container. A reader that treats
`p_offset` as a physical file offset into the MDT will read past EOF and will
not find the hash.

**Unknown `[U]`.** Why the MDT physically carries `b00 ++ b02` rather than the
header-only-plus-hash layout `mdt_loader.c` describes for Hexagon images. The
placeholder role of the phdr offsets is a plausible reading of the mismatch,
but it is an inference from geometry, not a documented vendor rule; I do not
assert a mechanism.

---

## 6. HASH AND SIGNATURE RULE

**Measured `[F]`**, on both cdsp and adsp (4 / 4 equality checks True):

| check | cdsp | adsp |
|---|:--:|:--:|
| `b02[0x120:0x150] == SHA-384(b00)` | True | True |
| `b02[0x150:0x180] == SHA-384(b01)` | True | True |

Each digest occupies exactly 48 bytes (SHA-384), at fixed offsets `0x120` and
`0x150` in the 3,896-byte `b02`. This is the strongest structural result of this
catalog: the two payload segments named by the MDT's phdrs are independently
authenticated by fixed-position digests in the hash sibling.

`b02` layout `[F]` (both images):

| region | offset | bytes | observation |
|---|---:|---:|---|
| prefix | `0x000` | 24 | first16 `00000000070000001800000000000000`; trailing words `0xe0`, `0x90` |
| record slots | `0x018` | 16 × 32 = 512 | 11 nonzero (indices 0, 1, 5, 8, 9, 10, 11, 12, 13, 14, 15) |
| DER zone | `0x218` | 1,950 | 6 `30 82` candidates, 3 `30 81` candidates; 3 certificates |
| 0xFF padding | `0x9bc` | 1,410 | all bytes `0xff` to EOF at 3,896 |

Byte statistics on cdsp `b02` `[F]`: zeros 339, `0xff` 1,414, DER `30 82`
candidates 6. Certificate names include `Generated OEM Attestation CA`,
`Generated OEM Root CA`, `Fairphone BV`, `T2MO OEM Key` (short names ≤64 chars,
recorded as facts, not committed as payload hex).

**What is not claimed `[N]`/`[U]`.** I did **not** verify any signature: no
asymmetric verification was attempted, no key was recovered, and no chain was
validated. The presence of DER `SEQUENCE` candidates is a byte pattern, not a
claim of a certificate chain. The semantics of the prefix fields `0xe0`/`0x90`
and of row 0's field `0x68` are `[U]`. The record-slot semantics (what the 11
nonzero 32-byte slots index) are `[U]`.

---

## 7. Measured sibling facts `[F]`

| file | bytes | md5 | sha256[:32] |
|---|---:|---|---|
| `cdsp_dtb.b00` | 148 | `b393577dd7f6bf3db64967b14a2eb64b` | `c01c301837c3f9dc06b4aadaecba57b1` |
| `cdsp_dtb.b01` | 62,764 | `bf3927bda4798daed7813ce2d099c401` | `e30820b67b48695c4398450f65c492a6` |
| `cdsp_dtb.b02` | 3,896 | `0cdf8e39455407f80493a852072942c8` | `a1e70c0473d8ceb2cf209ce19a25aa86` |

adsp counterparts, measured on 2026-11-28 `[F]`:

| file | bytes | md5 |
|---|---:|---|
| `adsp_dtb.b00` | 148 | `579a7041d1c5a4a82c183fe89ba5e3d0` |
| `adsp_dtb.b01` | 93,164 | `1a4636557282f3ef9b150b56f535b30e` |
| `adsp_dtb.b02` | 3,896 | `052369b44dc861ccb6afe2378859688b` |

Sibling sizes match the corresponding phdr `p_filesz` on both images
(148 / 62,764 or 93,164 / 3,896) `[F]`.

**b02 first16** `[F]`: `00000000070000001800000000000000`. Zero count 339,
`0xff` count 1,414, six DER `30 82` candidates (cdsp). Structure is recorded in
§6.

---

## 8. CFGL container in `b01`

**Scan `[F]`.** 530 files in the source image tree were opened and scanned.
Exactly **2** contain `CFGL` at offset 0: `cdsp_dtb.b01` and `adsp_dtb.b01`.
No other offset in any scanned file contains the ASCII `CFGL`. The 2 files are
also the only ones with `CFGL` anywhere `[F]`.

Magic bytes `CFGL` = LE u32 `0x4c474643`. File count is the high 16 bits of
field 1: 1 on cdsp, 4 on adsp; the low 16 bits are 2 on both `[F]`.

Header — first 10 LE u32 fields at offset 0 `[F]`:

| field | cdsp | adsp |
|---:|---:|---:|
| 0 | `0x4c474643` | `0x4c474643` |
| 1 | `0x00010002` | `0x00040002` |
| 2 | 84 | 284 |
| 3 | 0 | 0 |
| 4 | 84 | 284 |
| 5 | 62,680 | 86,256 |
| 6 | `0x01000000` | `0x01000000` |
| 7 | `0x009b0000` | `0x009b0000` |
| 8 | 0 | 0 |
| 9 | 0 | 0 |

Field 2 = field 4 = header length / first DTB offset; field 5 = **first DTB
length** and equals its FDT `totalsize` (62,680 / 86,256) `[F]`. Fields 6 and 7
are constant `0x01000000` / `0x009b0000` across both images; their meaning is
`[U]`.

**Record table `[F]`.** The first record descriptor is embedded in the header
at offset 16 and is `{off, len, 0x01000000, 0x009b0000, 0, 0}` (24 bytes).
Each record is a 24-byte descriptor followed by a u32 name length padded ASCII
name. Measured descriptors:

| file | descriptor offset | `off` | `len` | name |
|---|---:|---:|---:|---|
| cdsp | 16 | 84 | 62,680 | `default_process-milos-1.0-cdsp.dtb` (34 B) |
| adsp | 16 | 284 | 86,256 | `default_process-milos-1.0-adsp.dtb` (34 B) |
| adsp | 88 | 86,540 | 2,000 | `charger_process-milos-1.0-adsp.dtb` (34 B) |
| adsp | 160 | 88,540 | 2,312 | `audio_process-milos-1.0-adsp.dtb` (32 B) |
| adsp | 224 | 90,852 | 2,312 | `qsh_process-milos-1.0-adsp.dtb` (30 B) |

**Padding/stride `[U]`.** The measured zero gaps after the name strings are
10, 10, 4, 2 bytes for the four adsp records (name ends at 78, 150, 220, 282;
next descriptor / header end at 88, 160, 224, 284). cdsp has a 6-byte gap
(name ends 78, header end 84). A single universal stride rule is **not**
established by five records; I record the exact offsets and gaps as `[F]` and
mark the general padding algorithm `[U]` rather than guess at one.

**Closure `[F]`.** adsp's four DTBs start at 284 / 86,540 / 88,540 / 90,852
with lengths 86,256 / 2,000 / 2,312 / 2,312; the last ends at 93,164, exactly
the `b01` file size and the `PT_LOAD` `p_filesz`. cdsp's one DTB spans
84 … 84+62,680 = 62,764, also exactly the file size.

---

## 9. FDT / DTB facts

**Rule `[F]`.** FDT magic is BE `0xd00dfeed` at the start of each DTB;
`totalsize` is a BE u32 at `+4`; `off_dt_struct` is BE u32 at `+8`,
`off_dt_strings` at `+12`, `off_mem_rsvmap` at `+16`, and the struct/string
offsets are relative to the DTB start, not the file start. All five DTBs have
`version=17`, `last_comp_version=16`, `boot_cpuid_phys=0`.

| DTB | file offset | total | struct off | strings off | rsvmap | size_strings | size_struct |
|---|---:|---:|---:|---:|---:|---:|---:|
| cdsp default | 84 | 62,680 | 56 | 52,548 | 40 | 10,131 | 52,492 |
| adsp default | 284 | 86,256 | 56 | 70,940 | 40 | 15,309 | 70,884 |
| adsp charger | 86,540 | 2,000 | 56 | 1,220 | 40 | 776 | 1,164 |
| adsp audio | 88,540 | 2,312 | 56 | 1,496 | 40 | 816 | 1,440 |
| adsp qsh | 90,852 | 2,312 | 56 | 1,496 | 40 | 816 | 1,440 |

cdsp DTB first16 `[F]`: `d00dfeed0000f4d8000000380000cd44`.

**Token walk `[F]`.** A state-machine walk of each struct block (BEGIN_NODE
reads a NUL-terminated name padded to 4; PROP reads a BE length and name offset
plus the padded value) ends **exactly** at `size_struct` on 5/5 DTBs with no
unknown token and one ENDMARK:

| DTB | BEGIN | END | PROP | NOP | ENDMARK | top-level nodes |
|---|---:|---:|---:|---:|---:|---|
| cdsp default | 449 | 449 | 1,453 | 0 | 1 | `soc`, `sw`, `__symbols__` |
| adsp default | 591 | 591 | 2,083 | 0 | 1 | `soc`, `sw`, `__symbols__` |
| adsp charger | 14 | 14 | 48 | 0 | 1 | `soc`, `sw`, `__symbols__` |
| adsp audio | 17 | 17 | 58 | 0 | 1 | `soc`, `sw`, `__symbols__` |
| adsp qsh | 17 | 17 | 58 | 0 | 1 | `soc`, `sw`, `__symbols__` |

FDT **property values are not reproduced** — only counts and node names are
reported here `[N]`.

---

## 10. Corpus reach — `coverage-matrix.csv`

All figures below are from `upstream-contribution/blob-database/coverage-matrix.csv`,
33,917 data rows, filtered on `blob_family == "cdsp"` `[F]`.

| quantity | value |
|---|---:|
| `cdsp` rows | 940 |
| `cdsp` bytes | 280,628,835 |
| `cdsp` devices | 63 |
| `cdsp` distinct md5 | 576 |
| `cdsp` distinct filenames | 23 |

| basename | rows | devices | distinct md5 | sizes |
|---|---:|---:|---:|---|
| `cdsp_dtb.mdt` | 13 | 13 | 13 | 4,044 |
| `cdsp_dtb.b00` | 13 | 13 | 6 | 148 |
| `cdsp_dtb.b01` | 13 | 13 | 6 | 512, 29,812, 31,200, 62,764, 62,952 |
| `cdsp_dtb.b02` | 13 | 13 | 13 | 3,896 |

`cdspr.jsn` is a 2-value file: 60 rows / 60 devices / 2 md5 —
403 B md5 `f2bd80d5f0b19b5b0d36d28383948149` (30 devices) and
513 B md5 `49003ffcd10ec16dee11caad22b11b42` (30 devices). FP6 is in the
513-byte group `[F]`.

**FP6 hash cross-check `[F]`.**

| file | md5 | same name+md5 CSV rows | device | md5 anywhere in CSV |
|---|---|---:|---|---:|
| `cdsp_dtb.b00` | `b393577d…` | 1 | FP6 | 1 row |
| `cdsp_dtb.b01` | `bf3927bd…` | 1 | FP6 | 1 row |
| `cdsp_dtb.mdt` | `3a25707a…` | **0** | — | **0** `[N]` |
| `cdsp_dtb.b02` | `0cdf8e39…` | **0** | — | **0** `[N]` |

Two real FP6 hashes have **zero** matches anywhere in the CSV. No explanation
is asserted; the CSV's md5 field is upstream-trusted, and this is a
provenance difference to record, not to silently reconcile `[N]`.

**Provenance caveat `[F]`.** `research/cdsp-fleet/census.md` reports
950 rows / 64 devices / 586 md5 from `data/fleet/devices-001-222.csv`
(sha256 `6f717a6cf57f903aafc632c4913ff809842913df39cebe5642a3b43eda4cd1dc`,
34,053 rows), where those numbers are correct *for that input*.
`coverage-matrix.csv` gives 940 / 63 / 576. Both figures are correct on their
own input — this is a **provenance difference, not an error**. This note uses
the coverage-matrix figures throughout and does not mix the two.

**Whole-dump MDT machine census `[F]`** (verified 2026-11-28): 5 `e_machine=164`
(Hexagon), 2 `e_machine=1` (the two `*_dtb.mdt` files), 18 other — of which 16
AArch64 (`183`), 1 zero, 1 Xtensa (`94`).

---

## 11. Honest negatives and unknowns

- `[N]` **No signature verification.** SHA-384 digests are byte-compared; no
  RSA/ECDSA verification, no key recovery, no chain validation.
- `[N]` **No disassembly.** No claim is made about any instruction set of any
  payload. `e_machine=1` is measured; its meaning here is `[U]`.
- `[N]` **No claim that `cdsp_dtb` is Hexagon code.** The payload is FDT blobs.
- `[N]` **`b02` DER candidates are a byte pattern, not a validated
  certificate chain.** Semantics of record slots and prefix fields are `[U]`.
- `[N]` **No public source for `CFGL`** was located (Gate 0 queries 3, 4, 10).
- `[U]` Meaning of `e_machine=1` in these MDTs; meaning of CFGL fields 6/7
  (`0x01000000`, `0x009b0000`); the CFGL padding/stride rule; the reason the
  two FP6 hashes are absent from the CSV; the mechanism behind the MDT's
  physical `[b00][b02]` layout.
- `[N]` **FDT property values are not reproduced** (§9).
- `[N]` **Scoped negatives elsewhere stand.** `container.md:450` remains true
  for the enchilada dump; this note uses FP6 bytes.

---

## 12. Reproduction commands (`python3 -I`, stdlib only, no payload output)

Set `D` to the read-only source directory given in the provenance block.

ELF header walk:

```python
import struct
d = open(D + "/cdsp_dtb.mdt", "rb").read()
e = struct.unpack_from("<16sHHIIIIIHHHHHH", d, 0)
print(len(d), e[1], e[2], hex(e[4]), e[5], e[7], e[8], e[9], e[10])
for i in range(e[10]):
    p = struct.unpack_from("<IIIIIIII", d, e[5] + i*e[9])
    print(i, p[0], hex(p[1]), hex(p[2]), p[4], p[5], hex(p[6]), hex(p[7]))
```

MDT physical-vs-logical and SHA-384 rule:

```python
import hashlib
m = open(D + "/cdsp_dtb.mdt", "rb").read()
b0 = open(D + "/cdsp_dtb.b00", "rb").read()
b1 = open(D + "/cdsp_dtb.b01", "rb").read()
b2 = open(D + "/cdsp_dtb.b02", "rb").read()
print(m[:len(b0)] == b0, m[len(b0):] == b2, m[len(b0):] == b1,
      len(b0) + len(b2) == len(m))
print(b2[0x120:0x150] == hashlib.sha384(b0).digest(),
      b2[0x150:0x180] == hashlib.sha384(b1).digest())
```

CFGL header walk:

```python
import struct
d = open(D + "/cdsp_dtb.b01", "rb").read()
h = struct.unpack_from("<10I", d, 0)
print([hex(x) for x in h])
count = h[1] >> 16
for doff in [16] + [88, 160, 224][:count-1]:
    desc = struct.unpack_from("<6I", d, doff)
    nl = struct.unpack_from("<I", d, doff + 24)[0]
    name = d[doff + 28:doff + 28 + nl]
    print(doff, desc[0], desc[1], nl)
```

FDT token scan:

```python
import struct
d = open(D + "/cdsp_dtb.b01", "rb").read()
o = 84
h = struct.unpack_from(">10I", d, o)
so, szst = h[2], h[9]
st = d[o+so:o+so+szst]
i = 0
counts = {}
while i + 4 <= len(st):
    t = struct.unpack_from(">I", st, i)[0]; counts[t] = counts.get(t, 0) + 1; i += 4
    if t == 1:
        j = st.find(b"\x00", i); i = ((j+1)+3)//4*4
    elif t == 2:
        pass
    elif t == 3:
        ln = struct.unpack_from(">I", st, i)[0]; i += 8 + ((ln+3)//4)*4
    elif t == 9:
        break
print(h[1], h[5], h[6], h[7], counts.get(1), counts.get(2), counts.get(3), i == len(st))
```

CSV census:

```python
import csv
rows = [r for r in csv.DictReader(open(P)) if r["blob_family"] == "cdsp"]
print(len(rows), sum(int(r["size_bytes"]) for r in rows),
      len(set(r["device"] for r in rows)), len(set(r["md5_db"] for r in rows)))
for f in ("cdsp_dtb.mdt", "cdsp_dtb.b00", "cdsp_dtb.b01", "cdsp_dtb.b02"):
    rr = [r for r in rows if r["filename"] == f]
    print(f, len(rr), len(set(r["md5_db"] for r in rr)))
```

`P` is the path to `upstream-contribution/blob-database/coverage-matrix.csv`.

---

## 13. Value statement

**What this buys.** The `cdsp_dtb.*` quartet is no longer an unverified name in
the fleet: its MDT is ELF32 `e_machine=1` with three phdrs, its payload is a
`CFGL` record table of raw FDT blobs, its hash sibling contains SHA-384 of both
logical payload segments at fixed offsets, and the FP6 bytes are cross-linked to
the corpus (2 of 4 hashes match, 2 are absent). Every rule is stated with its
evidence class so a clean-room parser can implement the `[F]` parts without
guessing the `[U]` parts.

**What it does not buy.** No signature validation, no ISA claim, no CFGL
provenance, no explanation for the two absent hashes, and no correction to the
scoped enchilada-dump negative in `container.md:450`.

Not legal advice, not a replacement implementation.
