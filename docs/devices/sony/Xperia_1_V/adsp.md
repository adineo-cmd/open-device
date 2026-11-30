# sony Xperia_1_V (pdx234) — `adsp` family (45 rows / 230,950,456 B / 30 payloads: a 16-file byte-identical `bm3a73` cluster and a 14-file `bm3a68` set, all 45 names/md5s identical to `Xperia_5_V`)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1942](https://github.com/adineo-cmd/open-device/issues/1942).

Gate −1: extends device work; `Xperia_5_V/adsp.md` (#1969, the identical
45-row / 30-payload census and 16-file cluster), `research/laptop/qualcomm-adsp-bm2n-fleet.md`,
`-variant-matrix.md`, `Xperia_10_V/adsp.md` (#1924, the 6-file `bm2n` fleet) and
`Xperia_1_II/adsp.md` (#1933, the extraction-gap verdict) are cited and reused,
not rebuilt. Gate 0: comment 7273555805 — 4 exact GitHub code-search queries,
**PARTIAL**: 0 / 3 / 3 / 3 hits; public pdx234 device/vendor manifests and
unrelated news/html pages, no bm3a decoder or interface documentation.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; two public pdx234 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Census `[F]`

| property | value |
|---|---|
| device slice | 69 rows / 470,583,271 B (`adsp` 45 · `other` 14 · `boot` 5 · `gpu` 4 · `wifi` 1) |
| `adsp` rows | **45 / 230,950,456 B / 30 md5** |
| `db_type` | `MODEM` on 45/45 |
| `db_path` | `sony/pdx234/vendor/lib/rfsa/adsp` on 45/45 |
| distinct filenames / sizes / md5 / (size,md5) pairs | 45 / 30 / 30 / **30 (bijection)** |

The family is 49.0775 % of the device's 470,583,271-B slice `[F]`.
`interface_documented=n`, blank `isa_identified`, `blob_subfamily` and
`sha256_if_listed` here; `db_type=MODEM` is a corpus column, not a payload
classification `[I]`/`[N]`.

| prefix | rows | bytes | md5 |
|---|---:|---:|---:|
| `bm3a68v08s11n*` | 14 | 180,228,960 | 14 |
| `bm3a73v08s11n*` | 31 | 50,721,496 | 16 |

Indices span `n02`–`n53` with gaps at `n05`, `n10`, `n11` and `n31`–`n34`
`[F]`. The 14+31 split, the four prefix-digit naming law and the
size↔md5 bijection are **identical** to `Xperia_5_V` (#1969) `[F]`/`[S, via
prior]`.

## 2. The 16-file duplicate cluster `[F]`/`[S, via prior]`

Sixteen filenames share md5 `76063352ea0be968726175c5f7e99723` at 941,472 B:
`bm3a73v08s11n07.bin` and `bm3a73v08s11n13.bin` through
`bm3a73v08s11n27.bin` (15 consecutive indices n13–n27) `[F]`. The intervening
n08–n12 files have distinct md5s, so the run is not contiguous from n07
`[F]`/`[S, via prior]`. This reduces 45 filenames to 30 distinct payloads — a
15-row duplicate inflation (33.3 % of rows) `[I]`. The cluster md5 occurs on
**8 devices**: this device, `Xperia_5_V`, `Edge_40_Pro`, `Mi_13`, `Mi_13_Pro`,
`OnePlus_11_5G`, `OnePlus_12R` and `Poco_F6_PRo` `[F]`; #1969 recorded the same
7 peers `[S, via prior]`. The `bm3a68` leaf `788337f7…` (18,229,016 B,
`bm3a68v08s11n29.bin`) is shared only with `Xperia_5_V` `[F]`.

## 3. All 45 rows are identical to `Xperia_5_V` `[F]`/`[S, via prior]`

`Xperia_5_V` carries the same 45 `adsp` filenames, the same 45 md5s, the same
30 sizes and the same total bytes `[F]`; #1969 documented that census from the
other side `[S, via prior]`. So ADSP here is **45/45 byte-identical**, unlike
the sibling pair's `boot` and `wifi` families `[I]`; it is the deepest Sony
ADSP sharing seen in this batch, far larger than the 6-file `bm2n` fleet on
pdx225/pdx235 (#1906, #1924) or the 0-row extraction gaps on pdx203/pdx215
and pdx206 (#1933) `[F]`/`[S, via prior]`.

## 4. Public manifests confirm the file set but add no byte evidence `[S, external]`/`[I]`

`XperiaLabs/device_sony_pdx234/proprietary-files.txt` @ HEAD (96,006 B, 2,490
lines) lists **14** `bm3a68` entries and **31** `bm3a73` entries — exactly the
45 corpus names — plus 81 `vendor/lib/rfsa/adsp/` lines in total `[S, external]`.
`pa-sony-sm8550/vendor_sony_pdx234/pdx234-vendor.mk` @ HEAD (127,613 B, 1,825
lines) lists the same 14+31 names and 0 `rfsa/adsp` lines (it uses a `vendor_firmware_*` variable instead) `[S, external]`.

Neither manifest provides sizes or md5s, so byte identity between the manifest
files and the corpus rows is `[U]`. The 45 captured rows are therefore a
**complete path-level capture** of the `bm3a*` set named by both manifests
`[I]`, but the container layout, ELF/ISA claims, signature rules and load
interfaces remain unproven `[N]`/`[U]` — no `bm3a` payload was fetched.

## 5. Honest negatives `[F]`/`[N]`/`[U]`

- **0/45** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer ADSP hardware or codec
  capability `[U]`. The `pa-sony-sm8550` repo name suggests a different
  platform but is not used as evidence `[U]`.
- No container parse, MDT hash-segment decode, signature check, ISA measurement
  or disassembly was performed `[N]`/`[U]`; `MODEM` is a corpus label `[I]`.
- `blob_subfamily`/`sha256_if_listed` are blank on all 45 rows `[F]`.

## 6. Status

`adsp` on Xperia_1_V is **present as 45 rows / 230,950,456 B / 30 payloads**:
14 `bm3a68` files, 31 `bm3a73` files, with a 16-filename byte-identical
cluster. Every filename and md5 matches `Xperia_5_V`, and both public pdx234
manifests name the same 45 files. Deliverable is the device-level census and
manifest corroboration; byte-level and hardware claims remain `[U]`.
