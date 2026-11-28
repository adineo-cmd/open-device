# OnePlus_8 — `tz` family (PIL structure, 113 payloads verified)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1508](https://github.com/adineo-cmd/open-device/issues/1508).

Gate −1: extends the device-stub pattern and the fleet-level PIL law in
`research/fleet/other-misc.md`, `research/fleet/wifi-wpss.md` and
`research/laptop/qualcomm-adsp-mdt-hash-attestation.md`; none rebuilt. Gate 0:
comment 7245153390, decision **PARTIAL** — 10 exact GitHub code-search queries;
Qualcomm's `Documentation/qseecom.txt` is credited prior art for generic `bNN`
concatenation and `.mdt`+sysfs loading. Rule 1: comment 7245185950 corrects my
own wrong Gate 0 DELTA line that claimed no payload was on disk.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads in `data-fetch/second-device/instantnoodle/` (OnePlus_8 codename).
All 113 matrix rows have byte-identical local payloads (md5 + size matched),
113/113, 0 unmatched. No proprietary bytes are committed. Stdlib Python 3 with
`python3 -I`, `csv`/`collections`/`re`/`struct`/`hashlib` only. Evidence classes
`[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| property | value |
|---|---|
| rows | 113 |
| distinct filenames | 113 |
| distinct md5 | 113 (every row unique) |
| distinct sizes | 80 |
| total bytes | 10,580,161 |
| `db_type` spread | UNKNOWN 35 / DRM 32 / ELF64 18 / SECURITY 17 / FINGERPRINT 9 / BOOT 1 / SECUREBOOT 1 |

By suffix: 92 `*.bNN` PIL segments, 12 `*.mdt` metadata files, 9 standalone
`*.img` images (92+12+9 = 113) `[F]`.

## 2. PIL stem structure `[F]`

The 92 segments and 12 `.mdt` files form **12 PIL stems**. Each stem has one
`.mdt` and a contiguous `b00..bNN` run; the segment counts are:

- **10 stems** have `b00`..`b07` (8 segments) plus one `.mdt` = 9 rows each →
  90 rows: `featenabler`, `hdcp1`, `hdcp2p2`, `hdcpsrm`, `hdcptest`,
  `loadalgota64`, `smplap32`, `smplap64`, `soter64`, `winsecap`.
- **2 stems** (`cmnlib`, `cmnlib64`) have `b00`..`b05` (6 segments) plus one
  `.mdt` = 7 rows each → 14 rows.
- 90 + 14 = 104 rows; the remaining 9 rows are standalone `.img` files:
  `cmnlib.img`, `cmnlib64.img`, `devcfg.img`, `featenabler.img`, `hyp.img`,
  `keymaster.img`, `multiimgoem.img`, `tz.img`, `uefisecapp.img`.

## 3. ELF and phdr facts `[F]`

All 12 `.mdt` files are little-endian ELF `ET_EXEC` with no section headers
(`e_shoff=0`). Two ISA classes occur, split 6/6:

| class | `e_machine` | `e_phoff` | `e_phentsize` | phnum | stems |
|---|---:|---:|---:|---:|---|
| ELF32 | 40 (ARM) | 52 | 32 | 6 | `cmnlib` |
| ELF64 | 183 (AArch64) | 64 | 56 | 6 | `cmnlib64` |
| ELF32 | 40 (ARM) | 52 | 32 | 8 | `hdcp1`, `hdcp2p2`, `hdcpsrm`, `hdcptest`, `smplap32` |
| ELF64 | 183 (AArch64) | 64 | 56 | 8 | `featenabler`, `loadalgota64`, `smplap64`, `soter64`, `winsecap` |

Every `b00` file begins with ELF magic `7f 45 4c 46` and is the exact byte
prefix of its `.mdt`, whose length equals `phdr[0].p_filesz` (244/308/400/512 B
depending on stem) `[F]`.

**1:1 phdr↔segment law verified on 12/12 stems.** For each stem, every phdr
with nonzero `p_filesz` has a size matching exactly one `bNN` file, and the
matching index equals the phdr index (ph0↔b00 … phN↔bNN) `[F]`. phdr 1 carries
flags `0x0220000` and is the hash segment; all other nonempty phdrs are
`PT_LOAD` (type 1) with flags `0x5` or `0x6`, plus one `PT_DYNAMIC`-type phdr
(type 2) where applicable `[F]`.

## 4. SHA-384 attestations `[F]`

Each `.mdt` embeds a 48-byte-stride SHA-384 slot table, one slot per phdr.
Slot `i` equals `SHA-384(b<i>)` for every `i` **except slot 1**, which is
all-zero (the hash segment does not hash itself). Verified 12/12 stems,
including both ISA classes and both phnum variants `[F]`.

The digest-table offset is **not** a constant `0x120` (unlike the ADSP
families in `qualcomm-adsp-mdt-hash-attestation.md`). Five distinct offsets
were measured, found by locating the b00 digest inside the `.mdt`:

| offset | stems |
|---:|---|
| `0x1dc` | `hdcp1`, `hdcp2p2`, `hdcpsrm`, `hdcptest`, `smplap32` |
| `0x214` | `cmnlib` |
| `0x2a8` | `loadalgota64`, `smplap64`, `soter64`, `winsecap` |
| `0x2b0` | `cmnlib64` |
| `0x320` | `featenabler` |

The offsets track the ELF phdr table size and the hash-segment header length;
the exact header-word semantics beyond the digest table are `[U]`.

## 5. Standalone images `[F]` / `[N]`

All 9 `.img` files are ELF little-endian: six AArch64 (`tz.img`, `devcfg.img`,
`featenabler.img`, `hyp.img`, `keymaster.img`, `cmnlib64.img`) and three ARM
(`multiimgoem.img`, `uefisecapp.img`, `cmnlib.img`), one of which
(`multiimgoem.img`) is `ET_REL` (`e_type=0`). `tz.img` is 3,194,880 B, md5
`e94b9b1b3a67066902cc5c730d07e7bb` — the same payload examined in #835
(`research/fleet/tz-image-cross-device.md`); its 23 phdrs and certificate
chain remain as documented there `[F]`.

**Negative `[N]`:** the standalone `.img` files are **not** the byte
concatenation of their PIL `bNN` segments. For `cmnlib` (394,304 B segments vs
401,408 B image), `cmnlib64` (505,872 vs 520,192 B) and `featenabler`
(70,599 vs 90,112 B) neither equality nor a prefix relation holds. They are
distinct ELF artifacts that happen to share a stem name and `phnum`.

## 6. Honest negatives `[U]`

- Signature validity and key material for the 12 PIL stems are `[U]`; no
  signature verification was attempted and none is claimed.
- The meaning of hash-header words outside the digest table is `[U]`.
- `db_type` values are database classifications, not container observations
  `[I]`; the ELF class/machine facts above come from parsed magic/fields.
- No proprietary bytes are committed; the implementation ships synthetic
  fixtures only (`implementations/tz-fleet-pil/`).

## 7. Implementation

`implementations/tz-fleet-pil/` contains `pil_probe.py` (ELF32/ELF64 phdr
parse, digest-table discovery by b00 hash, slot verification, phdr↔segment
1:1 mapping), a synthetic fixture builder and 10 unittest cases. Run with:

```
python3 -I implementations/tz-fleet-pil/test_pil_probe.py
python3 -I implementations/tz-fleet-pil/pil_probe.py <directory> <stem>
```

The probe was also run against all 12 real stems: 12/12 `all_segments_hashed`
and `all_phdrs_mapped`, with no payload bytes copied into the repo.

## 8. Status

The `tz` family on OnePlus_8 is **present**, with full PIL structure verified
against on-disk payloads: 113/113 payload identities matched, 12 stems with
phdr↔segment 1:1 law and SHA-384 attestations, plus 9 standalone ELF images.
Signature validity remains `[U]`.
