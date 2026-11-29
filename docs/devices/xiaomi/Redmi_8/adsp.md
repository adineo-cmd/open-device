# xiaomi Redmi_8 — `adsp` family: verified absent (0 rows), boot-only slice

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1861](https://github.com/adineo-cmd/open-device/issues/1861).

Gate −1: extends the device-stub pattern; #1862 (`Redmi_8/boot.md`: 10 rows =
5 filenames doubled at one path), `Redmi_Note_7_Pro/boot.md` (deeper sibling)
and `sharing-clusters.csv` are cited and reused, not rebuilt. Gate 0: comment
7253693714, decision **PARTIAL** — 5 exact GitHub code-search queries, three
zero, the rest vendor makefile noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`adsp` is **absent** from this device's census slice: **0 rows out of 10**
`[F]`. The entire slice is `boot` 10 — five filenames each duplicated at
`xiaomi/Mi439/radio`: `boot.img` (67,108,864 B), `dtbo.img` (8,388,608 B),
`recovery.img` (67,108,864 B), `unsparse_super_empty.img` (4,772 B) and
`vbmeta.img` (8,192 B), five distinct md5 `[F]`. A filename scan found **0**
matches for `adsp`, `dsp`, `mdt` or `bm2n` `[F]`.

The inventory records `xiaomi/Redmi_8 (Mi439)` with 10 rows and a blank SoC
cell `[F]`; the corpus supplies no silicon identification `[U]`. The verdict
is therefore a **census absence**, not a hardware claim `[I]` — most likely a
shallow-extraction slice, as the sibling `Redmi_Note_7_Pro` has 10 rows across
4 families with no ADSP rows either `[F, via prior]`/`[I]`.

## 2. Local payload absence and honest negatives `[N]`/`[U]`

- 0/10 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- No container, ELF, ISA or signature claim is made for any row `[U]`.
- The 10 rows are not 10 distinct firmware images: they are 5 identities
  doubled by a same-path double extraction `[F]/[I, via #1862]`.

## 3. Status

`adsp` on Redmi_8 is **verifiably absent** from the corpus: 0/10 rows in a
boot-only slice. Deliverable is the census-absence verdict; no bytes were
fetched or committed.
