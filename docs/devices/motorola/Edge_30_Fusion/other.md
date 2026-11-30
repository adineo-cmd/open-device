# motorola Edge_30_Fusion — `other` family evidence note
Analysis date 2026-11-30. Analyst: OC-3 (issue #530). Input: `upstream-contribution/blob-database/coverage-matrix.csv` and the exact public sources cited below.
Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved. No payload bytes fetched.
## Prior art — cited, not re-derived

- `Moto_G34_5G/other.md`, `Moto_G84_5G/other.md` (110-file manifest census gap), `Moto_G10/other.md`, `Moto_G30/other.md`, `Mi_12/other.md` — split-firmware and audio amp templates.
- `Edge_30_Fusion/gpu.md` — same-device gpu note only.
- Public `LineageOS/android_device_motorola_tundra@lineage-24.0` (`proprietary-files.txt` 363 lines, `proprietary-firmware.txt` 21 lines, `proprietary-files-carriersettings.txt` 3,118 lines, `lineage.dependencies` → sm7325-common) and `TheMuppets/proprietary_vendor_motorola_tundra@28998b5a` (3,463 blobs / 370,936,408 B). [F external]
- Wiki `tundra_variant1.yml` / `tundra_variant2.yml`: `type: phone`, `soc: Qualcomm SM8350-AC Snapdragon 888+`, `models: [XT2243-1]` / `[XT2243-2]`. [F external]
## Verdict
`Edge_30_Fusion` has **229 `other` rows / 110,130,589 B**, **227 distinct filenames**, **175 distinct `md5_db`**; `isa_identified` empty and `interface_documented=n` for all 229 rows. [F]
Path distribution: `motorola/tundra/bluetooth/image` 58, `motorola/tundra/modem/image` 154, `motorola/tundra/radio` 3, `motorola/tundra/vendor/etc/camera` 3, `motorola/tundra/vendor/firmware` 10, `motorola/tundra/vendor/gpu/kbc` 1. [F]
`db_type` distribution: `CODEC` 3, `ELF64` 44, `FINGERPRINT` 8, `FIRMWARE6` 1, `UNKNOWN` 173. These are DB tags, not ISA or interface facts. [N]
## Reproduce

```bash
python3 -I -c "
import csv,collections
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Edge_30_Fusion' and x['blob_family']=='other']
print(len(r),sum(int(x['size_bytes']) for x in r),len(set(x['filename'] for x in r)),len(set(x['md5_db'] for x in r)))
print(dict(collections.Counter(x['db_path'] for x in r)))
print(dict(collections.Counter(x['db_type'] for x in r)))
print(sum(1 for x in r if x['isa_identified']),sum(1 for x in r if x['interface_documented']=='y'))
"
```

→ `229 110130589 227 175`, then the path counter above, then the db_type counter above, then `0 0`. [F]
## External cross-check and honest negatives
- Pinned vendor tree exact `radio/<filename>` hits for this family: **3**; path-prefixed/multi-build hits: **3**. The vendor tree is a public LineageOS snapshot, not proof of the exact DB build. [F] [I]
- **No payload bytes fetched or parsed**; no container layout, ISA proof or interface fact is established here. [N]
- **`db_type` labels are not functional proofs**: e.g. `CELL_WIFI_GPS_BLUETOOTH`, `WIFI_BLUETOOTH`, `DRM`, `FINGERPRINT`, `AUDIO` and `ELF64` remain DB tags. [N]
- **[OPEN]** `isa_identified` is empty for all rows; public manifests list names and hashes but no instruction-set decoding was attempted.
- **[OPEN]** `upstream-contribution/blob-database/device-inventory.csv:84` says `Qualcomm SM7250 Snapdragon 765G`; `LineageOS/lineage_wiki/_data/devices/tundra_variant1.yml:34` and `tundra_variant2.yml:34` say `Qualcomm SM8350-AC Snapdragon 888+`, and `:37` on both says `type: phone`, matching `docs/devices/motorola/Moto_G200/cdsp.md:14`/`:22`. I flag the stale cell with file:line evidence but do not edit the inventory under this docs package.

## Rule 1 correction for the lead

- Do not use the `SM7250` cell for this device hardware summary; cite the wiki and the prior correction. Family counts above are device-specific and should not be copied to siblings.
