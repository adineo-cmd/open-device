# sony Xperia_1_V (pdx234) — `wifi` family (1 row / 24,278 B, a sibling-shared regulatory DB and `WIFI_BLUETOOTH` false positive)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1950](https://github.com/adineo-cmd/open-device/issues/1950).

Gate −1: extends device work; `research/fleet/wifi-family-spec.md`
(`regdb.bin` is a separate wireless-regdb container), `Xperia_1_V/bt.md`
(#1944, this exact row as the `WIFI_BLUETOOTH` false positive),
`Xperia_1_II/wifi.md` (#1941), `Xperia_10_V/wifi.md` (#1932),
`research/fleet/other-touch.md` and `Xperia_1_V/adsp.md` (#1942, this device's
69-row identity) are cited and reused, not rebuilt. Gate 0: comment 7275403465
— 4 exact GitHub code-search queries, **PARTIAL**: 0 / 10 / 0 / 436 hits;
public device/vendor trees and kernel configs only, no regdb decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; two public pdx234 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 1 row `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `regdb.bin` | 24,278 | `3a7d9c0fb0d9a4cf7cc610f976990c7f` | `WIFI_BLUETOOTH` | `sony/pdx234/vendor/etc/wifi` | **2** (`Xperia_1_V`, `Xperia_5_V`) |

The row is 0.0052 % of this device's 470,583,271-B slice `[F]`. `regdb.bin` is
a **wireless regulatory database**, not Bluetooth firmware `[S, via prior]`.
Its `WIFI_BLUETOOTH` tag is the documented corpus false positive — #1944 on
this exact row, #1935 (`Xperia_1_II`), #1926 (pdx235), #1908 (pdx225) `[F, via
prior]`. The tag is a shape guess, not a functional classification `[I]`.

Fleet-wide `regdb.bin` has 92 rows / 61 devices / 32 md5s, with 24,278 B
accounting for 63 rows `[F]`. This md5 occurs only on this device and
`Xperia_5_V` (pdx235) `[F]`, whereas #1941's pdx215-labelled pair shares a
different 19,348-B build and the SM6375 pdx225/pdx235 generation shares
`8c85d486…` `[F, via prior]`. So three Sony capture groups carry three
different regulatory builds paired by sibling `[I]`; no band or country claim
is made `[U]`.

## 2. Both public pdx234 manifests list the wifi directory `[S, external]`/`[I]`

| public file @ HEAD | lines | `etc/wifi` lines | `regdb.bin` | `bdwlan` | `aoa_cldb` |
|---|---:|---:|---:|---:|---:|
| `XperiaLabs/device_sony_pdx234` `proprietary-files.txt` (96,006 B) | 2,490 | **11** | **1** | 3 (`.e17`, `.e30`, `.e31`) | 0 |
| `pa-sony-sm8550/vendor_sony_pdx234` `pdx234-vendor.mk` (127,613 B) | 1,825 | **9** | **1** | 3 (`.e17`, `.e30`, `.e31`) | 0 |

Both public manifests list `regdb.bin` and the three `bdwlan.e17/.e30/.e31`
board files, plus config entries (`icm.conf`, `WCNSS_qcom_cfg.ini`,
`vendor_cmd.xml`, supplicant overlays, `wifi_txpower.conf`) `[S, external]`.
Unlike pdx215 (#1941), the manifests **agree** here: both include regdb and
both omit `aoa_cldb` `[F]`/`[I]`. The corpus captures **1 of 11** files in the
richer manifest: `regdb.bin` only `[I]`. The manifest's `bdwlan.eNN` files are a
different naming family from pdx215's `.e47/.e48/.elf` and from the fleet-wide
`bdwlan.bin`; neither manifest gives sizes or md5s, so no byte identity claim
is made `[F]`/`[S, external]`/`[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/1** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- No `regdb` country-table parse, `bdwlan` container parse, signature check or
  ISA measurement was performed `[N]`/`[U]`; `WIFI_BLUETOOTH` is a corpus
  column, not a header read `[I]`.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer Wi-Fi hardware or band support
  `[U]`.

## 4. Status

`wifi` on Xperia_1_V is **present as 1 row / 24,278 B**: a `regdb.bin` shared
only with `Xperia_5_V`, and the device's sole `WIFI_BLUETOOTH` row is a
wireless-regdb false positive rather than BT firmware. Both public pdx234
manifests list the regdb and three board files; the corpus captures only the
regdb. Deliverable is the filing-level census; container and hardware claims
remain `[U]`.
