# xiaomi Redmi_K60_Pro — `boot` family (15 rows / 345,812,992 B, four container grammars)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1871](https://github.com/adineo-cmd/open-device/issues/1871).

Gate −1: extends device work; `research/fleet/boot-family-spec.md` (four
container grammars, fleet basenames and their tag/container mismatches),
`research/qualcomm/docs/bootchain-census.md`, `research/fleet/boot-dtb.md`,
#1870 (`adsp.md`) and #1874 (`gpu.md`) are cited and reused, not rebuilt.
Gate 0: comment 7254201355 — 5 exact GitHub code-search queries, decision
**PARTIAL**; hits are own docs and unrelated Altera/wiki pages.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]` for public-spec facts read
in prior work. No payload bytes were read here.

## 1. The 15 rows `[F]`

| file | bytes | md5 (short) | `db_type` | container, credited `[S, via prior]`/`[I]` |
|---|---:|---|---|---|
| `abl.img` | 233,472 | `91d6afb0…` | `UEFIBOOT` | Android Bootloader / UEFI |
| `aop.img` | 282,624 | `06605040…` | `UNKNOWN` | ELF32 (fleet: `aop.img` ELF32) |
| `aop_config.img` | 16,384 | `98837e8c…` | `ELF64` | ELF32 despite tag (fleet F-7 mismatch) |
| `boot.img` | 201,326,592 | `cff34c69…` | `BOOT` | `ANDROID!` v4 boot image, 4 KiB padded |
| `cpucp.img` | 192,512 | `3a8ae5e6…` | `UNKNOWN` | ELF32 RV32 (fleet) |
| `dtbo.img` | 25,165,824 | `52f52dad…` | `DTB` | DTB/AVB container |
| `init_boot.img` | 8,388,608 | `c3abc091…` | `BOOT` | Android boot image v4 (fleet) |
| `qupfw.img` | 57,344 | `9b0d063f…` | `ELF64` | ELF (fleet) |
| `recovery.img` | 104,857,600 | `4dceca2a…` | `BOOT` | `ANDROID!` v4 boot image, 4 KiB padded |
| `shrm.img` | 65,536 | `607af110…` | `ELF64` | ELF (fleet) |
| `uefi.img` | 2,945,024 | `997509bf…` | `ELF64` | ELF64 + EFI FV inside (fleet) |
| `vbmeta.img` | 8,192 | `297f9ad4…` | `AVB` | AVB descriptor container |
| `xbl.img` | 1,200,128 | `c62bc425…` | `UEFIBOOT` | eXtensible Boot Loader |
| `xbl_config.img` | 188,416 | `dd3a68f6…` | `ELF64` | ELF64, junk machine (fleet F-7) |
| `xbl_ramdump.img` | 884,736 | `cde3fd38…` | `ELF64` | ELF (fleet) |

All 15 rows have 15 distinct md5s and sit at the single path
`xiaomi/socrates/radio` `[F]`. Total **345,812,992 B** `[F]`. `db_type` splits
`ELF64` 6 · `BOOT` 3 · `UEFIBOOT` 2 · `UNKNOWN` 2 · `DTB` 1 · `AVB` 1 `[F]`.

The two dominant rows are `boot.img` (201,326,592 B) and `recovery.img`
(104,857,600 B): together **306,184,192 B = 88.54 %** of this family's bytes
`[F]`. Both are powers of two or near — the fleet study attributes `boot`-tag
size inflation to 4 KiB padding of Android boot images `[S, via prior]`/`[I]`.

## 2. Structural reading, credited `[S, via prior]`/`[I]`

`research/fleet/boot-family-spec.md` established four container grammars under
the single `boot` label: Android boot images (`ANDROID!` magic, v0–v4), AVB
(`AVB0` descriptors), device-tree blobs (DTB/DTBO), and ELF/UEFI executables
(XBL, AOP, QUPFW, SHRM, UEFI) `[S, via prior]`. It also documents that the tag
`ELF64` frequently mislabels 32-bit ELF files: `qupfw`, `shrm`, `aop_config` are
ELF32 per the FP6 census, and `xbl_config.img` carries junk machine fields
`[S, via prior]`. This device's 15 rows exhibit exactly that mixture `[F]`/`[I]`.

No magic bytes, headers, hashes or signature fields were inspected in this
issue `[N]`; the container column is the fleet classification carried forward,
not a new byte-level finding `[I]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/15 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- No claim is made about which bootloader generation, AVB version or boot-image
  header version these specific files use `[U]`.
- The 15 md5s and byte sizes are database facts, not independently fetched
  identities `[F]`.

## 4. Status

`boot` on Redmi_K60_Pro is **present as 15 rows / 345,812,992 B**, a full
Qualcomm boot chain at one path: Android boot/recovery/init_boot images, DTB and
AVB containers, and XBL/AOP/QUPFW/SHRM/UEFI ELF executables. Container grammar
is credited from prior fleet research; no bytes were fetched or committed.
