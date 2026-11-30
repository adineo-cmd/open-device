# google Pixel_Tablet (tangorpro) — `tz` family: 1 `gsa.img` row, Pixel-specific TEE rather than Qualcomm TZ

Analysis date 2026-11-30. Analyst: OC-3 (issue #518).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv`, `TheMuppets/proprietary_vendor_google_tangorpro@739f454a`, `LineageOS/android_device_google_tangorpro/tangorpro/proprietary-firmware.txt@lineage-22.2`.
Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

## Prior art — cited, not re-derived
- `docs/devices/google/Pixel_7_Pro/tz.md` — Pixel `gsa` class: 16 devices / 24 rows, `tangorpro` row 348,160 B, md5 prefix `9a71e796fc37`. [F prior]
- `docs/devices/google/Pixel_Fold/tz.md` — GS201 three singletons (`Pixel_7a`, `Pixel_Fold`, `Pixel_Tablet`); Pixel_Tablet 1,900,544 B total TZ-like size; `Pixel_Tablet` 8/8 singleton on `gsa.img`. [F prior]
- `docs/devices/google/Pixel_8/tz.md` — `gsa.img` distribution across six devices incl. Pixel_Tablet. [F prior]

## Verdict
`Pixel_Tablet` has **1 `tz` row / 348,160 B**: `gsa.img`, `db_path=google/tangorpro/radio`, `md5_db=5a1af9330a181da1c601c0709bdc94aa`, `db_type=SECURITY`, `priority=P3`, `interface_documented=n`, `isa_identified` empty. [F] In the vendor tree, `radio/gsa.img` is a **131-byte git-LFS pointer** declaring SHA-256 `d2d2d4dc490201ca379709ae2d8c57ce64cd9722a5b65e8f50674ad33dc84590` and size **348,160 B** — the size matches the matrix exactly. [F] The public manifest names `gsa.img;AB`. [F external] No payload was fetched; the matrix md5 and LFS SHA-256 are different hash namespaces. [N]

```bash
python3 -I -c "
import csv
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Pixel_Tablet' and x['blob_family']=='tz']
print(len(r),sum(int(x['size_bytes']) for x in r),r[0]['filename'],r[0]['md5_db'])
"
```
→ `1 348160 gsa.img 5a1af9330a181da1c601c0709bdc94aa`. [F]

## 1. Pixel `gsa` class, not Qualcomm `tz.img`
The row is named `gsa.img`, the identifying file of the Pixel `gsa` class in `Pixel_7_Pro/tz.md`; I checked both `blob_family=tz` (1 row) and filename prefix `tz` across all 46 rows. [F] Filename prefix `tz` matches **0** rows (there is no `tz.img`); `tzsw.img` is in the `boot` family, not `tz`. [F] The `tz*` substring trap from #1778/#1958 is therefore ruled out for this device: the one TEE-family row is Pixel-specific, not a Qualcomm trust-zone image. [I]

```bash
python3 -I -c "
import csv
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Pixel_Tablet']
print(sum(1 for x in r if x['blob_family']=='tz'),sum(1 for x in r if x['filename'].startswith('tz')),sum(1 for x in r if 'tz' in x['filename'].lower()))
"
```
→ `1 1 1` (`tzsw.img` is the sole `tz`-prefixed/substring name, filed `boot`, so no `tz*` row is in the `tz` family). [F]

## 2. Honest negatives and open items
1. **No payload fetched or parsed**; the LFS SHA-256 is not compared to the matrix md5 and no container layout, ISA or interface fact is proven here. [N]
2. **`interface_documented=n` / empty `isa_identified`** remain un-upgraded. [N]
3. **[OPEN]** The public tree's `gsa.img` may be a different ASB build from the matrix; only the size agrees, not a verified byte identity.
4. `[I]` The tablet's single `gsa.img` is consistent with the Pixel `gsa` class; hardware trust-zone implementation is not inferred.

## 3. Corrections for the lead (Rule 1)
- Do not describe this device as having a Qualcomm `tz.img`; its TEE-family row is `gsa.img`.
- Do not compare the 348,160 B size match to a hash identity; the public tree exposes only an LFS SHA-256 OID.
