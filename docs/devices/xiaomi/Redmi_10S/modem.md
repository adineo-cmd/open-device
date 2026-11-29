# xiaomi Redmi_10S — `modem` family (1 row, MTK `md1img`)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1848](https://github.com/adineo-cmd/open-device/issues/1848).

Gate −1: extends the device-stub pattern; `research/mediatek/rosemary-census.md`
(MT6785 `md1img` architecture map, F-31/F-36), `Poco_12C/boot.md` (`1a_1` twin),
`Redmi_10S/boot.md` (MTK firmware-in-`other` shape) and `sharing-clusters.csv`
are cited and reused, not rebuilt. Gate 0: comment 7252984323, decision
**PARTIAL** — 5 exact GitHub code-search queries returned own studies and a
tracker; no new byte claims are made here.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. The single row `[F]`

| property | value |
|---|---|
| rows | 1 |
| filename / size / md5 | `md1img.img` / 60,178,432 B / `457a4c276aacf04173adbc00fcd99c1f` |
| `db_type` / `blob_subfamily` | UNKNOWN / *(blank)* |
| path | `xiaomi/rosemary/radio` |
| `interface_documented` / `priority` | `n` / `P3` |
| `isa_identified` | `mtk_hdr container; modem region = MIPS32 LE + MIPS16e (F-31); md1dsp region = MTK MD32-class (F-36); filter/DB payloads unsigned data` |

This is the device's only `modem` row out of 89 corpus rows `[F]`. The `isa_identified`
cell credits **F-31** (MIPS32 LE + MIPS16e for `md1rom`) and **F-36** (MD32-class
`md1dsp`), both independently decode-verified in `research/mediatek/docs/`
`[F, via prior research]`. No byte-level work is re-done here `[N]`/`[U]`.

## 2. The `1a_1`/`2a_1` twin contrast `[F]`

`md1img.img` appears in exactly 2 corpus rows, one per MTK device
(`sharing-clusters.csv`):

| device | filename | bytes | md5 prefix |
|---|---|---:|---|
| Redmi_10S (`rosemary`) | `md1img.img` | 60,178,432 | `457a4c276aac…` |
| Poco_12C (`earth`) | `md1img.img` | 63,746,048 | `92d9671bbca4…` |

Different sizes and different md5s: the two are *not* byte-twins `[F]`.
`Poco_12C/boot.md` records the census-vs-DB size disagreement on both devices
and attributes the naming token to a connectivity-chip revision `[F, via prior
research]`. The 3,567,616 B difference between the two DB sizes is a fact
`[F]`; its cause is `[U]` (distinct builds, not a claimed decode).

## 3. What the prior census found inside this partition `[F, via prior research]`

`research/mediatek/rosemary-census.md` documents a byte-level census of
`md1img` (partition 60,190,720 B in the LineageOS payload; its sub-payload sizes
differ from the DB row because the DB's `size_bytes` is the whole partition as
captured in the lab's build). Its 18 sub-payload decomposition includes:

- `md1rom` (26,682,512 B) — raw image, no ELF; F-31 decode-verified as
  **MIPS32 LE + MIPS16e**, overturning the earlier nanoMIPS attribution `[F]`.
- `md1dsp` (6,783,260 B) — GFH MMM-chain with record type 260 and `DSP!`
  magic; F-36 byte-verified the container and identified the core as
  **MTK MD32-class**, with a remaining instruction-level decode gap `[F]`.
- 8 `md1_filter*`, `md1_emfilter`, `md1_mddbmeta`, `md1_mddbmetaodb`, `md1_mddb`,
  `md1_mdmlayout`, `md1_file_map` — unsigned data payloads `[F]`.
- Build string `MOLY.LR13.R1.MP.V89.6.P79` `[F]`.

These findings are cited, not re-derived or re-measured in this issue `[I]`.

## 4. Local payload absence `[N]`

0/1 rows have a byte-identical local payload by md5 in `data-fetch/` (only
`instantnoodle` and `larry` trees are local) `[F]`. No payload was fetched and
no bytes are committed `[F]`.

## 5. Honest negatives `[U]`

- The `isa_identified` text is a corpus cell quoting prior research, not a
  measurement in this issue `[I]`.
- `db_type=UNKNOWN` is a corpus tag, not a container determination `[I]`.
- The 3,567,616 B DB-size difference between the two MTK devices has no
  byte-level cause established here `[U]`.
- No claim is made that this Qualcomm-family bucket correctly hosts an MTK
  modem; the taxonomy is followed as recorded `[I]`.

## 6. Status

`modem` on Redmi_10S is **present as one MTK `md1img` row**: 60,178,432 B,
fleet-paired with Poco_12C but not byte-identical, with the already-verified
MTK container/ISA findings credited and an honest 0/1 local-payload negative.
Deep decode remains `[U]`.
