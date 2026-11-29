# xiaomi Redmi_4A — `tz` family: verified absent (0 rows), no TEE substitute

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1859](https://github.com/adineo-cmd/open-device/issues/1859).

Gate −1: extends the device-stub pattern; #1852–#1858 (the fully-partitioned
17-row slice and its absence verdicts) and `boot-family-spec.md` are cited and
reused, not rebuilt. Gate 0: comment 7253537808, decision **PARTIAL** —
5 exact GitHub code-search queries; three zero or noise-only counts, no TEE row.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`tz` is **absent** from this device's census slice: **0 rows out of 17**
(`wifi` 12 · `boot` 3 · `gpu` 2) `[F]`. A filename scan of all 17 rows found
**0** matches for `tz`, `tee`, `gz`, `qsee`, `trust`, `secure` or `ta.mdt`
`[F]`. No `db_type=TA` row and no Qualcomm split-TZ PIL set appears in the slice
`[F]`.

Unlike the MediaTek devices (`Redmi_10S`, `Poco_12C`), whose secure-world
firmware is filed as `tee.img`/`gz.img` under `other` (#1850/#1778), **this
device's slice has no `other` rows at all** and therefore no TEE substitute of
any kind `[F, via prior]`/`[I]`. The slice is fully partitioned into `wifi`,
`boot` and `gpu`; see #1858 `[F]`.

## 2. Local payload absence and honest negatives `[N]`/`[U]`

- 0/17 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- 0/17 is a **census fact**; no claim is made about on-device TEE hardware or
  the extraction depth `[N]`/`[I]`. The inventory `soc` cell is empty `[F]`,
  so no silicon argument is available `[U]`.
- No ELF/ISA, program-header or signature claim is made for any row `[U]`.

## 3. Status

`tz` on Redmi_4A is **verifiably absent** from the corpus: 0/17 rows with no
TZ/TEE-named file and no substitute bucket, unlike the MTK devices. Deliverable
is the census-absence verdict; no bytes were fetched or committed.
