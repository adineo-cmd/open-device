# Realme_9_Pro — `boot` family (8 rows, the unique sibling pair)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1835](https://github.com/adineo-cmd/open-device/issues/1835).

Gate −1: extends the device-stub pattern; #1826 (`Realme_10_Pro/boot.md`:
unique 8/8 byte-identical sibling pair among 17 same-set devices, 135
zero-overlap pairs) is cited and reused, not rebuilt. Gate 0: comment 7251779319,
decision **PARTIAL** — 5 exact GitHub code-search queries returned generic
ROM/guide pages and this repo's generated boot family page; no source
classifies this device's eight rows.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/larry/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and twin proof `[F]`

| property | value |
|---|---|
| rows | 8 |
| distinct filenames / md5 | 8 / 8 |
| total bytes | 197,070,848 |
| paths | 1 — `realme/oscar/radio` |
| size alignment | 8/8 multiples of 4096 |

All 8 `(filename, size, md5)` triples are identical to Realme_10_Pro's: 0
triples unique to either device; only the path prefix `oscar`→`luigi` differs
`[F]`. This makes Realme_9_Pro the *other half* of the unique sibling pair
identified in #1826 — the only pair among 17 devices with the same 8-filename
set that shares any md5 at all `[F, via #1826]`.

## 2. The eight rows `[F]`

| filename | bytes | md5 | `db_type` | stage role `[I, via #1826]` |
|---|---:|---|---|---|
| `xbl.img` | 3,538,944 | `ca0bfbb36161597…` | UEFIBOOT | XBL primary bootloader |
| `xbl_config.img` | 65,536 | `40ec3d0b86cb…` | ELF64 | XBL config fragment |
| `abl.img` | 208,896 | `99a23f521164…` | UEFIBOOT | ABL / fastboot |
| `qupfw.img` | 57,344 | `50f11606d63d…` | ELF64 | QUP serial-engine firmware |
| `rpm.img` | 253,952 | `ae0e313faea9…` | ELF64 | RPM power manager |
| `boot.img` | 167,772,160 | `0d231a3860ec…` | BOOT | kernel + ramdisk |
| `dtbo.img` | 25,165,824 | `73c735dec148…` | DTB | device-tree overlay |
| `vbmeta.img` | 8,192 | `fe642d2f3b2a…` | AVB | AVB metadata |

The stage roles are inferred from filenames and `db_type` in #1826; no payload
was read here, so they remain `[I]` `[U]`. The `db_type=ELF64` tags on
`xbl_config.img`/`qupfw.img`/`rpm.img` are corpus classifications, not
byte-verified ISA observations `[I]`.

## 3. Local payload absence `[N]`

0/8 rows have a byte-identical local payload by md5 in `larry/` `[F]`. The
`larry/` LineageOS extraction carries boot and dtbo partitions, but their
builds differ from the corpus rows (different md5), and no radio partition
is flashed `[F, via second-device-larry.md]`. No payload was fetched and no
bytes are committed.

## 4. Honest negatives `[U]`

- No container, signature or ISA claim is made for any of the eight images;
  all are database rows only here `[N]`/`[U]`.
- The 8/8 twin proof establishes identical bytes between the two devices;
  it does not establish what those bytes contain `[I]`/`[U]`.
- Whether the 4096-byte alignment is a partition-flash convention or a
  build-tool artifact is `[U]`.

## 5. Status

`boot` on Realme_9_Pro is **present**: the complete 8-part boot chain,
197,070,848 B, byte-identical to Realme_10_Pro after `oscar`→`luigi` path
normalization, and the other half of the cohort's unique sibling pair. The
deliverable is the twin proof plus an honest 0/8 local-payload negative; all
stage roles stay credited to #1826 as inference.
