# xiaomi Redmi_8 — `modem` family: verified absent (0 rows), boot-only slice

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1866](https://github.com/adineo-cmd/open-device/issues/1866).

Gate −1: extends the device-stub pattern; #1861–#1865 (the boot-only 10-row
doubled slice) and `Mi439` inventory are cited and reused, not rebuilt. Gate 0:
comment 7253904419, decision **PARTIAL** — 5 exact GitHub code-search queries;
hits are manual/tracker/OTA-manifest noise, one zero count.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`modem` is **absent** from this device's census slice: **0 rows out of 10**
`[F]`. The entire slice is `boot` 10 (five filenames doubled at
`xiaomi/Mi439/radio`: `boot.img`, `dtbo.img`, `recovery.img`,
`unsparse_super_empty.img`, `vbmeta.img`) `[F]`. A filename scan found **0**
matches for `modem`, `md1`, `mbn`, `mcfg`, `qcn`, `efs`, `fsg`, `nvm` or `mdm`
`[F]`; `db_type` is `BOOT` 6 / `DTB` 2 / `AVB` 2, with no `MODEM` row `[F]`.

Unlike the MediaTek devices, whose modem is captured as `md1img.img` under
`other` (e.g. `Redmi_10S` #1849), this device's slice has **no modem substitute
of any kind** `[F, via prior]`/`[I]`. The extractor captured only bootloader,
DTB and AVB images `[I]`.

## 2. Local payload absence and honest negatives `[N]`/`[U]`

- 0/10 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- 0/10 is a **census fact**; no claim is made about on-device modem hardware,
  extract depth or the reason for the sparse slice `[N]`/`[I]`. The inventory
  `soc` cell is blank `[F]`, so no silicon argument is available `[U]`.
- No container, ELF, ISA or signature claim is made for any row `[U]`.

## 3. Status

`modem` on Redmi_8 is **verifiably absent** from the corpus: 0/10 rows in a
boot-only slice with no modem substitute. Deliverable is the census-absence
verdict; no bytes were fetched or committed.
