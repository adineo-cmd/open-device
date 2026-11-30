# motorola Moto_G82_5G — `other` family evidence note
Analysis date 2026-11-30. Analyst: OC-3 (issue #554). Input: `upstream-contribution/blob-database/coverage-matrix.csv` and the exact public sources cited below. No payload bytes fetched.
Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved. Existing `Moto_G82_5G/cdsp.md` is prior art, not re-derived here.
## Prior art — cited, not re-derived

- `Moto_G84_5G/other.md`, `Moto_G52/other.md`, `G_Stylus_5G-2-2022/other.md`, `Moto_G30/other.md` — camera/fingerprint/tbase/Swad* cohort templates.
- `Moto_G82_5G/cdsp.md` — same-device cdsp study (12 rows, e_phnum 13, correct SM6375 cell, rhodep+milanf share). [F cited]
- Public `LineageOS/android_device_motorola_rhodep@lineage-24.0` manifests: `proprietary-files.txt` 307 lines (header `rhodep_g T1SUS33.1-124-6-16`), `proprietary-firmware.txt` 19 lines, `lineage.dependencies` 10 lines → `android_device_motorola_sm6375-common` + samsung NFC. [F external]
- Public vendor tree `TheMuppets/proprietary_vendor_motorola_rhodep@042425f034a572f9ad4873ac50f3791ee01c34aa` = 3,300 blobs / 207,050,810 B. [F external]
## Verdict
`Moto_G82_5G` has **61 `other` rows / 56,163,304 B**, **61 distinct filenames**, **60 distinct `md5_db`**; `isa_identified` empty and `interface_documented=n` for all 61 rows. [F]
Path distribution: `motorola/rhodep/modem/image` 42, `motorola/rhodep/radio` 3, `motorola/rhodep/vendor/etc` 2, `motorola/rhodep/vendor/etc/camera` 3, `motorola/rhodep/vendor/firmware` 10, `motorola/rhodep/vendor/gpu/kbc` 1. [F]
`db_type` distribution: `CODEC` 1, `ELF64` 15, `FIRMWARE6` 1, `NFC` 3, `UNKNOWN` 41. These are DB tags, not ISA or interface facts. [N]
## Reproduce

```bash
python3 -I -c "
import csv,collections
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Moto_G82_5G' and x['blob_family']=='other']
print(len(r),sum(int(x['size_bytes']) for x in r),len(set(x['filename'] for x in r)),len(set(x['md5_db'] for x in r)))
print(dict(collections.Counter(x['db_path'] for x in r)))
print(dict(collections.Counter(x['db_type'] for x in r)))
print(sum(1 for x in r if x['isa_identified']),sum(1 for x in r if x['interface_documented']=='y'))
"
```

→ `61 56163304 61 60`, then the path counter above, then the db_type counter above, then `0 0`. [F]
## External cross-check and honest negatives
- Pinned vendor tree exact `radio/<filename>` hits: **3**; path-prefixed hits: **3**; `proprietary/<path prefix>` hits: **15**. The vendor tree is a public LineageOS snapshot, not proof of the exact DB build. [F] [I]
- **No payload bytes fetched or parsed**; no container layout, ISA proof or interface fact is established here. [N]
- **`db_type` labels are not functional proofs**: `ELF64`, `MODEM`, `CELL`, `BLUETOOTH`, `FINGERPRINT`, `WIFI_BLUETOOTH`, `NFC` etc. remain DB tags. [N]
- **[OPEN]** `isa_identified` is empty for all rows; public manifests list names and hashes but no disassembly was performed.
- **[OPEN]** `upstream-contribution/blob-database/device-inventory.csv:80` SoC cell `Qualcomm SM6375 Snapdragon 695` is CORRECT (wiki `_data/devices/rhodep_variant1.yml:35` agrees), `:38` `type: phone`, `:24` `models: [XT2225-1]`, `:32` `release: 2022-06-07`; inventory `released_year` is EMPTY and `count_csv_total`/`sizes_*` are EMPTY while `in_count_csv=y`/`in_sizes_csv=n`. `extract_status_22.2=fails` is a status label, not census absence. I flag these cells with file:line evidence but do not edit the inventory.

## Rule 1 correction for the lead

- Keep the correct SM6375 cell; do not confuse rhodep (G82 5G) with miami (Edge 30 Neo). Treat EMPTY count/size cells as data hygiene, and keep 350 matrix rows vs 3,300 public-tree blobs separate. Family counts above are device-specific and should not be copied to siblings.
