# xiaomi Redmi_Note_7_Pro — `bt` family: verified absent (0 rows)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1881](https://github.com/adineo-cmd/open-device/issues/1881).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_Note_7_Pro/tz.md` (#1886,
this device's 10-row / 4-family slice), `boot.md` (#1880), `Redmi_8/bt.md` (#1863,
sibling boot-only absence), `Redmi_4A/bt.md` (#1854, BT captured under `wifi`),
`adsp.md` (#1879) and `research/laptop/qualcomm-qca-bt-fleet.md` are cited and
reused, not rebuilt. Gate 0: comment 7254873527 — 5 exact GitHub code-search
queries; hits are tracker/UBports/vendor/phone-list noise, no classified BT row;
decision **PARTIAL**.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 10**
`[F]`. The 10 rows total **142,697,259 B** and partition as `boot` 5 · `gpu` 3 ·
`modem` 1 · `other` 1, at `xiaomi/violet/radio` (5) and
`xiaomi/violet/vendor/firmware` (5) `[F]`.

A filename scan found **0** matches for `bt`, `bluetooth`, `btrtl`, `qca`, `rome`
or `cpp_firmware` `[F]`. No `db_type=BLUETOOTH` or `WIFI_GPS_BLUETOOTH` row
appears in the slice (`BOOT` 3 · `ELF64` 2 · `UNKNOWN` 2 · `DTB` 1 · `AVB` 1 ·
`GPU` 1) `[F]`. Unlike `Redmi_4A`, whose connectivity firmware is captured as
`WIFI_GPS_BLUETOOTH`-tagged `cpp_firmware_v1_*.fw` under `wifi` (#1854), this
slice has **no connectivity substitute of any kind** `[F, via prior]`/`[I]` —
as on its boot-only sibling `Redmi_8` (#1863).

This is a **census absence**, not a hardware claim `[I]`. `tz.md` (#1886) placed
this device at the middle node of a three-device depth control: five identical
boot filenames followed by disjoint slice-specific extras (GPU/modem/audio
here, ADSP on `Mi_10T_5G`), neither branch reaching connectivity or
secure-world files `[S, via prior]`/`[I]`.

## 2. Local payload absence and honest negatives `[N]`/`[U]`

- 1/10 rows have a local md5 match — `a630_sqe.fw` (32,136 B) in the
  `enchilada` tree — but it is GPU shader firmware, not BT; it does not alter
  the verdict `[F]`/`[I]`, `adsp.md` (#1879).
- 9/10 rows have no local md5 match `[F]`.
- No container, ISA or signature claim is made for any row `[U]`; the inventory
  `soc` cell is blank, so no silicon argument is available `[F]`/`[U]`.
- No bytes were fetched or committed.

## 3. Status

`bt` on Redmi_Note_7_Pro is **verifiably absent** from the 10-row census slice,
with no connectivity substitute and an honest 1/10 unrelated local match.
Deliverable is the device-level census-absence verdict; no hardware claim is
made.
