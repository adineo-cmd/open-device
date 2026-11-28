# `storsec.img` — 28-row ELF32 TA with a 3-certificate header chain

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#834](https://github.com/adineo-cmd/open-device/issues/834).

Gate −1: extends the committed `other` map; `research/fleet/other-misc.md`,
`research/fleet/other-fingerprint.md`, and the 13 DONE subfamily notes remain
in place and are not rebuilt. Gate 0: comment 7244593115, decision **PARTIAL**
— the Samsung S24 Ultra `storsec.ta` AArch64 command handler is published prior
art in `HexHive/taemu` (`qsee/tas/storsec.json`, `qsee/harness/storsec/harness.py`)
and is credited, not re-derived. The 32-bit ELF32 container documented here is
not the S24 AArch64 TA. Rule 1 corrections: comments 7244660251, 7244755007 and 7244770233
replace my wrong initial segment-label claims (see §2).

Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` for the
census; the two local `storsec.img` bodies:

| label | path | size | md5 |
|---|---|---:|---|
| enchilada | `data-fetch/enchilada/storsec.img` | 24,576 | `e1f9511f27c597729e8ddba452fea355` |
| instantnoodle | `data-fetch/second-device/instantnoodle/storsec.img` | 24,576 | `8595b2e7d40b9f4ebde995b243c86223` |

No payload is committed. No payload bytes are reproduced beyond ≤16-byte
samples. Stdlib Python 3 only, run `python3 -I`: `struct` for ELF, `hashlib`
for digests, `csv`/`collections` for the census, `math` for entropy. The ELF
header/phdr facts were cross-checked with `readelf -lW`.

Evidence classes: `[F]` fact (command-verified), `[I]` inference, `[N]`
negative (tested, not found), `[U]` unknown.

## 1. Corpus `[F]`

`storsec.img` occupies 28 rows in `blob_family == other`: 28 devices, 25
distinct md5, four distinct sizes. All 28 sizes are 4,096-byte aligned:

| size | rows |
|---:|---:|
| 20,480 | 1 |
| 24,576 | 6 |
| 126,976 | 10 |
| 131,072 | 11 |

`131,072 = 126,976 + 4,096` and `24,576 = 20,480 + 4,096`: the size classes
are 4 KiB page extents, not unique payload lengths `[I]`. Of the two real
bodies, only instantnoodle's md5 appears in the database; enchilada's does not
(database-slice limitation, not absence of the format). The wider `other`
bucket is 14,987 rows / 14,152,121,440 B / 2,787 filenames / 120 devices /
5,702 md5; the other 13 subfamily notes plus `other-misc.md` account for the
format-bearing part; the residual remains `[U]`.

## 2. ELF32 geometry `[F]`

Both bodies are ELF32 LSB `ET_DYN` (e_type 3), `e_machine = 40` (`EM_ARM`),
`e_version = 1`, `e_entry = 0`, `e_flags = 0x05000000`, `e_ehsize = 52`,
`e_phoff = 52`, `e_phentsize = 32`, `e_phnum = 8`, `e_shoff = 0`,
`e_shnum = 0`. Program headers, verified byte-for-byte against `readelf -lW`:

| phdr | type | offset | VA | filesz | flags |
|---:|---|---:|---:|---:|---|
| 0 | NULL | 0x0000 | 0x00000000 | 308 | — |
| 1 | NULL | 0x1000 | 0x00006000 | 6,696 / 6,952 | — |
| 2 | LOAD | 0x3000 | 0x00000000 | 5,356 / 5,185 | R E |
| 3 | LOAD | 0x44EC / 0x4444 | 0x2000 | 128 / 149 | RW |
| 4 | LOAD | 0x456C / 0x44DC | 0x3000 | 804 / 548 | RW |
| 5 | LOAD | 0x4890 / 0x4700 | 0x4000 | 144 / 152 | RW |
| 6 | DYNAMIC | 0x4920 / 0x4798 | 0x5000 | 152 | RW |
| 7 | LOAD | 0x4920 / 0x4798 | 0x5000 | 2,057 / 2,182 | RW |

Two consequences, both corrected from my initial wrong segment labels (the
`struct` field order was correct; `readelf` merely suppresses OS/proc flag bits):

- `ph2` is the first **R+X LOAD at file offset 0x3000**, not a metadata page
  starting at offset 0. `ph1` is a `PT_NULL` at 0x1000 whose `p_filesz`
  (6,696 / 6,952) spans the DER certificate chain. The bytes 0x0134..0x3000
  are the header-adjacent area covered only by `ph1` (a NULL segment) — the
  chain is **not inside any LOAD segment**.
- The file tail after `max(p_offset + p_filesz)` (0x5129 / 0x501E) is all zeros
  through the 24,576-byte end; it is not a program header's `p_filesz`.

Shannon entropy per 4 KiB page: enchilada
`0.248 / 7.328 / 1.148 / 6.987 / 4.332 / 0.678`; instantnoodle
`0.241 / 7.360 / 0.885 / 6.951 / 4.287 / 0.079`. Page 0 is the ELF header and
phdr table plus sparse metadata; page 1 is dense high-entropy data (the DER
chain); pages 3–4 are ARM code; page 5 is largely zero. No compression magic
was found in the `ph3` marker page (`[N]`), and `ph3` did not match
SHA-1/SHA-256/SHA-384/SHA-512 of `ph4`, the certificate region, or the
header+phdr table (`[N]`). Its role as a signature/hash block is `[U]`.

## 3. Certificate chain `[F]`

Scanning the entire file for DER `SEQUENCE` objects with a nested TBSCertificate
gives a **contiguous three-certificate chain** on both bodies, inside the
`ph1` NULL region at 0x1000. Each chain ends before 0x2100; the following bytes
are `0xFF` padding.

### enchilada

| idx | file offset | DER length | SHA-256 prefix | subject | issuer |
|---:|---:|---:|---|---|---|
| 0 | 0x1228 | 1,316 | `97b2a0ef4e118d90…` | `C=US, CN=SecTools Test User, L=San Diego, O=SecTools, ST=California`, nine `OU` attributes encoding `01 000000000000000C SW_ID`, `02 600000000051459B HW_ID`, `04 0051 OEM_ID`, `05 00000128 SW_SIZE`, `06 459B MODEL_ID`, `07 0001 SHA256`, `03 0000000000000000 DEBUG`, `08 0000000000000116 APP_ID`, `13 0001 IN_USE_SOC_HW_VERSION` | `QUALCOMM Attestation CA` |
| 1 | 0x1750 | 1,133 | `17599460669d7a36…` | `QUALCOMM Attestation CA` | `QCT Root CA 1` (General Use Test Key for testing 13 only) |
| 2 | 0x1BC1 | 1,149 | `dd7c5f2e53176bee…` | `QCT Root CA 1` (General Use Test Key for testing 13 only) | self-signed |

Total DER chain span 0x1228..0x2042 = 3,610 B. The leaf `notBefore` is `Nov 25
15:51:24 2021 GMT`, `notAfter` `Nov 20 15:51:24 2041 GMT` `[F]`.

### instantnoodle

| idx | file offset | DER length | SHA-256 prefix | subject | issuer |
|---:|---:|---:|---|---|---|
| 0 | 0x1328 | 1,033 | `0cfea409f3255bfc…` | `C=US, ST=California, CN=SecTools Test User, O=SecTools, L=San Diego` | `OEM Attestation CA` |
| 1 | 0x1735 | 1,091 | `3ed0e7681201bad4…` | `OEM Attestation CA` | `QCT Root CA 1` (General Use Key) |
| 2 | 0x1B7C | 1,085 | `e6be7b4be4ffee9c…` | `QCT Root CA 1` (General Use Key) | self-signed |

Total DER chain span 0x1328..0x1FBD = 3,221 B. Leaf `notBefore` `Jun 11
13:57:23 2024 GMT`, `notAfter` `Jun 06 13:57:23 2044 GMT` `[F]`.

Both chains are three certificates with a distinct leaf per device image and
an attestation CA in the middle. The Qualcomm-production vs OEM-attestation
intermediate split mirrors the FP6 `tz.img` block A/block B split documented in
`research/fleet/tz-image-cross-device.md`, but the actual certificate bytes
here are not the FP6 ones (`[N]`: SHA-256 prefixes disjoint). Do not re-claim
the FP6 root identity.

## 4. What remains open `[U]`

- The signed range: no signature object whose verification over any measured
  range was demonstrated; `ph3` did not verify as a plain digest of any
  candidate message tested. The signature algorithm and signed extent are
  `[U]`.
- The meaning of `ph3`'s high-entropy page and the `ph1` NULL region's
  non-certificate bytes is `[U]`; no decompression or disassembly was done.
- The 24 larger `storsec.img` corpus rows (126,976 / 131,072 B) were not on
  disk; whether they are the same ELF32 object plus extra pages is `[U]`.

## 5. Implementation

`implementations/storsec-fleet/storsec_probe.py` is a stdlib parser that
validates the ELF32 geometry against measured facts, finds the DER chain
independently of any segment, and reports offsets, lengths, SHA-256 prefixes
and certificate subjects/issuers (≤16-byte samples only).
`make_storsec_fixture.py` builds a synthetic fixture; `test_storsec_probe.py`
asserts the geometry and chain invariants with no proprietary payload.
