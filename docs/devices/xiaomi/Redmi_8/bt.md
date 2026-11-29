# xiaomi Redmi_8 — `bt` family: verified absent (0 rows), boot-only slice

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1863](https://github.com/adineo-cmd/open-device/issues/1863).

Gate −1: extends the device-stub pattern; #1861 (`adsp.md`: boot-only 10-row
doubled slice), #1862 (`boot.md`) and `sharing-clusters.csv` are cited and reused,
not rebuilt. Gate 0: comment 7253743310, decision **PARTIAL** — 5 exact GitHub
code-search queries; hits are Halium/tracker/vendor noise, no classified BT row.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 10**
`[F]`. The entire slice is `boot` 10 (five filenames doubled at
`xiaomi/Mi439/radio`: `boot.img`, `dtbo.img`, `recovery.img`,
`unsparse_super_empty.img`, `vbmeta.img`) `[F]`. A filename scan found **0**
matches for `bt`, `bluetooth`, `btrtl`, `qca`, `rome` or `cpp_firmware` `[F]`.
No `db_type=BLUETOOTH` or `WIFI_GPS_BLUETOOTH` row appears in the slice `[F]`.

Unlike `Redmi_4A`, whose Bluetooth is captured as the `WIFI_GPS_BLUETOOTH`-tagged
`cpp_firmware` set under `wifi` (#1854), this device's slice has **no
connectivity substitute of any kind** `[F, via prior]`/`[I]`. The extractor
captured only bootloader/AVB/DTB images `[I]`.

## 2. Local payload absence and honest negatives `[N]`/`[U]`

- 0/10 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- 0/10 is a **census fact**; no claim is made about on-device Bluetooth
  hardware or extraction depth `[N]`/`[I]`. The inventory `soc` cell is blank
  `[F]`, so no silicon argument is available `[U]`.
- No container, ISA or signature claim is made for any row `[U]`.

## 3. Status

`bt` on Redmi_8 is **verifiably absent** from the corpus: 0/10 rows in a
boot-only slice with no connectivity substitute. Deliverable is the
census-absence verdict; no bytes were fetched or committed.
