# sony Xperia_5_III (pdx214) — `wifi` family (3 rows / 1,703,990 B, two fleet-shared 839,856-B AOA board-data files and the unique regdb false positive)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1968](https://github.com/adineo-cmd/open-device/issues/1968).

Gate −1: extends device work; `Xperia_5_III/bt.md` (#1962, the same regdb
false positive), `research/fleet/wifi-family-spec.md` §7.1 (AOA CLDB and regdb
are separate out-of-scope containers), `research/fleet/deep-re-notes.md`
(17-device AOA fleet), `Xperia_10_V/wifi.md` (#1932), `Xperia_1_V/wifi.md`
(#1941) and `Xperia_5_III/adsp.md` (#1960, this device's 43-row identity) are
cited and reused, not rebuilt. Gate 0: comment 7279810545 — 4 exact
GitHub code-search queries, **PARTIAL**: 31 / 2 / 3 / 11 hits; public
device/vendor trees, wiki pages, unrelated files and manifests only, no WiFi
container decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; four public pdx214 files; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 3 rows `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `aoa_cldb_falcon.bin` | 839,856 | `68e130d4a65b676246ea0cf4f4bfbec1` | `WIFI` | `sony/pdx214/vendor/etc/wifi` | 17 |
| `aoa_cldb_swl14.bin` | 839,856 | `d17b34b27f45ddaff25903c4739a1e2c` | `WIFI` | `sony/pdx214/vendor/etc/wifi` | 17 |
| `regdb.bin` | 24,278 | `234aa5f3f576db6196f81b756af93e68` | `WIFI_BLUETOOTH` | `sony/pdx214/vendor/etc/wifi` | **1** |

Rows / bytes / distinct md5: **3 / 1,703,990 / 3** (1.2376 % of the device's
137,685,863-B slice) `[F]`. The two AOA files are each 839,856 B with **1 md5
per filename across 17 devices** — a canonical shared board-data pair
`[F]`/`[S, via prior]`; `research/fleet/wifi-family-spec.md` §7.1 classifies
them as Broadcom AOA co-processor data, a container distinct from `bdwlan`
`[S, via prior]`. `deep-re-notes.md` records the same 17-row / 16-device fleet
`[S, via prior]`. No AOA container parse or functional claim is made here
`[N]`/`[U]`.

`regdb.bin` is the wireless regulatory database (24,278 B, md5 `234aa5f3…`)
already documented in #1962: corpus-unique to this device, a `WIFI_BLUETOOTH`
false positive rather than BT firmware `[F]`/`[S, via prior]`. It is a fifth
distinct Sony regulatory build `[F, via prior]`. The corpus captures **3 of 12**
`etc/wifi` files named by the fuller pdx214 drops `[F]`/`[I]`.

## 2. Four public pdx214 drops: a four-way WiFi capture split `[S, external]`/`[I]`

| public file @ HEAD | lines | `etc/wifi` | `aoa_cldb_*` | `regdb.bin` | `bdwlan` |
|---|---:|---:|---:|---:|---:|
| `BYZYB/android_vendor_sony_pdx214` `pdx214-vendor.mk` | 2,486 | 12 | 2 | **1** | 3 (`.e47`, `.e48`, `.elf`) |
| `faust93/android_device_sony_pdx214` `extract.log` | 2,894 | 12 | 2 | **1** | 3 |
| `TheMuppets/proprietary_vendor_sony_pdx214` `pdx214-vendor.mk` | 838 | 4 | **0** | **0** | 3 |
| `sonyxperiadev/device-sony-pdx214` `device.mk` | 93 | 0 | 0 | 0 | 0 |

The two full drops list both AOA CLDB files, regdb, three `bdwlan` board files
(`.e47`, `.e48`, `.elf`) plus config entries (`icm.conf`,
`WCNSS_qcom_cfg.ini`, supplicant overlays, `wifi_txpower.conf`) `[S, external]`.
TheMuppets lists only three `bdwlan` files and `wifi_txpower.conf`, omitting
both AOA files and regdb `[N]`. Sony's short device `.mk` lists none `[N]`.
This complements the pdx206/pdx234/pdx235 manifest splits (#1959/#1941/#1932)
`[S, via prior]`/`[I]`: manifest absence is not hardware absence `[U]`. No
manifest gives sizes or md5s, so manifest-file byte identity is `[U]`. The
`bdwlan.e47/.e48/.elf` names are a different board-file set from pdx234's
`.e17/.e30/.e31` (#1941) and pdx206's `.e16/.e17/.elf` (#1959) `[F, via
prior]`; no cross-build claim is made `[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/3** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- No AOA CLDB container parse, regdb country-table parse, `bdwlan` container
  parse, signature check or ISA measurement `[N]`/`[U]`. `WIFI` and
  `WIFI_BLUETOOTH` are corpus columns `[I]`.
- `soc=Qualcomm SM8350 Snapdragon 888` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer Wi-Fi hardware or band support
  `[U]`.

## 4. Status

`wifi` on Xperia_5_III is **present as 3 rows / 1,703,990 B**: two fleet-shared
839,856-B AOA board-data files (17 devices each) and the device-unique
24,278-B regdb false positive. Two full public drops list all three plus
board/config files; one lists only `bdwlan`; one lists none. Deliverable is the
filing-level census; container and hardware claims remain `[U]`.
