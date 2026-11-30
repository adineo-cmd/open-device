# motorola Moto_G200 — `tz` family evidence note
Analysis date 2026-11-30. Analyst: OC-3 (issue #548). Input: `upstream-contribution/blob-database/coverage-matrix.csv` and the exact public sources cited below. No payload bytes fetched.
Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved. Existing `Moto_G200/cdsp.md` is prior art, not re-derived here.
## Prior art — cited, not re-derived

- `Edge_30_Fusion/tz.md`, `Poco_F5/tz.md`, `Defy_2021/tz.md` — trustlet/QTI fingerprint taxonomy templates.
- `Moto_G200/cdsp.md` — same-device cdsp study (18 rows, e_phnum 17, correct SM8350 cell and sibling-error flags). [F cited]
- Public `LineageOS/android_device_motorola_xpeng@lineage-24.0` manifests: `proprietary-files.txt` 375 lines (header `xpeng_g-user 12 S1RXS32.50-13-25 5fb68-c44485 release-keys`), `proprietary-firmware.txt` 21 lines, `lineage.dependencies` 6 lines → `android_device_motorola_sm7325-common`. [F external]
- Public vendor tree `TheMuppets/proprietary_vendor_motorola_xpeng@5044b45d0df5cf7266962fc143b969244036ba64` = 3,113 blobs / 209,340,448 B. [F external]
## Verdict
`Moto_G200` has **95 `tz` rows / 19,925,363 B**, **95 distinct filenames**, **95 distinct `md5_db`**; `isa_identified` empty and `interface_documented=n` for all 95 rows. [F]
Path distribution: `motorola/xpeng/modem/image` 90, `motorola/xpeng/radio` 5. [F]
`db_type` distribution: `BOOT` 1, `CERT` 8, `DRM` 32, `ELF64` 13, `SECUREBOOT` 1, `SECURITY` 17, `UNKNOWN` 23. These are DB tags, not ISA or interface facts. [N]
## Reproduce

```bash
python3 -I -c "
import csv,collections
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Moto_G200' and x['blob_family']=='tz']
print(len(r),sum(int(x['size_bytes']) for x in r),len(set(x['filename'] for x in r)),len(set(x['md5_db'] for x in r)))
print(dict(collections.Counter(x['db_path'] for x in r)))
print(dict(collections.Counter(x['db_type'] for x in r)))
print(sum(1 for x in r if x['isa_identified']),sum(1 for x in r if x['interface_documented']=='y'))
"
```

→ `95 19925363 95 95`, then the path counter above, then the db_type counter above, then `0 0`. [F]
## External cross-check and honest negatives
- Pinned vendor tree exact `radio/<filename>` hits: **5**; path-prefixed hits: **5**; `proprietary/<path prefix>` hits: **0**. The vendor tree is a public LineageOS snapshot, not proof of the exact DB build. [F] [I]
- **No payload bytes fetched or parsed**; no container layout, ISA proof or interface fact is established here. [N]
- **`db_type` labels are not functional proofs**: `ELF64`, `MODEM`, `CELL`, `WIFI_BLUETOOTH`, `FINGERPRINT`, `DRM` etc. remain DB tags. [N]
- **[OPEN]** `isa_identified` is empty for all rows; public manifests list names and hashes but no disassembly was performed.
- **[OPEN]** `upstream-contribution/blob-database/device-inventory.csv:85` SoC cell `Qualcomm SM8350-AC Snapdragon 888+` is CORRECT (wiki `_data/devices/xpeng_variant1.yml:35` agrees), `:38` `type: phone`, `:25` `models: [XT2175-1]`. Count namespaces: 651 matrix rows = 651 sizes.csv rows, 42 count.csv rows, 3,113 public-tree blobs are NOT interchangeable; `extract_status_22.2=fails` is an extraction-status label. I flag these with file:line evidence but do not edit the inventory.

## Rule 1 correction for the lead

- Keep the correct SM8350 cell; do not apply the known-wrong dubai/tundra cell to this device. Keep 651 vs 42 vs 3,113 separate. Family counts above are device-specific and should not be copied to siblings.
