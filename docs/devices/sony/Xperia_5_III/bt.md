# sony Xperia_5_III (pdx214) — `bt` family: verified absent (0 rows), four public drops list Bluetooth support but no BT firmware

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1962](https://github.com/adineo-cmd/open-device/issues/1962).

Gate −1: extends device work; `Xperia_5_II/bt.md` (#1953, census absence and
regdb false positive), `Xperia_1_V/bt.md` (#1945), `Xperia_10_V/bt.md`
(#1926), `Xperia_1_II/wifi.md` (#1941, regdb build families),
`research/fleet/wifi-family-spec.md` and `Xperia_5_III/adsp.md` (#1960, this
device's 43-row identity) are cited and reused, not rebuilt. Gate 0: comment
7278321572 — 4 exact GitHub code-search queries, **PARTIAL**: 0 / 28 / 2 / 7
hits; public device/vendor trees, wiki pages, unrelated CSV/HTML and manifests
only, no BT payload or decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; four public pdx214 files; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 43** `[F]`.
The 43 rows total **137,685,863 B** and partition as `other` 22 · `gpu` 7 ·
`adsp` 6 · `boot` 3 · `wifi` 3 · `modem` 1 · `tz` 1 `[F]`. No filename contains
`bt`, `btfw` or `bthdr`, and no plain `BLUETOOTH` `db_type` exists `[F]`.
73 devices in the corpus have at least one `bt` row, but no Sony device does
`[F]`/`[S, via prior]`.

The only `WIFI_BLUETOOTH`-tagged row is `regdb.bin` (24,278 B, `wifi` family,
`sony/pdx214/vendor/etc/wifi`, md5 `234aa5f3f576db6196f81b756af93e68`) `[F]`.
It is a **wireless regulatory database**, not BT firmware `[S, via prior]`;
the same tag is a known false positive on #1953/#1945/#1926/#1908 `[F, via
prior]`. The md5 is **corpus-unique to this device**, making pdx214 the fifth
distinct Sony regdb build: 19,348-B `088534d8…` (pdx215/pdx206, #1941/#1951),
19,348-B `8c85d486…` (pdx225/pdx235, #1932), 24,278-B `3a7d9c0f…` (pdx234/
pdx237, #1950), and this 24,278-B `234aa5f3…` `[F]`/`[F, via prior]`. Size
alone is not identity — two 24,278-B groups differ in md5 `[I]`. No band,
country or BT-functional claim is made `[U]`.

## 2. Four public pdx214 drops: support software and regdb, no firmware `[S, external]`/`[N]`

| public file @ HEAD | lines | `bluetooth` | BT firmware tokens | `regdb` |
|---|---:|---:|---:|---:|
| `BYZYB/android_vendor_sony_pdx214` `pdx214-vendor.mk` | 2,486 | 21 | **0** | 2 |
| `faust93/android_device_sony_pdx214` `extract.log` | 2,894 | 29 | **0** | 1 |
| `TheMuppets/proprietary_vendor_sony_pdx214` `pdx214-vendor.mk` | 838 | 1 | **0** | 0 |
| `sonyxperiadev/device-sony-pdx214` `device.mk` | 93 | 1 | **0** | 0 |

The `bluetooth` lines are HAL/service support (`android.hardware.bluetooth@1.0-
service-qti`) and audio-calibration `.acdb` files (`CDP_Bluetooth_cal`,
`HDK_Bluetooth_cal`, `Sony_sagami_Bluetooth_cal`, etc.), **not** `btfw`,
`bthdr`, `bt_dl`, `bt_cfg` or `bluetooth.img` entries `[S, external]`/`[I]`.
All four have **0** BT-firmware tokens `[N]`. Only the two fuller drops list
`regdb.bin` (`vendor/etc/wifi/regdb.bin`); the two shorter ones omit it `[S,
external]`. This is the same regdb-omission split seen on pdx206 (#1953) and
the same support-only pattern as pdx215/pdx234/pdx235 (#1935/#1945/#1926)
`[S, via prior]`/`[I]`: public-manifest coverage varies by drop, so absence
from a manifest is not hardware absence `[U]`. No sizes or md5s are given in
any public file `[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/43** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM8350 Snapdragon 888` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer Bluetooth hardware `[U]`.
- No BT TLV/HCI/NVRAM format claim is applied: `research/fleet/qca-bt-format.md`
  has no matching payload to operate on `[N]`.
- No claim about why neither corpus nor manifests reach BT firmware `[U]`.

## 4. Status

`bt` on Xperia_5_III is **verifiably absent** from the 43-row census slice, as
it is on every Sony device in this corpus. The sole `WIFI_BLUETOOTH` row is a
device-unique 24,278-B `regdb.bin` — a wireless-regdb false positive and the
fifth distinct Sony regulatory build. Four public pdx214 drops list Bluetooth
HAL/acdb support and two list regdb, but none lists BT firmware. Deliverable is
the device-level census-absence verdict; no hardware claim is made.
