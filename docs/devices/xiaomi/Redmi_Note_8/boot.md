# xiaomi Redmi_Note_8 — `boot` family (4 rows / 142,610,432 B, partial AOSP set)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1889](https://github.com/adineo-cmd/open-device/issues/1889).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_8/boot.md` (#1862, doubled
5-name set), `Redmi_Note_7_Pro/boot.md` (#1880, unique 5-name set),
`OnePlus_7T_Pro/boot.md` (#1466, equal-size cohort), `Poco_F5/boot.md` (#1790) and
`research/fleet/boot-family-spec.md` are cited and reused, not rebuilt. Gate 0:
comment 7255338384 — 5 exact GitHub code-search queries, decision **PARTIAL**;
hits are porting docs/wiki/MIUI noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. The 4 rows `[F]`

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `boot.img` | 67,108,864 | `a6543b65cc87d58415b736519c3ae9b5` | `BOOT` | `xiaomi/ginkgo/radio` |
| `recovery.img` | 67,108,864 | `02f803e5223514269d958f3f03b18364` | `BOOT` | `xiaomi/ginkgo/radio` |
| `dtbo.img` | 8,388,608 | `6e3632cc500205e2bf2eb7206e7fd457` | `DTB` | `xiaomi/ginkgo/radio` |
| `vbmeta.img` | 4,096 | `5ca23a630236d0e4da7d0f3f6a11fd81` | `AVB` | `xiaomi/ginkgo/radio` |

Rows / bytes / distinct md5: **4 / 142,610,432 / 4** — no duplicates, one path
`[F]`. `interface_documented=n`, `isa_identified` and `sha256_if_listed` blank on
4/4 rows `[F]`. `boot.img` + `recovery.img` = 134,217,728 B = **94.11 %** of the
family bytes `[F]`.

This is the AOSP 5-name boot set **minus `unsparse_super_empty.img`**: the
sibling `Redmi_Note_7_Pro` (#1880) has all 5 names at 142,619,300 B, and
`Redmi_8` (#1862) has the same 5 names doubled into 10 rows `[F, via prior]`.
Here `vbmeta.img` is **4,096 B**, whereas both siblings' `vbmeta.img` is 8,192 B
`[F, via prior]`/`[F]`; the difference is a corpus fact, not a security claim
`[I]`.

## 2. Structural reading, credited `[S, via prior]`/`[I]`

`boot.img` and `recovery.img` have **equal sizes but different md5s** `[F]` —
the 17-device fixed-capacity-window cohort in `OnePlus_7T_Pro/boot.md` (#1466)
`[S, via prior]`. The four names and their `BOOT`/`DTB`/`AVB` type split match
the boot-family grammar in `research/fleet/boot-family-spec.md` `[S, via prior]`.
No container parse, AVB descriptor read or ISA identification was done here
`[N]`/`[U]`; the corpus's `isa_identified` column is blank on all 4 rows `[F]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/4 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- No claim is made about the boot chain's generation, signing state or why
  `unsparse_super_empty.img` is absent from this slice `[U]`.
- No bytes were fetched or committed.

## 4. Status

`boot` on Redmi_Note_8 is **present as 4 rows / 142,610,432 B**: a partial AOSP
set (no `unsparse_super_empty.img`) with the equal-size/different-md5
`boot.img`/`recovery.img` pair and a 4,096-B `vbmeta.img`. Structure is credited
from prior studies; no byte claims were made here.
