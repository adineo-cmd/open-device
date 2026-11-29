# xiaomi Redmi_10S — `bt` family (1 row, MTK connectivity carrier)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1845](https://github.com/adineo-cmd/open-device/issues/1845).

Gate −1: extends the device-stub pattern; `research/fleet/wifi-wifi-bt-combo.md`
§1.1 (this exact file is the out-of-bucket BT companion),
`docs/devices/xiaomi/Poco_12C/boot.md` §2 (`1a_1`/`2a_1` connectivity revision)
and `sharing-clusters.csv` are cited and reused, not rebuilt. Gate 0: comment to
comment 7252802806, decision **PARTIAL** — 5 exact GitHub code-search queries;
no source classifies this row.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/`. Stdlib Python 3 with `python3 -I`. Evidence classes
`[F]`, `[I]`, `[N]`, `[U]`.

## 1. The single row `[F]`

| property | value |
|---|---|
| rows | 1 |
| filename | `soc1_0_ram_bt_2a_1_hdr.bin` |
| size / md5 | 570,949 B / `86ccb4bf52ccb64b478840046c95c44e` |
| `db_type` / `blob_subfamily` | UNKNOWN / *(blank)* |
| path | `xiaomi/rosemary/vendor/firmware` |
| `interface_documented` / `isa_identified` | `n` / empty |

This is the device's only `bt` row out of 89 corpus rows `[F]`. No other
device carries this exact `(filename, size, md5)` triple — `sharing-clusters.csv`
records it as a singleton `[F]`.

## 2. The five-file connectivity set `[F, via prior research]`

`research/fleet/wifi-wifi-bt-combo.md` §1.1 documents that both MTK devices
ship five `soc1_0` connectivity files, but the lab's `wifi-bt-combo` subfamily
captures only two:

| file | Redmi_10S | family here |
|---|---:|---|
| `WIFI_RAM_CODE_soc1_0_2a_1.bin` | 636,700 B | `wifi` |
| `soc1_0_ram_wifi_2a_1_hdr.bin` | 196,764 B | `wifi` |
| `soc1_0_ram_bt_2a_1_hdr.bin` | **570,949 B** | **`bt`** (this row) |
| `soc1_0_ram_mcu_2a_1_hdr.bin` | 122,712 B | `other` |
| `soc1_0_patch_mcu_2a_1_hdr.bin` | 22,350 B | `other` |

So the subfamily named `wifi-bt-combo` excludes the actual BT carrier — a
documented taxonomy defect, not a claim that this row is misclassified `[F,
via prior research]`/`[I]`.

## 3. `2a_1` vs `1a_1` revision `[F, via prior research]`

Poco_12C carries `soc1_0_ram_bt_1a_1_hdr.bin` at 571,045 B with md5
`24e582f5846863…`; Redmi_10S carries the `2a_1` variant at 570,949 B with
md5 `86ccb4bf52cc…` `[F, via Poco_12C/boot.md §2]`. The `1a_1`/`2a_1` token is
a connectivity-chip hardware revision, not a product code, so the two files
are distinct builds 96 B apart in size `[F]`/`[I]`. Their 48-byte `ROM_EMI_HEADER`
carrier layout may transfer from `wifi-wifi-bt-combo.md`'s WiFi `_hdr` analysis,
but **no bytes were read for this BT file**, so no container claim is made here
`[I]`/`[U]`.

## 4. Local payload absence `[N]`

0/1 rows have a byte-identical local payload by md5 in `data-fetch/` (only
`instantnoodle` and `larry` trees are local) `[F]`. No payload was fetched and
no bytes are committed `[F]`.

## 5. Honest negatives `[U]`

- No ROM-patch, EMI-header, ISA or container claim is made from bytes in this
  issue; all layout structure is credited to `wifi-wifi-bt-combo.md` `[I]`.
- `db_type=UNKNOWN` and blank `blob_subfamily` are corpus tags, not container
  determinations `[I]`.
- The `2a_1` revision interpretation is from prior research, not re-derived
  here `[I]`.

## 6. Status

`bt` on Redmi_10S is **present as one MTK connectivity row**: 570,949 B, the
`2a_1` BT RAM carrier, fleet-singleton, with the five-file set and revision
contrast credited to prior research and an honest 0/1 local-payload negative.
Deep decode remains `[U]`.
