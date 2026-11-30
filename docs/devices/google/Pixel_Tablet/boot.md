# google Pixel_Tablet (tangorpro) — `boot` family: 9 rows, no local payload, two LFS sizes disagree with the matrix

Analysis date 2026-11-30. Analyst: OC-3 (issue #518).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 rows),
`LineageOS/android_device_google_tangorpro@tangorpro/proprietary-firmware.txt@lineage-22.2`,
`TheMuppets/proprietary_vendor_google_tangorpro@739f454a602d8c82ad54f1c21d11604d6e236f79`.
Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

## Prior art — cited, not re-derived
- `Pixel_Fold/boot.md` — GS201 boot singleton result and `abl.img` size partition (Pixel_Tablet 1,900,544 B). [F prior]
- `Pixel_7_Pro/boot.md` — broader boot partition context. [F prior]
- `docs/devices/google/Pixel_Tablet/gpu.md` (#1766) — same-device GPU note only. [F prior]

## Verdict
`Pixel_Tablet` has **9 boot rows / 102,080,512 B** (matrix sum), all `db_path=google/tangorpro/radio`, `db_type` as listed below, `priority=P3`, `interface_documented=n`, `isa_identified` empty for all 9. [F] The public vendor tree has LFS pointer files for **4** of these names (`abl.img`, `bl1.img`, `bl31.img`, `tzsw.img`); **5** names are absent (`boot.img`, `init_boot.img`, `dtbo.img`, `pvmfw.img`, `vbmeta.img`). [F] No payload bytes were fetched and no matrix md5 was converted or verified. [N]

| file | size (B) | md5_db | db_type | external status |
|---|---:|---|---|---|
| `abl.img` | 1,900,544 | `a45c4cba1795cc411a092cbc8e67ce29` | `UEFIBOOT` | LFS pointer; declared size 1,880,064 B, oid `d643d0e8…` |
| `bl1.img` | 12,288 | `808f13ba0822561357b261d1a32ef7a7` | `BOOT` | LFS pointer; declared size 12,288 B, oid `59bb4e90…` |
| `bl31.img` | 98,304 | `aadb6416c6ab36694affc356b4565af8` | `BOOT` | LFS pointer; declared size 98,304 B, oid `f274bcc1…` |
| `boot.img` | 67,108,864 | `8e7e88ac6ac0a15bfebe57f89e08f3a5` | `BOOT` | absent from tree at this ref |
| `init_boot.img` | 8,388,608 | `aaf9193af92a0182c1ea51cfd59a07bf` | `BOOT` | absent from tree at this ref |
| `tzsw.img` | 6,737,920 | `b68e209473cd6249dc70f2fbdb67ee21` | `BOOT` | LFS pointer; declared size 7,725,056 B, oid `b1c91ca3…` |
| `dtbo.img` | 16,777,216 | `a384b95ba06a678207611df53a60d9ca` | `DTB` | absent from tree at this ref |
| `pvmfw.img` | 1,048,576 | `ec430961062115264647c388c552c787` | `SECURITY` | absent from tree at this ref |
| `vbmeta.img` | 8,192 | `bd12139138d1767abac449388bae3b44` | `AVB` | absent from tree at this ref |

```bash
python3 -I -c "
import csv
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Pixel_Tablet' and x['blob_family']=='boot']
print(len(r),sum(int(x['size_bytes']) for x in r))
print(set(x['db_path'] for x in r),set(x['db_type'] for x in r))
"
```
→ `9 102080512`, then `{'google/tangorpro/radio'}`, then the nine `db_type` values above. [F]

## 1. Public firmware manifest and LFS metadata
`LineageOS/android_device_google_tangorpro/tangorpro/proprietary-firmware.txt@lineage-22.2` has 10 lines: one comment plus 8 image lines (`abl.img;AB`, `bl1.img;AB`, `bl2.img;AB`, `bl31.img;AB`, `gsa.img;AB`, `ldfw.img;AB`, `pbl.img;AB`, `tzsw.img;AB`) and a blank line. The vendor-tree manifest `tangorpro/proprietary-files-vendor.txt@lineage-22.2` has 382 lines and `proprietary-files.txt@lineage-22.2` has 129 lines; neither contains the boot radio images. [F] Four of the eight are in the 9-row boot family; the other four (`bl2.img`, `ldfw.img`, `pbl.img` → `other`; `gsa.img` → `tz`) are documented in their family notes. [F]

```bash
gh api 'repos/LineageOS/android_device_google_tangorpro/contents/tangorpro/proprietary-firmware.txt?ref=lineage-22.2' --jq .content | base64 -d | wc -l
python3 -I /tmp/opencode/wt518/.scratch518/verify_lfs_metadata.py
```
→ `10`; then four boot LFS records with sizes `1880064`, `12288`, `98304`, `7725056` and SHA-256 OIDs `d643d0e8…`, `59bb4e90…`, `f274bcc1…`, `b1c91ca3…`. [F]

## 2. The two LFS size mismatches
Matrix `abl.img` is **1,900,544 B** but the public LFS pointer declares **1,880,064 B** (delta 20,480 B); matrix `tzsw.img` is **6,737,920 B** but the pointer declares **7,725,056 B** (delta 987,136 B). [F] `bl1.img` and `bl31.img` sizes match exactly (12,288 B / 98,304 B). [F] The LFS SHA-256 OIDs are from a different build than the matrix md5s; no payload was fetched and no hash conversion was attempted. [N]

## 3. Honest negatives and open items
1. **No boot payload bytes fetched or parsed**; container layout, ISA and loader behavior are not proven here. [N]
2. **Five boot images are absent** from this vendor ref; the LineageOS factory-image extractor is cited but not run. [N]
3. **`interface_documented=n` and empty `isa_identified`** for all 9 rows; the note does not upgrade them to facts. [N]
4. **[OPEN]** Whether the LFS mismatch is an ASB/build difference or a DB error cannot be resolved without the factory payloads.
5. `[I]` `boot.img` 67,108,864 B and `init_boot.img` 8,388,608 B are 4096-aligned, consistent with the Pixel boot class described in `Pixel_Fold/boot.md`, but this is an inference, not a byte-level proof.

## 4. Corrections for the lead (Rule 1)
- Do not write "all boot images verified against the vendor tree." Only 4 have LFS pointers and 2 of those have different declared sizes.
- Cite `Pixel_Fold/boot.md` for the GS201 singleton/size-partition result; do not re-derive it from an incomplete local slice.
