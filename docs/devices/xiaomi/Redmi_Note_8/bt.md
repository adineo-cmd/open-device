# xiaomi Redmi_Note_8 — `bt` family: verified absent (0 rows), BT captured under `wifi`

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1890](https://github.com/adineo-cmd/open-device/issues/1890).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_8/bt.md` (#1863),
`Redmi_4A/bt.md` (#1854, BT captured under `wifi` as `cpp_firmware`),
`Redmi_Note_7_Pro/bt.md` (#1881), `Redmi_Note_8/adsp.md` (#1888, this device's
28-row slice) and `research/laptop/wifi-cpp-firmware-family.md` (ginkgo is a
member) are cited and reused, not rebuilt. Gate 0: comment 7255407002 — 5 exact
GitHub code-search queries, decision **PARTIAL**; one zero count, the rest
porting docs/MIUI noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 28**
`[F]`. The 28 rows total **143,544,144 B** and partition as `boot` 4 · `wifi` 12 ·
`gpu` 5 · `modem` 1 · `other` 6 `[F]`.

A filename scan found **0** matches for `bt`, `bluetooth`, `btrtl`, `qca` or
`rome` `[F]`. No `db_type=BLUETOOTH` row appears; the only connectivity tag is
`WIFI_GPS_BLUETOOTH` on the 12 `wifi` rows (`WIFI_GPS_BLUETOOTH` 12 · `UNKNOWN`
5 · `ELF64` 4 · `GPU` 3 · `BOOT` 2 · `DTB` 1 · `AVB` 1) `[F]`.

## 2. The capture-scope substitute `[F, via prior]`/`[I]`

All 12 `wifi` rows are `cpp_firmware_v1_*.fw` files (16,128 or 16,384 B,
196,352 B total) at `xiaomi/ginkgo/vendor/firmware`, tagged
`WIFI_GPS_BLUETOOTH` `[F]`. `research/laptop/wifi-cpp-firmware-family.md`
documents the 9-device set that includes `ginkgo`, and `Redmi_4A/bt.md` (#1854)
already classified this family as the combined WiFi/GPS/Bluetooth capture for
its members `[S, via prior]`. So this device's Bluetooth firmware is captured
under `wifi`, and **no standalone `bluetooth.img` or QCA TLV/NVRAM pair exists**
in the corpus `[F]`/`[I]`. Byte-level decode of the CPP family is out of scope
here `[I]`.

## 3. Local payload check `[F]`/`[I]` and honest negatives `[N]`/`[U]`

- 1/28 rows have a local md5 match — `a630_gmu.bin` (32,768 B) in the
  `enchilada` tree — but it is GPU microcode, not BT; it does not alter the
  verdict `[F]`/`[I]`, #1888. 27/28 rows have no local match `[F]`.
- 0/28 is a **census fact**, not a claim about on-device Bluetooth hardware
  `[N]`/`[I]`; the inventory `soc` cell is blank `[F]`, so no silicon argument
  is available `[U]`.
- No container, ISA or signature claim is made for any row `[U]`; no bytes were
  fetched or committed.

## 4. Status

`bt` on Redmi_Note_8 is **verifiably absent** as a standalone family in the
28-row census slice: Bluetooth firmware is captured via the 12
`WIFI_GPS_BLUETOOTH`-tagged `cpp_firmware` rows under `wifi`. Deliverable is the
device-level census-absence verdict; no hardware claim is made.
