# motorola G_Stylus_5G-2-2022 — `other` family evidence note
Analysis date 2026-11-30. Analyst: OC-3 (issue #536). Input: `upstream-contribution/blob-database/coverage-matrix.csv` and the exact public sources cited below. No payload bytes fetched.
Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved. The 2026-11-21 `gpu.md` by ZC-1 (#1000) is prior art, not re-derived here.
## Prior art — cited, not re-derived

- `Moto_G34_5G/other.md`, `Moto_G84_5G/other.md`, `Moto_G_Power/other.md`, `Moto_G30/other.md`, `Moto_G52/other.md` — gpqese/evass/tbase/Swad* cohort templates.
- `G_Stylus_5G-2-2022/gpu.md` — same-device gpu note only (19 rows; SM6375/Adreno 619; 9 `egtzappf` mislabels). [F cited]
- Public `LineageOS/android_device_motorola_milanf@lineage-24.0` manifests: `proprietary-files.txt` 319 lines (268 non-comment/nonblank; header `milanf_g T2SDS33.75-38-1-3-30`), `proprietary-firmware.txt` 19 lines (17 images), `lineage.dependencies` 6 lines → `android_device_motorola_sm6375-common`. [F external]
- Public vendor tree `TheMuppets/proprietary_vendor_motorola_milanf@9c002c69da52c98311252fdefe325dd14904afce` = 3,312 blobs / 202,198,733 B. [F external]
## Verdict
`G_Stylus_5G-2-2022` has **70 `other` rows / 51,653,806 B**, **70 distinct filenames**, **69 distinct `md5_db`**; `isa_identified` empty and `interface_documented=n` for all 70 rows. [F]
Path distribution: `motorola/milanf/modem/image` 51, `motorola/milanf/radio` 3, `motorola/milanf/vendor/etc/camera` 3, `motorola/milanf/vendor/firmware` 12, `motorola/milanf/vendor/gpu/kbc` 1. [F]
`db_type` distribution: `CODEC` 1, `ELF64` 17, `FIRMWARE6` 1, `UNKNOWN` 51. These are DB tags, not ISA or interface facts. [N]
## Reproduce

```bash
python3 -I -c "
import csv,collections
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='G_Stylus_5G-2-2022' and x['blob_family']=='other']
print(len(r),sum(int(x['size_bytes']) for x in r),len(set(x['filename'] for x in r)),len(set(x['md5_db'] for x in r)))
print(dict(collections.Counter(x['db_path'] for x in r)))
print(dict(collections.Counter(x['db_type'] for x in r)))
print(sum(1 for x in r if x['isa_identified']),sum(1 for x in r if x['interface_documented']=='y'))
"
```

→ `70 51653806 70 69`, then the path counter above, then the db_type counter above, then `0 0`. [F]
## External cross-check and honest negatives
- Pinned vendor tree exact `radio/<filename>` hits: **3**; path-prefixed hits: **3**; `proprietary/<path prefix>` hits: **15**. The vendor tree is a public LineageOS snapshot, not proof of the exact DB build. [F] [I]
- **No payload bytes fetched or parsed**; no container layout, ISA proof or interface fact is established here. [N]
- **`db_type` labels are not functional proofs**: `ELF64`, `MODEM`, `CELL`, `BLUETOOTH`, `FINGERPRINT`, `WIFI_BLUETOOTH`, `COMPUTE` etc. remain DB tags. [N]
- **[OPEN]** `isa_identified` is empty for all rows; public manifests list names and hashes but no disassembly was performed.
- **[OPEN]** `upstream-contribution/blob-database/device-inventory.csv:73` has EMPTY `soc`/`soc_source` cells for milanf; wiki `_data/devices/milanf.yml:35` says `Qualcomm SM6375 Snapdragon 695`, `:18` `Qualcomm Adreno 619`, `:38` `type: phone`, `:24` `models: [XT2215-1, XT2215-3, XT2215-4]`. `docs/devices/motorola/Moto_G82_5G/cdsp.md:21` and `docs/devices/motorola/G_Stylus_5G-2-2022/gpu.md:12` already supply SM6375. I flag the empty cell with file:line evidence but do not edit the inventory under this docs package.

## Rule 1 correction for the lead

- Do not leave milanf hardware identity as unknown; cite the wiki and prior notes. Family counts above are device-specific and should not be copied to siblings.
