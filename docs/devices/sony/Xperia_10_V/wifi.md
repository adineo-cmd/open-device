# sony Xperia_10_V (pdx235) — `wifi` family (2 rows / 45,676 B: one device-unique 26,328-B board file + the twin-shared 19,348-B regdb)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1932](https://github.com/adineo-cmd/open-device/issues/1932).

Gate −1: extends device work; `research/fleet/wifi-family-spec.md` (`bdwlan`
container/IE tags, `regdb.bin` is a separate wireless-regdb container),
`research/fleet/bdwlan-format.md`, `research/fleet/wifi-wpss.md`,
`Xperia_10_IV/wifi.md` (#1914, the pdx225 twin that shares this exact
`regdb.bin` md5) and `Xperia_10_V/bt.md` (#1926, the `WIFI_BLUETOOTH` tag
defect) are cited and reused, not rebuilt. Gate 0: comment 7270785849 — 5 exact
GitHub code-search queries, **PARTIAL**: 0 / 1 / 0 / 1 / 0 hits, public vendor
manifest and device configs only; no payload decoder or payload source.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; public `pdx235-vendor.mk`; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 2 rows `[F]`

| filename | bytes | md5 | `db_type` | subfamily | devices with this md5 |
|---|---:|---|---|---|---:|
| `bdwlan.bin` | 26,328 | `25410612174bef03790973ec4517d572` | `WIFI` | `wpss` | **1** (this device) |
| `regdb.bin` | 19,348 | `8c85d4869e2d6ca638efb91a64bd7a42` | `WIFI_BLUETOOTH` | (blank) | **2** (this device + `Xperia_10_IV`) |

Rows / bytes / distinct md5: **2 / 45,676 / 2**; verify 26,328 + 19,348 =
**45,676 B** `[F]`. Both sit at `sony/pdx235/vendor/etc/wifi` `[F]`;
`interface_documented=n`, blank `isa_identified`, `blob_subfamily` and
`sha256_if_listed` on both `[F]`. The family is 10 % of the device's 20 rows
and 0.0336 % of its 135,826,337-B slice `[F]`.

`regdb.bin` is the device's **sole** `WIFI_BLUETOOTH` row — the same
false-positive guard documented in `bt.md` (#1926): a wireless regulatory
database, not Bluetooth firmware `[F]`/`[S, via prior]`. Its 19,348-B size and
md5 are shared **only** with `Xperia_10_IV` `[F]`, and #1914 recorded that twin
pair from the other side `[S, via prior]`. Fleet-wide `regdb.bin` has 92 rows /
61 devices / 32 md5s with 19,348 B accounting for 29 rows `[F]`.

## 2. The board file is device-unique inside a 37-device size cohort `[F]`/`[I]`

The 26,328-B `bdwlan*` size occurs on **37 devices** and **1,676 rows**
fleet-wide, including both Sony twins (`Xperia_10_IV`, `Xperia_10_V`), Pixel,
Moto, Nord, OnePlus 7, Realme and Galaxy entries `[F]`. This device's md5 is
nevertheless **corpus-unique** `[F]`. The twin `Xperia_10_IV` carries the same
26,328-B size under **two names** (`bdwlan.bin` + `bdwlanu.bin`) with md5
`878fda5b…`, a different build `[F, via prior]`. So the pair matches on
filename, size and path while differing in bytes, and this device has one board
file where the twin has a byte-identical alias pair `[F]`/`[I]`.

That is one more distinct sharing behaviour inside the twin pair: `regdb.bin` is
1/1 byte-shared, while `bdwlan.bin` shares filename, size and path but **not**
bytes, and the twin's own two board names are byte-identical to each other `[I]`.

## 3. Vendor manifest bounds the capture `[S, external]`/`[I]`

`blackshibe/android_vendor_sony_pdx235` `pdx235-vendor.mk` @ HEAD (122,629 B)
lists **9** entries under `vendor/etc/wifi/` `[S, external]`:

| entry | captured in corpus? |
|---|---|
| `bdwlan.bin` | **yes** |
| `regdb.bin` | **yes** |
| `aoa_cldb_falcon.bin` | no |
| `aoa_cldb_swl14.bin` | no |
| `WCNSS_qcom_cfg.ini` | no (config) |
| `icm.conf` | no (config) |
| `wifi_txpower.conf` | no (config) |
| `p2p_supplicant_overlay.conf` | no (config) |
| `wpa_supplicant_overlay.conf` | no (config) |

So the corpus holds **2 of the 4 payload files** — both `bdwlan.bin` and
`regdb.bin`, missing the two `aoa_cldb_*` board-data files — plus none of the
five configuration files `[S, external]`/`[I]`. The two `aoa_cldb_*` names do
exist fleet-wide (17 devices each) `[F]`, so their absence here is a capture
gap, not a corpus-wide blind spot `[I]`. The `wpss` subfamily label on
`bdwlan.bin` is a corpus classification, not a path token: the manifest has 0
`wpss` lines `[F]`/`[I]`.

## 4. Contrast with the sibling `Xperia_10` `[F]`/`[S, via prior]`

`Xperia_10` (kirin) has a 13-row `wifi` family: 11 nine-device CPP camera rows
plus two device-unique 19,152-B `bdwlan` files (#1905, corrected in #1923)
`[S, via prior]`. This device has **no** CPP rows at all, only board data plus
`regdb` `[F]`. The two devices share **no** `wifi` md5 `[F]`, consistent with
the boot-chain separateness (#1925) and unlike the ADSP, `ipa_fws` and touch
sharing (#1924, #1929, #1930) `[F, via prior]`.

## 5. Honest negatives `[F]`/`[N]`/`[U]`

- **0/2** rows have byte-identical local payloads under workspace `data-fetch/`
  trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
- No `bdwlan` container parse, IE-tag decode, `regdb` country-table read,
  signature check or ISA measurement was performed `[N]`/`[U]`;
  `wifi-family-spec.md`, `bdwlan-format.md` and `wifi-wpss.md` are credited but
  not re-derived `[S, via prior]`.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer on-device Wi-Fi hardware or band
  capability `[U]`.
- No bytes were fetched or committed.

## 6. Status

`wifi` on Xperia_10_V is **present as 2 rows / 45,676 B / 2 md5**: a
26,328-B `bdwlan.bin` that is corpus-unique inside a 37-device size cohort, and
a 19,348-B `regdb.bin` shared only with the `Xperia_10_IV` twin. The public
pdx235 vendor manifest lists both captured payloads plus two uncaptured
`aoa_cldb_*` board files and five config files. No container or hardware
claims are made.
