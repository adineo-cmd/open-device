# sony Xperia_1_II (pdx215-labelled row) — `wifi` family (1 row / 19,348 B, a sibling-shared `regdb.bin` regulatory DB and `WIFI_BLUETOOTH` false positive)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1941](https://github.com/adineo-cmd/open-device/issues/1941).

Gate −1: extends device work; `research/fleet/wifi-family-spec.md`
(`regdb.bin` is a separate wireless-regdb container), `Xperia_1_II/bt.md`
(#1935, this exact row as the `WIFI_BLUETOOTH` false positive),
`Xperia_10_V/wifi.md` (#1932), `Xperia_10_IV/wifi.md` (#1914),
`Xperia_10_V/bt.md` (#1926) and `Xperia_1_II/tz.md` (#1940, the sibling pair)
are cited and reused, not rebuilt. Gate 0: comment 7273337354 — 4 exact GitHub
code-search queries, **PARTIAL**: 0 / 7 / 0 / 635 hits; public device/vendor
trees and kernel configs only, no regdb decoder or payload source.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; two public pdx215 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 1 row `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `regdb.bin` | 19,348 | `088534d8a52bba1ba642cb8391f36c3c` | `WIFI_BLUETOOTH` | `sony/pdx215/vendor/etc/wifi` | **2** (`Xperia_1_II`, `Xperia_5_II`) |

The row is 0.0085 % of this device's 226,929,812-B slice `[F]`. `regdb.bin` is
a **wireless regulatory database**, not Bluetooth firmware `[S, via prior]`.
Its `WIFI_BLUETOOTH` tag is the same corpus false positive #1935 documented on
this device, #1926 on pdx235 and #1908 on pdx225 `[F, via prior]`. The tag is a
shape guess, not a functional classification `[I]`.

Fleet-wide `regdb.bin` has 92 rows / 61 devices / 32 md5s, with 19,348 B
accounting for 29 rows `[F]`. This md5 occurs only on this device and
`Xperia_5_II` (pdx206) `[F]` — the same sibling pair whose 26-row identity is
established in #1940 `[S, via prior]`. It is a **different build** from the
SM6375 twins' `8c85d486…` regdb (#1932, #1926) `[F]`.

## 2. The two pdx215 manifests disagree on the wifi directory `[S, external]`/`[I]`

| public file @ HEAD | lines | `etc/wifi` lines | `regdb.bin` | `bdwlan` | `aoa_cldb` |
|---|---:|---:|---:|---:|---:|
| `XperiaLabs/device_sony_pdx215-clo` `proprietary-files.txt` (116,112 B) | 2,867 | **12** | **1** | 3 (`.e47`, `.e48`, `.elf`) | 2 |
| `TheMuppets/proprietary_vendor_sony_pdx215` `pdx215-vendor.mk` (117,311 B) | 841 | **4** | **0** | 3 (`.e47`, `.e48`, `.elf`) | 0 |

So the device-tree manifest lists `regdb.bin`, the two `aoa_cldb_*` board-data
files and configuration entries, while the vendor `.mk` lists only the three
`bdwlan.e47`/`.e48`/`.elf` files and `wifi_txpower.conf` `[S, external]`. The
corpus captures **1 of 12** files in the richer manifest: `regdb.bin` only
`[I]`. The manifest's `bdwlan.e47/.e48/.elf` files are a different naming
family from the corpus's fleet-wide `bdwlan.bin` (which this device does not
carry) `[F]`/`[S, external]`; neither manifest gives sizes or md5s, so no
byte identity claim is made `[U]`.

The `aoa_cldb_falcon.bin`/`aoa_cldb_swl14.bin` names exist fleet-wide (17 rows
each) `[F]`, so their absence from the corpus here and from the vendor `.mk`
is a capture/manifest difference, not a corpus-wide blind spot `[I]`.

## 3. Contrast with the SM6375 twins `[F]`/`[S, via prior]`

`Xperia_10_V` has 2 wifi rows (26,328-B device-unique `bdwlan.bin` + the
twin-shared `8c85d486…` `regdb.bin`) and `Xperia_10_IV` has 3 (two equal-md5
`bdwlan` aliases + the same regdb) `[F, via prior]`. This device has **only**
the regdb row, with a different md5 shared with `Xperia_5_II` `[F]`. So the
Sony wifi captures split by generation: pdx225/pdx235 retain board data plus a
shared regdb, while the pdx203/pdx206-labelled pair retains only the regdb
`[I]`. No hardware or band claim is made `[U]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/1** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- No `regdb` country-table read, `bdwlan` container parse, signature check or
  ISA measurement was performed `[N]`/`[U]`; the `WIFI_BLUETOOTH` tag is a
  corpus column, not a header read `[I]`.
- `device-inventory.csv` lists `Xperia_1_II` twice (`pdx203` SM8250, `pdx215`
  blank `soc`) `[F]`; the codename is contested by #1934/#1937 and no Wi-Fi
  hardware claim is made `[U]`.

## 5. Status

`wifi` on Xperia_1_II is **present as 1 row / 19,348 B**: a `regdb.bin` shared
only with `Xperia_5_II`, and the device's sole `WIFI_BLUETOOTH` row is a
wireless-regdb false positive rather than BT firmware. The richer public
pdx215 manifest lists 12 wifi-directory files of which one is captured; the
vendor `.mk` lists only four files and no regdb. Deliverable is the
filing-level census; container and hardware claims remain `[U]`.
