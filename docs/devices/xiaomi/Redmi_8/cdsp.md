# xiaomi Redmi_8 — `cdsp` family: verified absent (0 rows), boot-only slice

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1864](https://github.com/adineo-cmd/open-device/issues/1864).

Gate −1: extends the device-stub pattern; #1861 (`adsp.md`: boot-only 10-row
doubled slice), #1862 (`boot.md`) and `sharing-clusters.csv` are cited and reused,
not rebuilt. Gate 0: comment 7253791255, decision **PARTIAL** — 5 exact GitHub
code-search queries, four zero, the rest kernel-log/vendor-manifest noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 10**
`[F]`. The entire slice is `boot` 10 (five filenames doubled at
`xiaomi/Mi439/radio`: `boot.img`, `dtbo.img`, `recovery.img`,
`unsparse_super_empty.img`, `vbmeta.img`) `[F]`. A filename scan found **0**
matches for `cdsp`, `dsp`, `mdt`, `vpu`, `npu` or `bm2n` `[F]`. No Qualcomm CDSP
PIL grammar (`cdsp.mdt` + `cdsp.bNN` + `cdspr.jsn`) and no compute substitute
appear in the slice `[F]`.

## 2. Local payload absence and honest negatives `[N]`/`[U]`

- 0/10 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- 0/10 is a **census fact**; no claim is made about on-device compute DSP
  hardware or extraction depth `[N]`/`[I]`. The inventory `soc` cell is blank
  `[F]`, so no silicon argument is available `[U]`.
- No container, ELF, ISA or signature claim is made for any row `[U]`.

## 3. Status

`cdsp` on Redmi_8 is **verifiably absent** from the corpus: 0/10 rows in a
boot-only slice with no compute substitute. Deliverable is the census-absence
verdict; no bytes were fetched or committed.
