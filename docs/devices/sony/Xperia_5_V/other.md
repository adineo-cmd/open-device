# Sony Xperia_5_V — `other` family (metadata-only census)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1975](https://github.com/adineo-cmd/open-device/issues/1975).

Gate −1: extends the device-stub pattern; the family-level docs
`research/fleet/other-audio.md`, `other-fingerprint.md`, `other-misc.md` and
`other-gpu-compute.md` remain in place and are cited, not rebuilt. Gate 0:
comment 7245055749, decision **PARTIAL** — 15 exact GitHub code-search queries;
Cirrus `cs40l2x`/`cs35l45` GPL drivers and Sony/LineageOS manifests are credited
prior art, but no public source describes these calibration containers or the
Xperia_5_V row set. Rule 1: comment 7245063393 corrects my own wrong DELTA line
that conflated filename identity with payload identity.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`. No payload on
disk or fetched; no proprietary bytes. Stdlib Python 3 with `python3 -I`,
`csv`/`collections` only. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| property | value |
|---|---|
| rows | 14 |
| distinct filenames | 14 |
| distinct md5 | 13 |
| distinct sizes | 10 |
| total bytes | 371,445 |
| `db_type=AUDIOAMP` | 10 |
| `db_type=ELF64` | 2 |
| `db_type=UNKNOWN` | 2 |

The 14 rows partition cleanly into already-mapped families:

| group | rows | committed family doc |
|---:|---|---|
| `cs35l45` speaker cal/prot (`L-`/`R-` × `cali`/`prot`) | 4 | `research/fleet/other-audio.md` |
| `cs40l20.bin`, `cs40l25a_{a2h,a2h1,a2h2,a2h3,cal}.bin` | 6 | `research/fleet/other-audio.md` (haptics cohort) |
| `CAMERA_ICP.mdt`, `evass.mdt` | 2 | `research/fleet/other-fingerprint.md` (TEE TA container class) |
| `unified_ksqs.bin` | 1 | `research/fleet/other-misc.md` |
| `touch_module_id_0x02.img` | 1 | `[U]` — no committed subfamily doc |

One md5 collision on this device: `cs40l25a_a2h.bin` and `cs40l25a_a2h2.bin`
both have md5 `7711a0a4f48e…` at 440 B, so the 14 filenames represent 13
distinct payloads `[F]`.

## 2. Xperia_1_V twin `[F]`

Xperia_1_V carries the same 14-row `other` census. Comparing `(filename, size,
md5)` triples:

- **13/14 filenames** are shared; the only name difference is
  `touch_module_id_0x02.img` (5V) vs `touch_module_id_0x01.img` (1V). The `0x02`
  vs `0x01` suffix is a touch-module ID label, not a payload size difference
  (both are 131,072 B but have different md5s) `[F]`.
- Only **7/14 exact triples** are byte-identical: `cs40l20.bin` (1,412 B),
  `cs40l25a_a2h.bin` (440 B), `cs40l25a_a2h1.bin` (440 B),
  `cs40l25a_a2h2.bin` (440 B), `cs40l25a_a2h3.bin` (440 B), `cs40l25a_cal.bin` (168 B), and `unified_ksqs.bin`
  (211,997 B).
- The other **7 shared filenames have different md5s** on the two devices:
  `CAMERA_ICP.mdt` (5,484 B), `evass.mdt` (5,404 B), and the four
  `L/R-cs35l45-dsp1-spk-{cali,prot}.bin` files (calibration/protection data).
  Same filename therefore does **not** imply same payload across these two
  generations `[F]`.

This split is a correction of my own Gate 0 DELTA claim that 13/14 files were
byte-identical (comment 7245063393) `[F]`.

## 3. Honest negatives `[N]` / `[U]`

- No payload for any of the 14 rows; no container layout, ISA proof or
  interface facts are asserted. `[U]`. The `db_type=ELF64` tag on two rows
  (`CAMERA_ICP.mdt`, `evass.mdt`) is a database classification, not an
  ELF magic observation (compare `other-fingerprint.md` where `.mdt` files
  are PIL split containers); do not treat it as verified `[I]`.
- Public prior art is manifest-level (LineageOS/Sony `proprietary-files.txt`,
  vendor `.mk`) plus Cirrus GPL drivers that load the `cs40l2x`/`cs35l45`
  firmware by name. No source found describes the `cs40l25a_a2h*` or
  `cs35l45` calibration container format `[N]`.
- `touch_module_id_0x02.img` has no committed subfamily doc; its 131,072 B
  extent is 32 × 4,096, suggesting a partition extent rather than a payload
  length `[I]`, unverified without the file `[U]`.
- All 14 rows have empty `path`, so on-device location cannot be derived from
  the matrix `[N]`.

## 4. Status

The `other` family on Xperia_5_V is **present** (14 rows, 13 payloads) and its
rows fall into already-mapped device-side families. The unique contribution
here is the Xperia_1_V twin comparison: 13 shared names, only 7 shared
payload-identical triples. Deep-RE remains gated on obtaining a payload.
