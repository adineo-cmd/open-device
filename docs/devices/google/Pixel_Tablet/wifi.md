# google Pixel_Tablet (tangorpro) — `wifi` family: 1 `fw_bcmdhd.bin` row, file present but size differs

Analysis date 2026-11-30. Analyst: OC-3 (issue #518).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv`, `TheMuppets/proprietary_vendor_google_tangorpro@739f454a`, `LineageOS/android_device_google_tangorpro/tangorpro/proprietary-files-vendor.txt@lineage-22.2`.
Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

## Prior art — cited, not re-derived
- `Pixel_Fold/boot.md` and `Pixel_7_Pro boot/tz` notes — GS201 context only. [F prior]
- `docs/devices/google/Pixel_Tablet/gpu.md` — same-device GPU note. [F prior]
- No prior Pixel_Tablet `wifi.md` existed before this package. [F]

## Verdict
`Pixel_Tablet` has **1 `wifi` row**: `fw_bcmdhd.bin`, **936,402 B**, `md5_db=95fc422a006712359cf9f7e5fc746a26`, `db_path=google/tangorpro/vendor/firmware`, `db_type=WIFI_BLUETOOTH`, `priority=P3`, `interface_documented=n`, `isa_identified` empty. [F] The public vendor tree has `proprietary/vendor/firmware/fw_bcmdhd.bin` at **935,338 B** with git blob `cd1ac2763300cc52be92c2bb31948a5c7a0d2d23`; the manifest lists `vendor/firmware/fw_bcmdhd.bin`. [F external] The sizes differ by **1,064 B**. A direct byte fetch of the same-size paths produced `{'verified': 15, 'size_mismatch': 4}`, with this file among the 4 size mismatches; no hash conversion to the matrix md5 was attempted. [F] [N] [I]

```bash
python3 -I -c "
import csv
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Pixel_Tablet' and x['blob_family']=='wifi']
print(len(r),r[0]['filename'],r[0]['size_bytes'],r[0]['md5_db'],r[0]['db_type'])
"
```
→ `1 fw_bcmdhd.bin 936402 95fc422a006712359cf9f7e5fc746a26 WIFI_BLUETOOTH`. [F]

## 1. Trap guard and honest negatives
1. **`WIFI_BLUETOOTH` is a `db_type` label, not a proof of function**; no interface fact is claimed. [N]
2. **`fw_bcmdhd_monitor.bin` is filed `other`** in this device's matrix (935,338 B, same as the public tree's `fw_bcmdhd.bin` size); I did not merge it into the `wifi` family. [F]
3. **[OPEN]** The 1,064 B size delta indicates a different build (or DB error); resolving it requires the factory payload or the original extract.
4. No proprietary bytes fetched; record is a fact about the DB row and the public tree metadata only. [N]

## 2. Corrections for the lead (Rule 1)
- Do not report `fw_bcmdhd.bin` as "verified" from the lineage-22.2 tree; the file exists there but with a different size.
- Do not use `db_type=WIFI_BLUETOOTH` as an ISA/interface claim; the row's `interface_documented=n` stays negative.
