# sony Xperia_1_V (pdx234) — `bt` family: verified absent (0 rows), the sole connectivity tag is a sibling-shared 24,278-B regulatory DB

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1944](https://github.com/adineo-cmd/open-device/issues/1944).

Gate −1: extends device work; `Xperia_1_II/bt.md` (#1935),
`Xperia_10_V/bt.md` (#1926), `Xperia_10_IV/bt.md` (#1908),
`Xperia_1_V/adsp.md` (#1942, this device's 69-row identity),
`research/fleet/wifi-family-spec.md` and `research/fleet/qca-bt-format.md` are
cited and reused, not rebuilt. Gate 0: comment 7274043106 — 4 exact GitHub
code-search queries, **PARTIAL**: 0 / 64 / 6 / 10 hits; public device/vendor
trees and unrelated HTML/news pages, no BT payload or decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; two public pdx234 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 69** `[F]`.
The 69 rows total **470,583,271 B** and partition as `adsp` 45 · `other` 14 ·
`boot` 5 · `gpu` 4 · `wifi` 1 `[F]`. No filename contains `bt`, `bluetooth`,
`btfw`, `bthdr`, `qca` or `rome`, and no plain `BLUETOOTH` `db_type` exists
`[F]`. Across all Sony devices in the corpus, zero `bt`-family rows exist
`[F]`; #1935 recorded the same cohort-wide result `[S, via prior]`.

The device's **single** `WIFI_BLUETOOTH`-tagged row is `regdb.bin` (24,278 B,
`wifi` family, `sony/pdx234/vendor/etc/wifi`, md5 `3a7d9c0f…`) `[F]`. It is a
**wireless regulatory database**, not BT firmware `[S, via prior]`; #1935,
#1926 and #1908 made the same classification on other Sony devices. Its md5
occurs only on this device and `Xperia_5_V` (pdx235) `[F]`, so unlike the 26-row
pair's `088534d8…` regdb this is another sibling-only build `[I]`. The tag is
a shape guess, not a functional classification `[I]`.

## 2. Both public pdx234 manifests lack BT firmware `[S, external]`/`[N]`

| public file @ HEAD | lines | `bluetooth` matches | `btfw`/`bthdr`/`bt_dl`/`bt_cfg`/`bluetooth.img` |
|---|---:|---:|---:|
| `XperiaLabs/device_sony_pdx234` `proprietary-files.txt` (96,006 B) | 2,490 | 27 (incl. `# Bluetooth` header) | **0 / 0 / 0 / 0 / 0** |
| `pa-sony-sm8550/vendor_sony_pdx234` `pdx234-vendor.mk` (127,613 B) | 1,825 | 13 | **0 / 0 / 0 / 0 / 0** |

The matches are Bluetooth HAL/service support (`android.hardware.bluetooth@1.1-service-qti`,
its `.rc`, `@1.0/1.1-impl-qti.so`, `bluetooth_audio-impl-qti`) and audio
calibration — no firmware payload name in either file `[S, external]`/`[N]`.
That is the same manifest-level result as #1935 and #1926: Bluetooth stack
support without BT firmware, so the corpus absence is not explained by a simple
omission from these public drops `[I]`/`[U]`. No BT TLV, NVRAM, HCI or
patch-grammar claim is applied: `qca-bt-format.md` has nothing to operate on
`[N]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/69** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer Bluetooth hardware `[U]`.
- No container, ELF, hash-table, signature or ISA claim was made for any row
  `[N]`/`[U]`; no claim about why neither the corpus nor either manifest
  reaches BT firmware `[U]`.

## 4. Status

`bt` on Xperia_1_V is **verifiably absent** from the 69-row census slice, as it
is on every Sony device in this corpus. The single `WIFI_BLUETOOTH` row is a
sibling-shared 24,278-B wireless-regdb file, and both public pdx234 manifests
list Bluetooth support software with zero firmware payloads. Deliverable is the
device-level census-absence verdict; no hardware claim is made.
