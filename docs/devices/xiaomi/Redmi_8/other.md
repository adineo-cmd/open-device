# xiaomi Redmi_8 — `other` family: verified absent (0 rows), no census remainder

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1867](https://github.com/adineo-cmd/open-device/issues/1867).

Gate −1: extends the device-stub pattern; #1861–#1866 (the boot-only 10-row
slice and its absence verdicts) and `sharing-clusters.csv` are cited and reused,
not rebuilt. Gate 0: comment 7253966279, decision **PARTIAL** — 5 exact GitHub
code-search queries; hits are manual/changelog/MIUI noise, no classified `other`
row.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`other` is **absent** from this device's census slice: **0 rows out of 10**
`[F]`. The entire slice partitions completely into the single `boot` family:
10 rows = 5 filenames each doubled at `xiaomi/Mi439/radio` — `boot.img`
(67,108,864 B), `dtbo.img` (8,388,608 B), `recovery.img` (67,108,864 B),
`unsparse_super_empty.img` (4,772 B) and `vbmeta.img` (8,192 B), five md5 `[F]`.
No unclassified remainder exists `[F]`. `blob_subfamily` is blank on all 10
rows, while `db_type` splits as `BOOT` 6 / `DTB` 2 / `AVB` 2 `[F]`.

This is a very shallow-slice shape: only bootloader, DTB and AVB images were
captured, with no files falling through to `other` `[F]`/`[I]`. Compare
`Redmi_10S`, whose 89-row slice has 80 `other` rows (#1849) `[F, via prior]`.
Even the deeper sibling `Redmi_Note_7_Pro` (10 rows across 4 families) has no
`gpu`, `modem` or `other` doc of its own in this repo `[F, via prior]`/`[I]`.

## 2. Local payload absence and honest negatives `[N]`/`[U]`

- 0/10 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- 0/10 is a **census fact**; it does not assert that the device has no
  unclassified firmware on-device — only that none was captured in this slice
  `[N]`/`[I]`.
- The 10 rows are 5 identities doubled by a same-path double extraction, not
  10 distinct images `[F]`/`[I, via #1862]`.
- No container, ELF, ISA or signature claim is made for any row `[U]`.

## 3. Status

`other` on Redmi_8 is **verifiably absent** from the corpus: 0/10 rows, with
the slice fully partitioned into `boot`. Deliverable is the census-absence
verdict; no bytes were fetched or committed.
