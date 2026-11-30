# sony Xperia_5_II (pdx206) — `wifi` family (1 row / 19,348 B, a sibling-shared regulatory DB and `WIFI_BLUETOOTH` false positive)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1959](https://github.com/adineo-cmd/open-device/issues/1959).

Gate −1: extends device work; `research/fleet/wifi-family-spec.md`
(`regdb.bin` is a separate wireless-regdb container), `Xperia_5_II/bt.md`
(#1953, this exact row as the `WIFI_BLUETOOTH` false positive),
`Xperia_1_II/wifi.md` (#1941, the same md5 on the pdx215-labelled sibling),
`Xperia_10_V/wifi.md` (#1932), `Xperia_5_II/adsp.md` (#1951) and
`research/fleet/other-touch.md` are cited and reused, not rebuilt. Gate 0:
comment 7277602337 — 4 exact GitHub code-search queries, **PARTIAL**: 0 / 16
/ 0 / 765 hits; public device/vendor trees, wiki pages and kernel configs
only, no regdb decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; three public pdx206 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 1 row `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `regdb.bin` | 19,348 | `088534d8a52bba1ba642cb8391f36c3c` | `WIFI_BLUETOOTH` | `sony/pdx206/vendor/etc/wifi` | **2** (`Xperia_1_II`, `Xperia_5_II`) |

The row is 0.0085 % of this device's 226,947,936-B slice `[F]`. `regdb.bin`
is a **wireless regulatory database**, not Bluetooth firmware `[S, via prior]`.
Its `WIFI_BLUETOOTH` tag is the documented corpus false positive — #1953 on
this exact row, #1941 on the sibling's identical row and #1926/#1908 on other
Sony devices `[F, via prior]`. The tag is a shape guess, not a functional
classification `[I]`.

Fleet-wide `regdb.bin` has 92 rows / 61 devices / 32 md5s, with 19,348 B
accounting for 29 rows `[F]`. This md5 occurs only on this device and the
pdx215-labelled `Xperia_1_II` `[F]` — the same sibling pair whose 26-row
identity is established in #1940 `[S, via prior]`. It is a **different build**
from the SM6375 twins' `8c85d486…` regdb (#1932/#1926) and the pdx234 pair's
24,278-B `3a7d9c0f…` (#1950) `[F, via prior]`. Four Sony capture groups now
carry four distinct regulatory builds paired by sibling `[I]`; no band or
country claim is made `[U]`.

## 2. Three public manifests: regdb appears only in the fullest drop `[S, external]`/`[I]`

| public file @ HEAD | lines | `etc/wifi` lines | `regdb.bin` | `bdwlan` | `aoa_cldb` |
|---|---:|---:|---:|---:|---:|
| `XperiaLabs/device_sony_pdx206` `proprietary-files.txt` (31,306 B) | 700 | **4** | **0** | 3 (`.e16`, `.e17`, `.elf`) | 0 |
| `TheMuppets/proprietary_vendor_sony_pdx206` `pdx206-vendor.mk` (99,768 B) | 689 | **4** | **0** | 3 (`.e16`, `.e17`, `.elf`) | 0 |
| `danhancach/vendor_sony_pdx206` `pdx206-vendor.mk` (314,307 B) | 2,285 | **9** | **1** | 3 (`.e16`, `.e17`, `.elf`) | 0 |

Only the third-party `.mk` lists `regdb.bin` (plus config entries `icm.conf`,
`WCNSS_qcom_cfg.ini`, supplicant overlays); the two short public manifests
list three `bdwlan.e16/.e17/.elf` files and `wifi_txpower.conf` `[S, external]`.
This is the same regdb omission seen in #1953's BT search and repeats the
three-way completeness split seen for `adsp`, `cdsp`, `gpu` and `other` on this
device (#1951/#1954/#1955/#1957) `[S, via prior]`/`[I]`: manifest absence is
not hardware absence `[U]`.

The corpus captures **1 of 9** files in the richer manifest: `regdb.bin` only
`[I]`. The `bdwlan.e16/.e17/.elf` names differ from the pdx234 pair's
`.e17/.e30/.e31` (#1950) and pdx215's `.e47/.e48/.elf` (#1941); neither
manifest gives sizes or md5s, so no byte identity claim is made `[F]`/`[S,
external]`/`[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/1** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- No `regdb` country-table parse, `bdwlan` container parse, signature check or
  ISA measurement was performed `[N]`/`[U]`; `WIFI_BLUETOOTH` is a corpus
  column, not a header read `[I]`.
- `soc=Qualcomm SM8250 Snapdragon 865` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer Wi-Fi hardware or band support
  `[U]`.

## 4. Status

`wifi` on Xperia_5_II is **present as 1 row / 19,348 B**: a `regdb.bin` shared
only with the pdx215-labelled `Xperia_1_II`, and the device's sole
`WIFI_BLUETOOTH` row is a wireless-regdb false positive rather than BT
firmware. Only the fullest public pdx206 manifest lists the regdb and three
board files; the corpus captures the regdb alone. Deliverable is the
filing-level census; container and hardware claims remain `[U]`.
