# xiaomi Redmi_4A — `bt` family: verified absent (0 rows), BT captured under `wifi`

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1854](https://github.com/adineo-cmd/open-device/issues/1854).

Gate −1: extends the device-stub pattern; `research/laptop/wifi-cpp-firmware-family.md`
(Mi8917's 12 `cpp_firmware` rows tagged WIFI_GPS_BLUETOOTH), `sharing-clusters.csv`,
#1852 (`adsp.md`) and #1853 (`boot.md`) are cited and reused, not rebuilt. Gate 0:
comment 7253285646, decision **PARTIAL** — 5 exact GitHub code-search queries;
hits are Halium/CVE/vendor-site noise, no classified BT row.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 17** (the
slice is `wifi` 12 · `boot` 3 · `gpu` 2) `[F]`. A filename scan of all 17 rows
found **0** matches for `bt`, `bluetooth`, `btrtl`, `qca` or `rome` substrings
`[F]`. No `db_type=BLUETOOTH` row appears in the slice `[F]`.

## 2. The capture-scope substitute `[F, via prior research]`

All 12 `wifi` rows are `cpp_firmware_v1_*.fw` files (16,128 or 16,384 B) at
`xiaomi/Mi8917/vendor/firmware`, tagged **`db_type=WIFI_GPS_BLUETOOTH`**
`[F]`. `research/laptop/wifi-cpp-firmware-family.md` documents the 9-device set
(`Mi8917; Mi8937; discovery; ginkgo; kirin; laurel_sprout; mermaid; pioneer;
voyager`) and the four-variant `v1_12_1` subset `[F, via prior]`. So this
device's connectivity firmware was captured as a combined WiFi/GPS/Bluetooth
family under `wifi`, and no standalone BT image exists in the corpus `[I]`.
The family's byte-level decode is handled in #1860, not here `[I]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/17 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- 0/17 is a census fact; no claim is made about on-device Bluetooth hardware
  `[N]`/`[I]`.
- The `WIFI_GPS_BLUETOOTH` tag is a corpus annotation, not a verified container
  or ISA determination `[I]`; whether a future taxonomy would split a `bt`
  family out of these files is `[U]`.
- No container, ISA or signature claim is made for any row `[U]`.

## 4. Status

`bt` on Redmi_4A is **verifiably absent** from the corpus: 0/17 rows with no
BT-named file, while the device's connectivity firmware is captured under
`wifi` as the 12-row `cpp_firmware` set tagged `WIFI_GPS_BLUETOOTH`. The
deliverable is the census-absence verdict with the substitute identified; no
bytes were fetched or committed.
