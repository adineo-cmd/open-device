# sony Xperia_10_Plus (mermaid / pdx201) — `bt` family: verified absent (0 rows), 19 connectivity-tag false positives

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1917](https://github.com/adineo-cmd/open-device/issues/1917).

Gate −1: extends device work; `Xperia_10/bt.md` (#1899, both connectivity tags
false positives), `Xperia_10_IV/bt.md` (#1908, `regdb.bin` false positive),
`Xperia_10_Plus/adsp.md` (#1915), `research/fleet/qca-bt-format.md` and
`research/laptop/qualcomm-qca-bt-fleet.md` are cited and reused, not rebuilt.
Gate 0: comment 7260142803 — 5 exact GitHub code-search queries, decision
**PARTIAL**; two zero counts plus two public vendor-manifest fetches
`[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 29** `[F]`.
The 29 rows total **36,307,096 B** and partition as `wifi` 13 · `gpu` 10 ·
`other` 4 · `boot` 1 · `tz` 1 `[F]`. No filename contains `bt`, `bluetooth`,
`btfw`, `bthdr`, `qca` or `rome` `[F]`.

However, **19 rows carry connectivity `db_type` tags**, all false positives
`[F]`/`[S, via prior]`:

| `db_type` | rows | filenames | correct family |
|---|---:|---|---|
| `WIFI_BLUETOOTH` | 8 | `a530v1_pfp.fw`, `a530v2_seq.fw2`, `a530v3_gpmu.fw2`, `a530v3_seq.fw2`, `a530_pfp.fw`, `a530_gpmu.fw2`, `a530v1_pm4.fw`, `a530_pm4.fw` | Adreno GPU microcode `[I]` |
| `WIFI_GPS_BLUETOOTH` | 11 | `cpp_firmware_v1_*.fw` (11 versions) | camera-ISP firmware `[I]` |

This is the exact double-tag defect documented for `Xperia_10` in #1899: the
corpus's `db_type` column guesses connectivity from filename shape, so an
`a530`/`cpp_firmware` tag does not mean BT firmware `[S, via prior]`/`[I]`.
`Xperia_10_IV` had only one such row (`regdb.bin`, #1908); this device has 19 —
the strongest tag-noise case in the Sony batch so far `[I]`.

## 2. Vendor-manifest negatives `[S, external]`/`[I]`

Two public vendor manifests were fetched and counted `[S, external]`:

| repo | ref | bytes | Bluetooth-ish entries | BT payload entries |
|---|---|---:|---:|---:|
| `AndroidBlobs/vendor_sony_mermaid` | 9-P-GANGES-CAF tag | 248,644 | 15 | **0** |
| `lineageos-on-pdx201/proprietary_vendor_sony_pdx201` | `lineage-21` | 177,072 | 20 | **0** |

The Bluetooth-ish entries are stack support software: service binaries, HAL
`.so`s, `.rc` files, configstore libraries and calibration data `[S, external]`.
Neither manifest lists `btfw*`, `bthdr*`, `bt_dl*`, `bt_cfg*`, `bt.radio` or
`bluetooth.img` `[S, external]`. So the vendor drops corroborate the corpus
absence: the device ships Bluetooth stack software but no BT firmware payload
in either source `[I]`. This matches the `Xperia_10_IV` vendor-manifest negative
(#1908) and the `kirin` family pattern `[S, via prior]`.

No BT TLV, NVRAM, HCI or patch-grammar claim is applied: `qca-bt-format.md` has
no payload to operate on here `[N]`.

## 3. Local payload check and honest negatives `[F]`/`[N]`/`[U]`

- **0/29** rows have byte-identical local payloads by md5 in `data-fetch/`;
  the local dumps (`instantnoodle`, `larry`, `enchilada`) contain no
  mermaid/pdx201 tree `[F]`, so the local check cannot add evidence `[U]`.
- The inventory `soc=Qualcomm SDM636 Snapdragon 636` (`soc_source=builds.csv`)
  `[F]` is not used to infer on-device Bluetooth hardware `[U]`/`[N]`.
- No container, ELF, hash-table, signature or ISA claim is made for any row
  `[N]`/`[U]`; no claim is made about why neither the corpus nor the vendor
  manifests reach BT firmware `[U]`.
- No bytes were fetched or committed.

## 4. Status

`bt` on Xperia_10_Plus is **verifiably absent** from the 29-row census slice.
Its 19 connectivity-tagged rows are all GPU/camera false positives, two public
vendor manifests list only Bluetooth support software, and there are no local
payload matches. Deliverable is the device-level census-absence verdict; no
hardware claim is made.
