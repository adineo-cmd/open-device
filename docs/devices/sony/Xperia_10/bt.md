# sony Xperia_10 — `bt` family: verified absent (0 rows), both connectivity tags are false positives

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1899](https://github.com/adineo-cmd/open-device/issues/1899).

Gate −1: extends device work; `docs/devices/sony/Xperia_10/boot.md` (#1898, this
device's 28-row / 5-family slice), `adsp.md` (#1897, the `.mdt` guards),
`Redmi_Note_8/bt.md` (#1890, BT captured under `wifi`), `Redmi_4A/bt.md` (#1854),
`research/fleet/wifi-family-spec.md`, `research/fleet/qca-bt-format.md` and
`research/laptop/wifi-cpp-firmware-family.md` are cited and reused, not rebuilt.
Gate 0: comment 7256215278 — 5 exact GitHub code-search queries, decision
**PARTIAL**; one zero count, the rest dictionary/unrelated noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 28** `[F]`.
The 28 rows total **35,956,348 B** and partition as `wifi` 13 · `gpu` 9 ·
`other` 4 · `boot` 1 · `tz` 1 `[F]`. No filename contains `bt`, `bluetooth`,
`btrtl`, `qca` or `rome`, and no `BLUETOOTH` `db_type` row exists `[F]`.

## 2. Both connectivity tags are false positives `[F]`/`[I]`

This device is a clean case of tag-driven misreading, in **two** distinct ways:

| tag | rows | actual content |
|---|---:|---|
| `WIFI_BLUETOOTH` | **8** | all eight are `gpu` Adreno microcode (`a530_*.fw`, `a530v1_*.fw`, `a530v2_seq.fw2`, `a530v3_*.fw2`) `[F]` |
| `WIFI_GPS_BLUETOOTH` | **11** | all eleven are `cpp_firmware_v1_*.fw`, the MSM **camera** post-processing microcode of `research/laptop/wifi-cpp-firmware-family.md` `[F]`/`[S, via prior]` |

Neither tag carries a Bluetooth payload `[I]`. The `WIFI_BLUETOOTH`-on-`gpu`
pattern is fleet-rare: of **3,294** `WIFI_BLUETOOTH` rows fleet-wide, 3,243 are
`wifi`, 42 are `gpu` and 9 are `other` `[F]`. Those 42 `gpu` rows sit on only six
devices — this device and `Xperia_10_Plus`, `Xperia_XA2`, `Xperia_XA2_Plus`,
`Xperia_XA2_Ultra` at 8 rows each, plus `Poco_3S` at 2 `[F]`. The 9 `other` rows
are camera tuning `.bin` files on OnePlus/Pad_Pro devices `[F]`, so the tag has
no BT semantics anywhere it appears outside `wifi` `[I]`.

## 3. No BT capture substitute, unlike the Xiaomi siblings `[F]`/`[I]`

`Redmi_Note_8/bt.md` (#1890) and `Redmi_4A/bt.md` (#1854) could explain their
zero `bt` count by pointing at `cpp_firmware` rows as a combined capture `[S, via
prior]`. **That escape hatch is closed here**: the 11 `cpp_firmware` rows are
camera microcode by the family-identity correction, not a WiFi/GPS/BT bundle
`[S, via prior]`/`[I]`. The device's only genuine wireless artifacts are the
`bdwlan.bin`/`bdwlanb1.bin` pair (19,152 B each, `db_type=WIFI`,
`blob_subfamily=wpss`, `sony/kirin/vendor/etc/wifi`), which are **WLAN board
data**, not BT firmware `[F]`/`[S, via prior]`. So this device's `bt` absence is
a real census absence with **no** in-slice substitute `[I]`.

## 4. Local payload check and honest negatives `[N]`/`[U]`

- **0/28** rows have a byte-identical local payload by md5 in `data-fetch/`
  (only `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- The 0/28 count is a **census fact**, not a claim about on-device Bluetooth
  hardware `[N]`/`[I]`; the inventory `soc` cell is blank `[F]`, so no silicon
  argument is available `[U]`.
- No container, TLV, NVRAM, ISA or signature claim is made for any row
  `[N]`/`[U]`; no `qca-bt-format.md` grammar is applied because no BT file exists
  to apply it to `[N]`.
- No bytes were fetched or committed.

## 5. Status

`bt` on Xperia_10 is **verifiably absent** from the 28-row census slice. Both
connectivity `db_type` tags present on the device — 8 `WIFI_BLUETOOTH` GPU rows
and 11 `WIFI_GPS_BLUETOOTH` camera rows — are documented false positives, and
the device has no BT capture substitute. Deliverable is the device-level
census-absence verdict; no hardware claim is made.
