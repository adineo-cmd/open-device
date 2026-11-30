# sony Xperia_1_II (pdx215) — `bt` family: verified absent (0 rows), the sole connectivity tag is a sibling-shared regulatory DB

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1935](https://github.com/adineo-cmd/open-device/issues/1935).

Gate −1: extends device work; `Xperia_10_V/bt.md` (#1926, the same twin-shape
absence and `WIFI_BLUETOOTH` guard), `Xperia_10_IV/bt.md` (#1908, the original
`regdb` false positive), `Xperia_10_Plus/bt.md` (#1917, connectivity-tag
defects), `Xperia_1_II/adsp.md` (#1933, this device's 26-row census),
`Xperia_1_II/tz.md` (#1940, the `Xperia_5_II` sibling control),
`research/fleet/wifi-family-spec.md`, `research/fleet/qca-bt-format.md` and
`research/laptop/qualcomm-qca-bt-fleet.md` are cited and reused, not rebuilt.
Gate 0: comment 7271921710 — 4 exact GitHub code-search queries, **PARTIAL**:
1 / 3 / 92 / 58 hits; unrelated APKBUILD, gadget pages, kernel defconfigs and
vendor/wiki manifests only, no BT payload or decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; two public pdx215 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 26** `[F]`.
The 26 rows total **226,929,812 B** and partition as `other` 12 · `gpu` 7 ·
`boot` 4 · `wifi` 1 · `modem` 1 · `tz` 1 `[F]`. No filename contains `bt`,
`bluetooth`, `btfw`, `bthdr`, `qca` or `rome`, and no plain `BLUETOOTH`
`db_type` row exists `[F]`. Across all Sony devices in the corpus, **no device**
has any `bt`-family row `[F]` — this zero is cohort-wide, not device-specific.

The device's **single** `WIFI_BLUETOOTH`-tagged row is `regdb.bin` (19,348 B,
`wifi` family, `sony/pdx215/vendor/etc/wifi`, md5 `088534d8…`) `[F]`. It is a
**wireless regulatory database**, not BT firmware `[F]`/`[S, via prior]`; #1926
and #1908 made the same classification on the SM6375 twins. Its md5 occurs only
on this device and the `Xperia_5_II` (pdx206) sibling `[F]`, and #1940 already
established the 26-row / 25-shared-filename identity of that pair `[S, via
prior]`. So unlike the twins' `8c85d486…` regdb, this one is a sibling-only
build `[F]`/`[I]`. The tag is a shape guess, not a functional classification
`[I]`.

## 2. Both public pdx215 manifests lack BT firmware `[S, external]`

| public file @ HEAD | lines | `bluetooth` matches | `btfw`/`bthdr`/`bt_dl`/`bt_cfg`/`bluetooth.img` |
|---|---:|---:|---:|
| `XperiaLabs/device_sony_pdx215-clo` `proprietary-files.txt` (116,112 B) | 2,867 | 33 | **0 / 0 / 0 / 0 / 0** |
| `TheMuppets/proprietary_vendor_sony_pdx215` `pdx215-vendor.mk` (117,311 B) | 841 | 1 | **0 / 0 / 0 / 0 / 0** |

The 33 matches in the device tree are audio-calibration ACDB entries such as
`CDP/CDP_Bluetooth_cal.acdb`, `HDK/HDK_Bluetooth_cal.acdb` and
`Sony_sagami_Bluetooth_cal.acdb` `[S, external]`; the vendor `.mk` lists just
the last of those `[S, external]`. No firmware payload name appears in either
file `[S, external]`/`[N]`. That is the same manifest-level result as #1926:
Bluetooth stack/calibration support is present but no BT firmware is listed, so
the corpus absence is not explained by a simple omission from these two public
drops `[I]`/`[U]`. No BT TLV, NVRAM, HCI or patch-grammar claim is applied:
`qca-bt-format.md` has nothing to operate on here `[N]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/26** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc` is blank for the `pdx215` inventory row (a second `pdx203` row is
  labelled SM8250) `[F]`; the codename is contested by payload-backed prior art
  (#1934, #1940) `[S, via prior]`. No Bluetooth hardware claim is made `[U]`.
- No container, ELF, hash-table, signature or ISA claim was made for any row
  `[N]`/`[U]`; no claim about why neither the corpus nor the two manifests
  reaches BT firmware `[U]`.

## 4. Status

`bt` on Xperia_1_II is **verifiably absent** from the 26-row census slice, as it
is on every Sony device in this corpus. The single `WIFI_BLUETOOTH` row is a
sibling-shared 19,348-B wireless-regdb file, and both public pdx215 manifests
list only Bluetooth calibration/stack support with zero firmware payloads.
Deliverable is the device-level census-absence verdict; no hardware claim is
made.
