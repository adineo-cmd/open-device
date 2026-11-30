# motorola Moto_G82_5G — `tz` family evidence note
Analysis date 2026-11-30. Analyst: OC-3 (issue #554). Input: `upstream-contribution/blob-database/coverage-matrix.csv` and the exact public sources cited below. No payload bytes fetched.
Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved. Existing `Moto_G82_5G/cdsp.md` is prior art, not re-derived here.
## Prior art — cited, not re-derived

- `Poco_F5/tz.md`, `G_Stylus_5G-2-2022/tz.md`, `Defy_2021/tz.md` — trustlet/QTI fingerprint taxonomy templates.
- `Moto_G82_5G/cdsp.md` — same-device cdsp study (12 rows, e_phnum 13, correct SM6375 cell, rhodep+milanf share). [F cited]
- Public `LineageOS/android_device_motorola_rhodep@lineage-24.0` manifests: `proprietary-files.txt` 307 lines (header `rhodep_g T1SUS33.1-124-6-16`), `proprietary-firmware.txt` 19 lines, `lineage.dependencies` 10 lines → `android_device_motorola_sm6375-common` + samsung NFC. [F external]
- Public vendor tree `TheMuppets/proprietary_vendor_motorola_rhodep@042425f034a572f9ad4873ac50f3791ee01c34aa` = 3,300 blobs / 207,050,810 B. [F external]
## Verdict
`Moto_G82_5G` has **50 `tz` rows / 19,272,032 B**, **50 distinct filenames**, **50 distinct `md5_db`**; `isa_identified` empty and `interface_documented=n` for all 50 rows. [F]
Path distribution: `motorola/rhodep/modem/image` 45, `motorola/rhodep/radio` 5. [F]
`db_type` distribution: `BOOT` 1, `ELF64` 6, `FINGERPRINT` 9, `SECUREBOOT` 1, `SECURITY` 17, `UNKNOWN` 16. These are DB tags, not ISA or interface facts. [N]
## Reproduce

```bash
python3 -I -c "
import csv,collections
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Moto_G82_5G' and x['blob_family']=='tz']
print(len(r),sum(int(x['size_bytes']) for x in r),len(set(x['filename'] for x in r)),len(set(x['md5_db'] for x in r)))
print(dict(collections.Counter(x['db_path'] for x in r)))
print(dict(collections.Counter(x['db_type'] for x in r)))
print(sum(1 for x in r if x['isa_identified']),sum(1 for x in r if x['interface_documented']=='y'))
"
```

→ `50 19272032 50 50`, then the path counter above, then the db_type counter above, then `0 0`. [F]
## External cross-check and honest negatives
- Pinned vendor tree exact `radio/<filename>` hits: **5**; path-prefixed hits: **5**; `proprietary/<path prefix>` hits: **0**. The vendor tree is a public LineageOS snapshot, not proof of the exact DB build. [F] [I]
- **No payload bytes fetched or parsed**; no container layout, ISA proof or interface fact is established here. [N]
- **`db_type` labels are not functional proofs**: `ELF64`, `MODEM`, `CELL`, `BLUETOOTH`, `FINGERPRINT`, `WIFI_BLUETOOTH`, `NFC` etc. remain DB tags. [N]
- **[OPEN]** `isa_identified` is empty for all rows; public manifests list names and hashes but no disassembly was performed.
- **[OPEN]** `upstream-contribution/blob-database/device-inventory.csv:80` SoC cell `Qualcomm SM6375 Snapdragon 695` is CORRECT (wiki `_data/devices/rhodep_variant1.yml:35` agrees), `:38` `type: phone`, `:24` `models: [XT2225-1]`, `:32` `release: 2022-06-07`; inventory `released_year` is EMPTY and `count_csv_total`/`sizes_*` are EMPTY while `in_count_csv=y`/`in_sizes_csv=n`. `extract_status_22.2=fails` is a status label, not census absence. I flag these cells with file:line evidence but do not edit the inventory.

## Rule 1 correction for the lead

- Keep the correct SM6375 cell; do not confuse rhodep (G82 5G) with miami (Edge 30 Neo). Treat EMPTY count/size cells as data hygiene, and keep 350 matrix rows vs 3,300 public-tree blobs separate. Family counts above are device-specific and should not be copied to siblings.
