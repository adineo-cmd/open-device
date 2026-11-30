# motorola Moto_G_Stylus_5G — `other` family evidence note
Analysis date 2026-11-30. Analyst: OC-3 (issue #560). Input: `upstream-contribution/blob-database/coverage-matrix.csv` and the exact public sources cited below. No payload bytes fetched.
Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved. Existing `Moto_G_Stylus_5G/cdsp.md` is prior art, not re-derived here.
## Prior art — cited, not re-derived
- `Moto_G_Stylus_5G/cdsp.md` — same-device prior art (12 rows), does not cover other. [F cited]
- `Moto_G84_5G/other.md`, `Moto_G10/other.md`, `Moto_G30/other.md`, `Moto_G_Power/other.md` — sibling other templates; cited only. [F cited]
- Public device tree `LineageOS/android_device_motorola_denver@lineage-24.0` manifests: `proprietary-files.txt` 295 lines (header `denver_global S2RE32.29-16-1-5-19`), `proprietary-firmware.txt` 19 lines, `lineage.dependencies` 6 lines → `android_device_motorola_sm6375-common`. [F external]
- Public vendor tree `TheMuppets/proprietary_vendor_motorola_denver@bfa91ad4bd8a1a15cc9eee1091e5bc14e784fe56` = 3,175 blobs / 154,935,275 B. [F external]
- Public wiki `_data/devices/denver.yml`: `:12` `codename: denver`, `:13` `cpu: Kryo 460`, `:19` `gpu: Qualcomm Adreno 619`, `:25` `models: [XT2131-1]`, `:33` `release: 2021-06-14`, `:36` `soc: Qualcomm SM4350 Snapdragon 480`, `:39` `type: phone`. [F external]
## Verdict
`Moto_G_Stylus_5G` has **89 `other` rows / 41,585,049 B**, **89 distinct filenames**, **84 distinct `md5_db`**; `isa_identified` empty and `interface_documented=n` for all 89 rows. [F]
Path distribution: `motorola/denver/bluetooth/image` 12, `motorola/denver/modem/image` 43, `motorola/denver/radio` 3, `motorola/denver/vendor/etc` 2, `motorola/denver/vendor/etc/camera` 3, `motorola/denver/vendor/firmware` 25, `motorola/denver/vendor/gpu/kbc` 1. [F]
`db_type` distribution: `CODEC` 5, `ELF64` 16, `FIRMWARE6` 1, `NFC` 3, `UNKNOWN` 64. These are DB tags, not ISA or interface facts. [N]
`blob_subfamily` distribution: `audio` 5, `camera` 4, `media` 16, `misc` 61, `nfc` 3. [F]
## Reproduce
```bash
python3 -I -c "
import csv,collections
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Moto_G_Stylus_5G' and x['blob_family']=='other']
print(len(r),sum(int(x['size_bytes']) for x in r),len(set(x['filename'] for x in r)),len(set(x['md5_db'] for x in r)))
print(dict(collections.Counter(x['db_path'] for x in r)))
print(dict(collections.Counter(x['db_type'] for x in r)))
print(dict(collections.Counter(x['blob_subfamily'] for x in r)))
print(sum(1 for x in r if x['isa_identified']),sum(1 for x in r if x['interface_documented']=='y'),sum(1 for x in r if x['sha256_if_listed']))
"
```
→ `89 41585049 89 84`, then the path counter above, then the `db_type` counter above, then the `blob_subfamily` counter above, then `0 0 0`. [F]
## External cross-check and honest negatives
- Pinned vendor tree exact `radio/<filename>` hits and DB-path-prefixed hits are printed by the second block below; `proprietary/<filename>` hits are also counted there. The vendor tree is a public LineageOS snapshot, not proof of the exact DB build. [F] [I]
```bash
python3 -I -c "
import csv,subprocess
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Moto_G_Stylus_5G' and x['blob_family']=='other']
paths=subprocess.check_output(['gh','api','repos/TheMuppets/proprietary_vendor_motorola_denver/git/trees/bfa91ad4bd8a1a15cc9eee1091e5bc14e784fe56?recursive=1','--jq','.tree[] | select(.type==\"blob\") | .path'],text=True).splitlines()
names={x['filename'] for x in r}
prefixes={'/'.join(x['db_path'].split('/')[2:]) for x in r if len(x['db_path'].split('/'))>2}
print(sum(1 for q in paths if q.startswith('radio/') and q.split('/')[-1] in names))
print(sum(1 for q in paths if any(q.startswith(p+'/') for p in prefixes)))
print(sum(1 for q in paths if q.startswith('proprietary/') and q.split('/')[-1] in names))
"
```
→ exact / prefixed / proprietary = `3 / 17 / 20`. No payload bytes are fetched or parsed. [F]
- **No payload bytes fetched or parsed**; no container layout, ISA proof or interface fact is established here. [N]
- **`db_type` labels are not functional proofs**: `ELF64`, `MODEM`, `CELL`, `BLUETOOTH`, `FINGERPRINT`, `WIFI_BLUETOOTH`, `NFC`, `UNKNOWN` etc. remain DB tags. [N]
- **[OPEN]** `isa_identified` is empty for all 89 rows; public manifests list names and hashes but no disassembly was performed.
- **[OPEN]** `upstream-contribution/blob-database/device-inventory.csv:59` SoC cell is EMPTY and count/size mirror cells are EMPTY with `in_count_csv=n`/`in_sizes_csv=n`, while the matrix has 353 rows / 758,872,095 B. Wiki `:36` gives `Qualcomm SM4350 Snapdragon 480` and cdsp.md already reports SM4350/holi; no shared inventory edit is made here. Verified publicly in RULE 1 comment `7275193634` before edits.
## Rule 1 correction for the lead
- Keep 353 matrix rows / 758,872,095 B separate from 3,175 public-tree blobs / 154,935,275 B; family counts are device-specific and must not be copied to siblings. Treat the empty inventory cells as data hygiene and the `denver` codename as distinct from the SM4350 SoC.
