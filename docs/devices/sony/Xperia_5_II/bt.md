# sony Xperia_5_II (pdx206) — `bt` family: verified absent (0 rows), two public manifests omit even the regulatory DB

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1953](https://github.com/adineo-cmd/open-device/issues/1953).

Gate −1: extends device work; `Xperia_1_II/bt.md` (#1935), `Xperia_1_V/bt.md`
(#1944), `Xperia_10_V/bt.md` (#1926), `Xperia_1_II/wifi.md` (#1941, this exact
regdb md5), `Xperia_5_II/adsp.md` (#1951, this device's 26-row identity) and
`research/fleet/wifi-family-spec.md` are cited and reused, not rebuilt. Gate 0:
comment 7275873563 — 4 exact GitHub code-search queries, **PARTIAL**: 0 / 124
/ 2 / 16 hits; public device/vendor trees, wiki pages and unrelated HTML only,
no BT payload or decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; three public pdx206 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 26** `[F]`.
The 26 rows total **226,947,936 B** and partition as `other` 12 · `gpu` 7 ·
`boot` 4 · `wifi` 1 · `modem` 1 · `tz` 1 `[F]`. No filename contains `bt`,
`bluetooth`, `btfw` or `bthdr`, and no plain `BLUETOOTH` `db_type` exists `[F]`.
All Sony devices in the corpus have zero `bt` rows `[F]`/`[S, via prior]`.

The single `WIFI_BLUETOOTH`-tagged row is `regdb.bin` (19,348 B, `wifi` family,
`sony/pdx206/vendor/etc/wifi`, md5 `088534d8…`) `[F]`. It is a **wireless
regulatory database**, not BT firmware `[S, via prior]`; #1941 already
documented this exact md5 on this device and the pdx203-labelled sibling, while
#1935/#1926/#1908 classified the same tag on other Sony devices `[F, via
prior]`. The tag is a shape guess, not a functional classification `[I]`.

## 2. Public manifests: no BT firmware, and a three-way regdb split `[S, external]`/`[N]`

| public file @ HEAD | lines | BT-related lines | BT firmware | `regdb.bin` |
|---|---:|---:|---:|---:|
| `XperiaLabs/device_sony_pdx206` `proprietary-files.txt` (31,306 B) | 700 | 0 | 0 | **0** |
| `TheMuppets/proprietary_vendor_sony_pdx206` `pdx206-vendor.mk` (99,768 B) | 689 | 0 | 0 | **0** |
| `danhancach/vendor_sony_pdx206` `pdx206-vendor.mk` (314,307 B) | 2,285 | 21 | 0 | **1** |

The third-party manifest's 21 `bluetooth` matches are HAL/service support
(`android.hardware.bluetooth@1.0-service-qti`, its `.rc`, `.so`, audio
calibration `.acdb` files) — **0** `btfw`/`bthdr`/`bt_dl`/`bt_cfg`/
`bluetooth.img` entries in any manifest `[S, external]`/`[N]`. None of the
three gives sizes or md5s `[U]`.

The regdb split is sharper than on pdx215 (#1941), where the XperiaLabs
manifest listed regdb and the Muppets one did not: here **both** short public
manifests omit it and only the third-party one lists it `[F]`/`[I]`. So the
public-manifest coverage of a captured, sibling-shared file varies by drop,
and absence from a manifest is not evidence of absence from the shipped image
`[I]`/`[U]`. No BT TLV/NVRAM/HCI claim is applied: `qca-bt-format.md` has
nothing to operate on `[N]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/26** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM8250 Snapdragon 865` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer Bluetooth hardware `[U]`.
- No container, ELF, hash-table, signature or ISA claim was made for any row
  `[N]`/`[U]`; no claim about why neither corpus nor manifests reach BT
  firmware `[U]`.

## 4. Status

`bt` on Xperia_5_II is **verifiably absent** from the 26-row census slice, as it
is on every Sony device in this corpus. The single `WIFI_BLUETOOTH` row is the
19,348-B `088534d8…` wireless-regdb file shared with the pdx203-labelled
sibling. None of three public pdx206 manifests lists BT firmware; two omit even
the regdb. Deliverable is the device-level census-absence verdict; no hardware
claim is made.
