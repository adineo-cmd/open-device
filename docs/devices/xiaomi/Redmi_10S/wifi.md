# xiaomi Redmi_10S — `wifi` family (2 rows, `wifi-bt-combo` half-set)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1851](https://github.com/adineo-cmd/open-device/issues/1851).

Gate −1: extends the device-stub pattern; `research/fleet/wifi-wifi-bt-combo.md`
(all four subfamily rows and the byte-verified container spec), `Poco_12C/boot.md`
§2 and #1845 (`Redmi_10S/bt.md`) are cited and reused, not rebuilt. Gate 0:
comment 7253101775, decision **PARTIAL** — 5 exact GitHub code-search queries;
no source classifies these rows at device level.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. The two rows `[F]`

| filename | bytes | md5 | subfamily | path |
|---|---:|---|---|---|
| `WIFI_RAM_CODE_soc1_0_2a_1.bin` | 636,700 | `62da7ec18aa9274a0c02a5a8ebe61e02` | `wifi-bt-combo` | `xiaomi/rosemary/vendor/firmware` |
| `soc1_0_ram_wifi_2a_1_hdr.bin` | 196,764 | `30bdc679a40ebc00a4aef11650ba0ec7` | `wifi-bt-combo` | same |

Both are `db_type=UNKNOWN`, `priority=P3`, `interface_documented=n`, with empty
`isa_identified` and `sha256_if_listed` `[F]`. Each `(filename, size, md5)`
triple is a fleet singleton `[F]`. Together they are **833,464 B**; with the
two Poco_12C `1a_1` rows they form the entire 4-row / 1,671,348 B
`wifi-bt-combo` subfamily — the smallest named subfamily in the corpus by bytes
(`#18 of 18`) `[F, via prior research]`.

## 2. Byte-verified container from prior research `[F, via wifi-wifi-bt-combo.md]`

`WIFI_RAM_CODE_soc1_0_2a_1.bin` is the mainline-specified `mt76_connac2`
container: `payload[636,336] ‖ stamp[128] ‖ region_table[200] ‖ trailer[36] =
636,700`, closing exactly `[F, via prior]`. The stamp is a `#`-framed TLV whose
body opens with `t-neptune-mp-soc1_0e1-2050-tc8sp3-KRUG_SOC1_0_E1_ASIC-20230627203301`
— the manifest names the MT6785 `KRUG` silicon variant `[F, via prior]`.
`feature_set` carries `0x07` (SET_ENCRYPT + key index 3, three small encrypted
regions) and the two large `0x80` regions are downloaded normally; `0x80` is
**not** `FW_FEATURE_NON_DL` (`0x40`) in mainline `mt76_connac_mcu.h`
`[F, via prior]`.

`soc1_0_ram_wifi_2a_1_hdr.bin` uses the same 48-byte `ROM_EMI_HEADER` layout as
the upstream `wmt_rom_patch` carrier, with code beginning at byte 48 — the
opposite of what the `.bin`/`_hdr` suffix suggests `[F, via prior]`.

The study re-computed all four subfamily md5s from independently fetched
payloads and they match the matrix exactly `[F, via prior]`. **No bytes were
read for this device in this issue** `[N]`; all structural statements are
transferred on the exact `(filename, size, md5)` identity `[I]`.

## 3. `2a_1` vs `1a_1` and the five-file set `[F, via prior research]`

Poco_12C carries `WIFI_RAM_CODE_soc1_0_1a_1.bin` (640,288 B,
`c97f3faff786…`) and `soc1_0_ram_wifi_1a_1_hdr.bin` (197,596 B,
`05e0e2a5d8e7…`), whose manifest names `TALBOT_SOC1_0_E1_ASIC` `[F, via
prior]`. The `2a_1`/`1a_1` token is a connectivity-chip hardware revision; the
two devices' builds are distinct, not byte-identical `[F]`/`[I]`.

Both devices ship five `soc1_0` files; only these two WiFi files enter the
`wifi-bt-combo` bucket. The `soc1_0_ram_bt_2a_1_hdr.bin` (570,949 B) is in
`bt` (#1845), and the MCU pair (122,712 / 22,350 B) is under `other` (#1849)
with no subfamily or `misc` `[F]`. The bucket name therefore excludes the BT
carrier — a taxonomy defect documented in the subfamily study `[F, via prior]`.

## 4. Local payload absence `[N]`

0/2 rows have a byte-identical local payload by md5 in `data-fetch/` (only
`instantnoodle` and `larry` trees are local) `[F]`. No payload was fetched and
no bytes are committed `[F]`.

## 5. Honest negatives `[U]`

- No container, TLV, region-table or ISA claim is made from bytes read in this
  issue; all structure is credited from `wifi-wifi-bt-combo.md` `[I]`.
- `db_type=UNKNOWN` and empty `isa_identified` are corpus tags, not container
  determinations `[I]`.
- The `0x80` region-bit meaning beyond "downloaded" is unresolved upstream
  `[U]`; no semantic claim is added here.
- Whether the `_hdr` name reflects a real header or just the carrier convention
  is settled only by the prior byte-level study, not this issue `[I]`.

## 6. Status

`wifi` on Redmi_10S is **present** as the two-row `wifi-bt-combo` half-set:
636,700 B RAM code + 196,764 B ROM-patch carrier, both fleet-singletons, with
the byte-verified `mt76_connac2` container and `KRUG` manifest credited from
prior research and an honest 0/2 local-payload negative. No new bytes were
fetched or committed.
