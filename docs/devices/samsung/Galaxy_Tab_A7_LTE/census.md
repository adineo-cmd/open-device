# Samsung Galaxy Tab A7 10.4 2020 LTE (`Galaxy_Tab_A7_LTE`, `gta4l`) — device census (matrix + public vendor trees)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#504](https://github.com/adineo-cmd/open-device/issues/504).

Gate −1: no device doc existed under `docs/devices/samsung/Galaxy_Tab_A7_LTE/`
before this note `[N]` (verified by directory absence). Gate 0: comment
7286544332 — 5 exact GitHub code-search queries, PARTIAL (see issue). Prior
art cited from in-repo `upstream-contribution/blob-database/*`, `site/data/*`,
and public LineageOS/TheMuppets repos; no prior byte-verified per-file census
for this exact device in this repo `[N]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`,
`device-inventory.csv`, `site/data/device-types.csv`, `site/data/upstream-counts.csv`,
public `LineageOS/lineage_wiki/_data/devices/gta4l.yml`,
`TheMuppets/proprietary_vendor_samsung_gta4l` + `..._gta4l-common`
(HEAD trees fetched via GitHub API, 2026-11-30), and
`data/fleet/Galaxy_Tab_A7_LTE-census.csv`. Evidence classes `[F]`, `[I]`, `[N]`,
`[S, external]`. No payload bytes committed.

## 1. Identity and SoC `[F]`/`[S, external]`

| field | value | source |
|---|---|---|
| vendor/model | `samsung` / `Galaxy_Tab_A7_LTE` | inventory, matrix `[F]` |
| build codename | `gta4l` | inventory `[F]`; wiki `codename: gta4l` `[S, external]` |
| device type / build variant | `tablet` / `mobile` | `site/data/device-types.csv` `[F]` |
| models (wiki) | `SM-T505, SM-T505C, SM-T505N, SM-T507` | `LineageOS/lineage_wiki _data/devices/gta4l.yml` `[S, external]` |
| SoC (wiki) | `Qualcomm SM6115 Snapdragon 662` (`cpu` Kryo 260, Adreno 610) | same `[S, external]` |
| inventory SoC fields | `soc` empty, `soc_source` empty | `device-inventory.csv` `[F]` |
| extract 22.2 | `extract_status_22.2=fails` | inventory `[F]` |
| upstream count (lab) | `count_csv_total=42`, `in_count_csv=y` | inventory, `site/data/upstream-counts.csv:…` context `[F]` |
| matrix rows / bytes | **47 rows / 336,045,815 B / 46 md5** | coverage-matrix `[F]` |

The inventory SoC is unrecorded; the wiki gives SM6115/Adreno 610 `[S, external]`.
This note does not assert the inventory is wrong, only reports the gap `[I]`/`[N]`.

## 2. Matrix census (47 rows) `[F]`

Families (from `coverage-matrix.csv`, `device=Galaxy_Tab_A7_LTE`):

| family | rows | bytes (sum of listed sizes) | notes |
|---|---:|---:|---|
| `boot` | 6 | 333,303,608 | 5 under `samsung/gta4l/radio` + `recovery.img` also at `samsung/gta4l/vendor/etc` (duplicate row in matrix) |
| `bt` | 1 | 4,875 | `apnv11.bin`, `vendor/firmware` |
| `gpu` | 7 | 176,260 | `a620/a630/a650/a702` firmware/mdt in `vendor/firmware` |
| `modem` | 1 | 7,020 | `ipa_fws.mdt` (`ELF64`) |
| `other` | 30 | 2,535,380 | PLMN/locale, Himax/Nova/focal touch FW, `dax_param.bin`, `scuba_ipa_fws.mdt` |
| `wifi` | 2 | 45,676 | `bdwlan.bin`, `regdb.bin` under `vendor/firmware/wlan/qca_cld` (`WIFI`/`WIFI_BLUETOOTH`) |

Full file list with sizes/md5/family is recorded in `coverage-matrix.csv` rows for
this device `[F]`. No `tz`, `cdsp`, `adsp` family rows appear in that slice `[F]`.

## 3. Public vendor trees (TheMuppets, fetched 2026-11-30) `[F]`/`[S, external]`

- `TheMuppets/proprietary_vendor_samsung_gta4l` (HEAD tree, `truncated:false`,
  133 blob entries; 108 under `proprietary/`): device-specific pieces including
  CNE/netmgr RIL artifacts and a small set of vendor files listed in
  `gta4l-vendor.mk`.
- `TheMuppets/proprietary_vendor_samsung_gta4l-common` (HEAD tree, `truncated:false`,
  1,058 blob entries under `proprietary/`): large common set including ACDB data,
  firmware (`.bin`, `.fw`, `.mdt`, `.mbn`), camera, sensors, touch firmware trees
  (Himax/Nova/Focal under `recovery/root/vendor/firmware/...` in tree paths), etc.

A byte-verified fetch of all `proprietary/*` blobs from both repos produced
**`data/fleet/Galaxy_Tab_A7_LTE-census.csv`**: **1,111 rows / 389,013,246 B**,
sha256 `76bb913e641068b715b2fa3ab11ac5fb5c937a7a1e7cde081aad4ab7697e95fd` `[F]`
(magic: 713 ELF, 223 text, 175 raw). This is a **much larger** set than the 47
coverage-matrix rows (the matrix is a curated subset/filing view of this device’s
blob inventory context in this repo) `[I]`. The csv column `repo` tags each path
to its source repo (`proprietary_vendor_samsung_gta4l` vs `..._gta4l-common`) `[F]`.

LineageOS device trees: `android_device_samsung_gta4l/proprietary-files.txt` lists
device-specific names (RIL/CNE/Wi-Fi firmware model-specific `wlanmdsp.mbn`
overrides) while `android_device_samsung_gta4l-common/proprietary-files.txt` is
large (1090 lines) covering the common blob set `[S, external]`.

## 4. Upstream count note `[F]`

Inventory and `site/data/upstream-counts.csv` record `count_csv_total=42`
(`in_count_csv=y`) for `Galaxy_Tab_A7_LTE` while the coverage matrix shows
**47** curated rows `[F]`. These are different artifact layers; I make no claim
that one replaces the other without a documented reconciliation `[N]`.

## 5. Honest negatives `[N]`

- No local `data-fetch/` payload verification performed in this session.
- No payload disassembly or ISA/container deep parse beyond file paths and matrix
  `db_type`/`blob_family` labels already present in the repo.
- Inventory `soc`/`soc_source` are empty; wiki provides SM6115 `[S, external]` but
  was not re-verified against hardware dumps here.
- The CSV is a census of public TheMuppets trees (lineage-22.2 lineage branches as
  reflected by repo state at fetch time), not a proof of byte-identical ship blobs
  for every retail firmware build.

## 6. Verification

```bash
python3 -I - <<'PY'
import csv,hashlib
rows=list(csv.DictReader(open('data/fleet/Galaxy_Tab_A7_LTE-census.csv')))
print(len(rows),sum(int(r['size']) for r in rows))
print(hashlib.sha256(open('data/fleet/Galaxy_Tab_A7_LTE-census.csv','rb').read()).hexdigest())
PY
```

Expected: `1111 389013246 76bb913e641068b715b2fa3ab11ac5fb5c937a7a1e7cde081aad4ab7697e95fd`.
