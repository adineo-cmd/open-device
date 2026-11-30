# xiaomi Mi_12_Pro — `tz` family evidence note
Analysis date 2026-11-30. Analyst: OC-3 (issue #542). Input: `upstream-contribution/blob-database/coverage-matrix.csv` and the exact public sources cited below. No payload bytes fetched.
Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved. Existing `Mi_12_Pro/cdsp.md` and `leverage-families.md` are prior art, not re-derived here.
## Prior art — cited, not re-derived

- `Poco_F5/tz.md`, `Defy_2021/tz.md`, `Pixel_Fold/tz.md` — trustlet/QTI vs fingerprint-TZ taxonomy templates.
- `Mi_12_Pro/cdsp.md` — same-device cdsp study (19 rows, SM8450 correction at line 13, 9-device cluster). [F cited]
- Public `LineageOS/android_device_xiaomi_zeus@lineage-24.0` manifests: `proprietary-files.txt` 1,052 lines (header `zeus OS3.0.4.0.VLBMIXM`), `proprietary-firmware.txt` 23 lines, `lineage.dependencies` 6 lines → `android_device_xiaomi_sm8450-common`. [F external]
- Public vendor tree `TheMuppets/proprietary_vendor_xiaomi_zeus@e0379bbcbab4c8fc86af5d068912917c401c14f8` = 1,041 blobs / 1,503,205,172 B. [F external]
## Verdict
`Mi_12_Pro` has **91 `tz` rows / 8,879,189 B**, **91 distinct filenames**, **83 distinct `md5_db`**; `isa_identified` empty and `interface_documented=n` for all 91 rows. [F]
Path distribution: `xiaomi/zeus/modem/image` 85, `xiaomi/zeus/radio` 6. [F]
`db_type` distribution: `BOOT` 1, `CERT` 9, `DRM` 27, `ELF64` 9, `FINGERPRINT` 10, `SECUREBOOT` 1, `SECURITY` 15, `UNKNOWN` 19. These are DB tags, not ISA or interface facts. [N]
## Reproduce

```bash
python3 -I -c "
import csv,collections
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Mi_12_Pro' and x['blob_family']=='tz']
print(len(r),sum(int(x['size_bytes']) for x in r),len(set(x['filename'] for x in r)),len(set(x['md5_db'] for x in r)))
print(dict(collections.Counter(x['db_path'] for x in r)))
print(dict(collections.Counter(x['db_type'] for x in r)))
print(sum(1 for x in r if x['isa_identified']),sum(1 for x in r if x['interface_documented']=='y'))
"
```

→ `91 8879189 91 83`, then the path counter above, then the db_type counter above, then `0 0`. [F]
## External cross-check and honest negatives
- Pinned vendor tree exact `radio/<filename>` hits: **6**; path-prefixed hits: **6**; `proprietary/<path prefix>` hits: **0**. The vendor tree is a public LineageOS snapshot, not proof of the exact DB build. [F] [I]
- **No payload bytes fetched or parsed**; no container layout, ISA proof or interface fact is established here. [N]
- **`db_type` labels are not functional proofs**: `ELF64`, `MODEM`, `CELL`, `WIFI_BLUETOOTH`, `FINGERPRINT`, `AUDIOAMP`, `DRM` etc. remain DB tags. [N]
- **[OPEN]** `isa_identified` is empty for all rows; public manifests list names and hashes but no disassembly was performed.
- **[OPEN]** `upstream-contribution/blob-database/device-inventory.csv:226` has an EMPTY `soc`/`soc_source` cell for zeus, while wiki `_data/devices/zeus.yml:34` says `Qualcomm SM8450 Snapdragon 8 Gen1`, `:18` `Qualcomm Adreno 730`, `:37` `type: phone`, `:24` `models: [2201122C, 2201122G]`; `docs/devices/xiaomi/Mi_12_Pro/cdsp.md:13` already supplies SM8450. Count namespaces: 802 matrix rows, 85 `count_csv_total` rows, 1,041 public-tree blobs are NOT interchangeable. I flag these with file:line evidence but do not edit the inventory under this docs package.

## Rule 1 correction for the lead

- Do not leave zeus hardware identity as unknown; cite the wiki/prior cdsp note. Keep 802 vs 85 vs 1,041 separate. Family counts above are device-specific and should not be copied to siblings.
