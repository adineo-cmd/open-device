# xiaomi Redmi_8 — `gpu` family: verified absent (0 rows), boot-only slice

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1865](https://github.com/adineo-cmd/open-device/issues/1865).

Gate −1: extends the device-stub pattern; #1861–#1864 (the boot-only 10-row
doubled slice) and the `Redmi_Note_7_Pro` GPU corpus rows are cited and reused,
not rebuilt. Gate 0: comment 7253845538, decision **PARTIAL** — 5 exact GitHub
code-search queries; hits are benchmark/wiki/spec noise, no classified GPU row.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`gpu` is **absent** from this device's census slice: **0 rows out of 10**
`[F]`. The entire slice is `boot` 10 (five filenames doubled at
`xiaomi/Mi439/radio`: `boot.img`, `dtbo.img`, `recovery.img`,
`unsparse_super_empty.img`, `vbmeta.img`) `[F]`. A filename scan found **0**
matches for the Adreno grammar `aNNN_`, `gmu`, `zap`, `sqe`, `pm4`, `pfp` or
`adreno` `[F]`.

By contrast, the deeper Xiaomi sibling `Redmi_Note_7_Pro` has **3 GPU rows** in
the same corpus: `a630_sqe.fw` (32,136 B), `a612_zap.mdt` (6,860 B) and
`a612_rgmu.bin` (3,072 B) `[F]`. The difference is an extract-depth/capture
fact, not a claim about either device's GPU hardware `[I]`.

## 2. Local payload absence and honest negatives `[N]`/`[U]`

- 0/10 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- 0/10 is a **census fact**; no claim is made about on-device GPU hardware,
  Adreno generation or extraction depth `[N]`/`[I]`. The inventory `soc` cell is
  blank `[F]`, so no silicon identification is available `[U]`.
- No container, ELF, ISA or signature claim is made for any row `[U]`.

## 3. Status

`gpu` on Redmi_8 is **verifiably absent** from the corpus: 0/10 rows in a
boot-only slice, contrasted with the deeper sibling's 3 Adreno-grammar rows.
Deliverable is the census-absence verdict; no bytes were fetched or committed.
