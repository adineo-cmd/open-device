# sony Xperia_10_IV (pdx225) — `bt` family: verified absent (0 rows), single connectivity tag is a regulatory DB

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1908](https://github.com/adineo-cmd/open-device/issues/1908).

Gate −1: extends device work; `Xperia_10/bt.md` (#1899, both connectivity tags
false positives), `Xperia_10_IV/adsp.md` (#1906), `boot.md` (#1907),
`research/fleet/qca-bt-format.md`, `research/laptop/qualcomm-qca-bt-fleet.md`
and `research/fleet/wifi-family-spec.md` are cited and reused, not rebuilt.
Gate 0: comment 7258168329 — 5 exact GitHub code-search queries, decision
**PARTIAL**; two zero counts plus a public vendor-manifest fetch `[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 23** `[F]`.
The 23 rows total **135,973,079 B** and partition as `other` 7 · `adsp` 6 ·
`boot` 3 · `wifi` 3 · `gpu` 3 · `modem` 1 `[F]`. No filename contains `bt`,
`bluetooth`, `btfw`, `bthdr`, `qca` or `rome`, and no `BLUETOOTH` `db_type` row
exists `[F]`.

The device's **single** `WIFI_BLUETOOTH`-tagged row is `regdb.bin` (19,348 B,
`WIFI` family, `sony/pdx225/vendor/etc/wifi`) — a **wireless regulatory
database**, not BT firmware `[F]`/`[S, via prior]`. This is a narrower tag
defect than `Xperia_10`'s eight `WIFI_BLUETOOTH` GPU rows (#1899), but the same
lesson: the tag is a filename/shape guess, not a functional classification
`[I]`.

## 2. Only 11/23 rows have local payloads; none is BT `[F]`

Unlike the shallow `Xperia_10` slice (0/28 local matches), **11 of this
device's 23 rows have byte-identical local payloads** by md5 in `data-fetch/`
`[F]`: all six `bm2n` ADSP rows (from the `larry` tree, #1906), two `other`
rows (`evass.mdt`, `unified_ksqs.bin`), and three `gpu` rows, including
`sequence_manifest.bin` and `a630_sqe.fw` `[F]`. None of the 11 is filed `bt`
or carries a BT-shaped filename `[F]`. So a deeper local capture for this
device still yields no BT payload `[I]` — the absence is not merely a
shallow-extract artefact.

## 3. Vendor-manifest negative `[S, external]`

`XperiaLabs/vendor_sony_pdx225` `pdx225-vendor.mk` @ `main` (270,175 B, 2,027
lines) lists 25 lines whose path contains Bluetooth-ish tokens `[S, external]`,
but they are all **support software**:

- `vendor/bin/hw/android.hardware.bluetooth@1.0-service-qti` and its `.rc`;
- four `hw/vendor.qti.hardware.bluetooth_*` HAL `.so`s plus the 1.0 impl;
- four `btconfigstore@1.0/2.0-impl.so` files (32/64-bit);
- two `libbluetooth_audio_session_qti*.so` files;
- six `*Bluetooth_cal.acdb` audio-calibration files.

**Zero** entries match `btfw`, `bthdr`, `bt_dl`, `bt_cfg`, `bt.radio` or
`bluetooth.img` `[S, external]`. The manifest corroborates the corpus absence:
the vendor drop has Bluetooth stack support but no BT firmware payload `[I]`.
This mirrors the `kirin` vendor manifests for `cdsp` (#1900) and `modem`
(#1902), where only userspace support libraries appeared `[S, via prior]`.

No BT TLV, NVRAM, HCI or patch-grammar claim is applied: `qca-bt-format.md` has
nothing to operate on here `[N]`.

## 4. Local payload check and honest negatives `[N]`/`[U]`

- 11/23 local md5 matches are recorded in §2 as a positive fact; **0 of them**
  is a BT row `[F]`.
- The inventory `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`)
  `[F]` is not used to infer on-device Bluetooth hardware `[U]`/`[N]`.
- No container, ELF, hash-table, signature or ISA claim is made for any row
  `[N]`/`[U]`; no claim is made about why neither the corpus nor the vendor
  list reaches BT firmware `[U]`.
- No bytes were fetched or committed.

## 5. Status

`bt` on Xperia_10_IV is **verifiably absent** from the 23-row census slice. Its
one `WIFI_BLUETOOTH` row is a regulatory DB, its 11 local payload matches
contain no BT file, and a public vendor manifest lists only Bluetooth support
software with no firmware payload. Deliverable is the device-level
census-absence verdict; no hardware claim is made.
