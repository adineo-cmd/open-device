# sony Xperia_10_V (pdx235) — `bt` family: verified absent (0 rows), single connectivity tag is a regulatory DB

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1926](https://github.com/adineo-cmd/open-device/issues/1926).

Gate −1: extends device work; `docs/devices/sony/Xperia_10_IV/bt.md` (#1908,
same twin-shape absence and `regdb.bin` false positive), `Xperia_10_Plus/bt.md`
(#1917, connectivity-tag defects), `research/fleet/wifi-family-spec.md`
(`regdb.bin` is a wireless-regdb container), `research/fleet/qca-bt-format.md`
and `research/laptop/qualcomm-qca-bt-fleet.md` are cited and reused, not
rebuilt. Gate 0: comment 7269593936 — 4 exact GitHub code-search queries,
**PARTIAL**: vendor manifests/docs only, no payload-level BT decoder; the count
figures in that comment were corrected in place (29 / 7 / 1 / 1) after measuring
the tool output.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; public `pdx235-vendor.mk`; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 20** `[F]`.
The 20 rows total **135,826,337 B** and partition as `adsp` 6 · `other` 5 ·
`boot` 3 · `gpu` 3 · `wifi` 2 · `modem` 1 `[F]`. No filename contains `bt`,
`bluetooth`, `btfw`, `bthdr`, `qca` or `rome`, and no plain `BLUETOOTH`
`db_type` row exists `[F]`.

The device's **single** `WIFI_BLUETOOTH`-tagged row is `regdb.bin` (19,348 B,
`WIFI` family, `sony/pdx235/vendor/etc/wifi`) — a **wireless regulatory
database**, not BT firmware `[F]`/`[S, via prior]`. The same md5
(`8c85d4869e2d6ca638efb91a64bd7a42`) occurs only on this device and
`Xperia_10_IV` `[F]`, where #1908 already identified the identical false
positive `[S, via prior]`. The tag is a shape guess, not a functional
classification `[I]`.

## 2. Vendor-manifest negative `[S, external]`

`blackshibe/android_vendor_sony_pdx235` `pdx235-vendor.mk` @ HEAD (122,629 B)
has **15** lines whose path/token contains Bluetooth-ish text `[S, external]`:

- five `*Bluetooth_cal.acdb` audio-calibration files (`MTP`, `QRD`, SKU
  variants, `Sony_zambezi_Bluetooth_cal.acdb`);
- one `android.hardware.bluetooth@1.0-service-qti.rc`;
- nine HAL/library support tokens (`android.hardware.bluetooth@1.0-impl-qti`,
  `vendor.qti.hardware.bluetooth_audio@2.0/2.1-impl`,
  `vendor.qti.hardware.bluetooth_sar@1.1-impl`, two
  `libbluetooth_audio_session_qti*.so`, `vendor.qti.hardware.bluetooth_sar@1.0`,
  `@1.1`, and the `android.hardware.bluetooth@1.0-service-qti` binary).

**Zero** entries match `btfw`, `bthdr`, `bt_dl`, `bt_cfg`, `bt.radio` or
`bluetooth.img` `[S, external]`. As on `Xperia_10_IV` (#1908), the vendor drop
has Bluetooth stack support but no BT firmware payload; the corpus absence is
not just an extraction gap at this manifest level `[I]`. No BT TLV, NVRAM, HCI
or patch-grammar claim is applied: `qca-bt-format.md` has nothing to operate on
here `[N]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/20** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present in this workspace
  now `[F]`/`[N]`. No bytes were fetched.
- The inventory `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer on-device Bluetooth hardware
  `[U]`/`[N]`.
- No container, ELF, hash-table, signature or ISA claim is made for any row
  `[N]`/`[U]`; no claim is made about why neither the corpus nor the vendor
  list reaches BT firmware `[U]`.

## 4. Status

`bt` on Xperia_10_V is **verifiably absent** from the 20-row census slice. The
single `WIFI_BLUETOOTH` row is the same twin-shared regulatory DB identified in
#1908, a full public vendor manifest lists only Bluetooth support software, and
no payload was captured. Deliverable is the device-level census-absence verdict;
no hardware claim is made.
