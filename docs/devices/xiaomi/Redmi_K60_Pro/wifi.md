# xiaomi Redmi_K60_Pro — `wifi` family (57 rows / 16,534,756 B, Qualcomm `bdwlan` board data)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1878](https://github.com/adineo-cmd/open-device/issues/1878).

Gate −1: extends device work; `research/fleet/wifi-family-spec.md` (5,120-row
`bdwlan` board-data fleet, 88,792-B wrapper listed as unexplained,
`amss20.bin`/`regdb.bin` classified as out-of-scope grammars),
`research/fleet/bdwlan-format.md` (TLV grammar), `research/fleet/wifi-wpss.md`,
`docs/devices/oneplus/OnePlus_8_Pro/wifi.md` and #1875 (`modem.md`) are cited and
reused, not rebuilt. Gate 0: comment 7254706588 — 5 exact GitHub code-search
queries, decision **PARTIAL**; hits are own docs and vendor/dictionary noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. The 57 rows `[F]`

| property | value |
|---|---|
| rows / bytes / distinct md5 | **57 / 16,534,756 / 55** |
| `db_type` | `WIFI` 34 · `WIFI_BLUETOOTH` 23 |
| `db_path` | `xiaomi/socrates/modem/image` 55 · `xiaomi/socrates/modem/image/kiwi` 2 |
| shape | 52 `bdwlan.eNN`, 2 `amss20.bin`, 2 `regdb.bin`, 1 `bdwlan.elf` |

The dominant group is **52 `bdwlan.eNN` board files**, each exactly **88,792 B**
with 52 distinct md5s, at `modem/image` `[F]`. The hex-suffixed indices run
`e01`–`e54` with **e05 and e06 absent** `[F]`. `db_type` splits `WIFI` 34 /
`WIFI_BLUETOOTH` 18 `[F]`.

The remaining five rows are `amss20.bin` (5,890,112 B, md5
`2f9c62396752…`) and `regdb.bin` (24,278 B, md5 `9185c2820b56…`), each duplicated
with identical md5 at `modem/image` and `modem/image/kiwi`, plus `bdwlan.elf`
(88,792 B, md5 `52fa324ef590…`) at `modem/image` `[F]`. `amss20.bin` is
**71.25 %** of this family's bytes `[F]`.

## 2. Structural reading, credited `[S, via prior]`/`[I]`

- `bdwlan.eNN` are Qualcomm board-data containers; `research/fleet/wifi-family-spec.md`
  established the 5,120-row / 73-device `bdwlan` fleet, the `b`↔`e` wrapper
  relation and TLV record grammar `[S, via prior]`. That study lists the
  88,792-B size explicitly as a larger wrapper whose construction is
  **unexplained** (30,612 B above the 58,180-B body) `[S, via prior]`. No TLV
  parse was attempted here `[N]`.
- `amss20.bin` is modem-adjacent firmware and `regdb.bin` is a wireless-regdb
  container — the fleet study classifies both as *not* board data and excludes
  them from its `bdwlan` scope `[S, via prior]`. They are filed here under
  `blob_family=wifi` because of the corpus capture path `[I]`.
- The `bdwlan.elf` row shares the 88,792-B size of the `eNN` group but has a
  distinct md5 `[F]`; whether it is a differently wrapped board file or an ELF
  payload is `[U]` — no magic bytes were read.
- The `WIFI_BLUETOOTH` tag on 23 rows is a coarse corpus annotation; the QCA BT
  TLV/NVRAM fleet was documented separately (`qualcomm-qca-bt-fleet.md`), and
  this device's sole `bluetooth.img` row is in `bt.md` `[S, via prior]`/`[I]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/57 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  the `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- The md5s and sizes are database facts, not independently fetched identities
  `[F]`.
- No TLV/ELF/header/checksum/signature bytes were inspected in this issue
  `[N]`/`[U]`. No claim is made about the on-device Wi-Fi chipset, the meaning of
  the 88,792-B wrapper or why `e05`/`e06` are absent `[U]`.

## 4. Status

`wifi` on Redmi_K60_Pro is **present as 57 rows / 16,534,756 B**: 52 uniform
88,792-B `bdwlan.eNN` board files, duplicated `amss20.bin` and `regdb.bin` rows
at two paths, and one `bdwlan.elf`. Fleet structure is credited from prior
studies; no bytes were fetched or committed.
