# xiaomi Redmi_10S — `gpu` family: verified absent (0 rows), no Adreno grammar

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1847](https://github.com/adineo-cmd/open-device/issues/1847).

Gate −1: extends the device-stub pattern; `research/mediatek/rosemary-census.md`
(MT6785 Helio G95, 12-firmware-partition census), #1843 (`Redmi_10S/adsp.md`)
and #1846 (`Redmi_10S/cdsp.md`) are cited and reused, not rebuilt. Gate 0:
comment 7252937766, decision **PARTIAL** — 5 exact GitHub code-search queries
returned this repo's research and noise; no source reports a GPU blob here.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`gpu` is **structurally absent** from this device's census slice: **0 rows
out of 89**. The 89 rows are `other` 80 · `boot` 5 · `wifi` 2 · `modem` 1 ·
`bt` 1 — no `gpu`, `cdsp`, `adsp`, `tz` rows. A filename scan of all 89 rows
found **0** matches for the Adreno grammar substrings `gmu`, `sqe`, `zap`,
`gpu`, `mali` or `adreno` `[F]`.

The hardware is MT6785 Helio G95 `[F, via rosemary-census.md]`, whose GPU is
Mali-class, not Adreno; the rosemary census enumerates exactly **12 firmware
partitions** for this device and none is a GPU partition `[F, via prior
research]`. Qualcomm GMU/SQE/ZAP grammar therefore does not apply `[I]`.

## 2. Local payload absence `[N]`

0 of the 89 rows have a byte-identical local payload by md5 in `data-fetch/`
(only `instantnoodle` and `larry` trees are local) `[F]`. No payload was
fetched or parsed in this issue `[N]`.

## 3. Honest negatives `[U]`

- 0/89 is a database-census fact, corroborated by an independent byte-level
  census of this device showing no GPU partition `[N]`/`[F, prior]`.
- No ISA, container or signature claim is made; the exact GPU model is not
  asserted from the absent corpus rows `[U]`.
- The 12-partition list is from prior research, not re-derived here `[I]`.

## 4. Status

`gpu` on Redmi_10S is **verifiably absent** from the corpus: 0/89 rows, MT6785
silicon with no Adreno-style GPU firmware set. The deliverable is the
device-level absence verdict with the grammar-negative filename scan; no bytes
were fetched or committed.
