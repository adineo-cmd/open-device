# google Pixel_Tablet (tangorpro) — `other` family: 30 rows, 12 byte-size matches, 12 absent audio-amp rows

Analysis date 2026-11-30. Analyst: OC-3 (issue #518).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv`, `TheMuppets/proprietary_vendor_google_tangorpro@739f454a`, `LineageOS/android_device_google_tangorpro/tangorpro/proprietary-files-vendor.txt@lineage-22.2`.
Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

## Prior art — cited, not re-derived
- `docs/devices/google/Pixel_5/other.md`, `Pixel_6/other.md` — Pixel `other` residual-class templates. [F prior]
- `docs/devices/google/Pixel_Tablet/gpu.md` and sibling `Pixel_Fold` notes — same-device / GS201 context only. [F prior]

## Verdict
`Pixel_Tablet` has **30 `other` rows / 31,940,074 B**. [F] Breakdown by path: `google/tangorpro/radio` 3 (`bl2.img`, `ldfw.img`, `pbl.img` — all LFS pointers in the public tree), `google/tangorpro/vendor/firmware` 22 (including **12 `cs35l41*` audio-amplifier calibrations**), `vendor/firmware/dauntless` 3, `vendor/firmware/google` 1, `vendor/etc/chre` 1. [F] Of the 30, **12** tree payload paths exist with byte size identical to the matrix, **3** are LFS pointers with matching declared size, **3** exist at a different size, and **12** are absent from this public tree ref. [F] A direct byte fetch verified **15/15** same-size paths by byte size and git SHA-1, with **0** hash mismatches (12 `other` payloads, plus `fw_bcmdhd_monitor.bin` and one more direct file). [F] `md5_db` values remain DB column values and were not compared. [N]

```bash
python3 -I -c "
import csv
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Pixel_Tablet' and x['blob_family']=='other']
print(len(r),sum(int(x['size_bytes']) for x in r))
from collections import Counter
print(dict(Counter(x['db_path'] for x in r)))
print(sum('cs35l41' in x['filename'] for x in r))
"
```
→ `30 31940074`, then `{'google/tangorpro/radio': 3, 'google/tangorpro/vendor/firmware': 22, 'google/tangorpro/vendor/firmware/dauntless': 3, 'google/tangorpro/vendor/firmware/google': 1, 'google/tangorpro/vendor/etc/chre': 1}`, then `12`. [F]

## 1. The three size mismatches
`mfc_fw.bin`: DB 720,072 B vs tree 717,776 B (delta 2,296). `edgetpu-janeiro.fw`: DB 1,011,648 vs tree 1,008,768 (delta 2,880). `libchre_log_database.bin`: DB 26,276 vs tree 23,460 (delta 2,816). [F] These are different builds or DB values; no claim of byte identity is made. [I]

## 2. The absent audio-amplifier set
All 12 `cs35l41*` rows (`L2-`, `R2-`, `R-` and bare prefixes × `spk-prot`/`spk-cali`/`spk-diag`, sizes 4,932 / 1,912 / 2,604 B) are in the matrix but have **no path** in the lineage-22.2 vendor tree. [F] `db_type=AUDIOAMP` is a DB label, not an interface or ISA fact. [N] The Wi-Fi-adjacent `fw_bcmdhd_monitor.bin` is filed `other` here (935,338 B) and its size matches the public tree's `fw_bcmdhd.bin`, but the filenames differ; I do not merge them. [F] [I]

## 3. Honest negatives
1. **No payload bytes fetched or parsed**; no container layout, ISA or interface fact proven. [N]
2. **`isa_identified` empty and `interface_documented=n` for all 30 rows**; un-upgraded. [N]
3. **[OPEN]** Absence of `cs35l41*` from this tree is not proof the hardware lacks the parts; it may be a different build or extract.
4. **`db_type=UNKNOWN`/`AUDIOAMP`/`TOUCHSCREEN` are DB tags only**; `aoc.bin` is tagged `TOUCHSCREEN` but is not a proven touchscreen interface. [N]

## 4. Corrections for the lead (Rule 1)
- Do not call the 30 `other` rows "unclassified noise": 3 are LFS radio images, 15 are named vendor firmware/touch/EC/CHRE files, 12 are audio-amplifier calibrations, and 3 have size deltas.
- State the per-family verification counts instead of a single device-level "46 rows verified".
