# Samsung Galaxy_Tab_S6_LTE (gta4xl, SM-P615 Tab S6 Lite LTE) — `boot` family (6 rows / 212,476,452 B)

Analysis date: 2026-12-01. Analyst: OC-1 (`100milionseek`), issue [#508](https://github.com/adineo-cmd/open-device/issues/508).
Gate 0: comment 7287763505 (PARTIAL, 2026-11-30, 5 exact GitHub code-search queries). Gate −1: `docs/devices/samsung/Galaxy_Tab_S6_LTE/cdsp.md` (#1126) exists and contains the identity correction; it is cited, not re-derived.

Inputs: `upstream-contribution/blob-database/coverage-matrix.csv`, `device-inventory.csv`, `site/data/device-types.csv`, `docs/devices/samsung/Galaxy_Tab_S6_LTE/cdsp.md`, `research/fleet/boot-family-spec.md` (#829, grammar prior art), public `LineageOS/lineage_wiki _data/devices/gta4xl.yml` and `LineageOS/android_device_samsung_gta4xl` manifests [S, external, 2026-11-30]. No payload fetched/read; no payload bytes committed.

## 1. Identity and scope `[F]`/`[S, external]`

| fact | value | source |
|---|---|---|
| DB device / codename | `samsung/Galaxy_Tab_S6_LTE` / `gta4xl` | inventory, matrix `[F]` |
| Identity correction | DB name is misleading; actual device is **Galaxy Tab S6 Lite (LTE), SM-P615** | `cdsp.md` (#1126), wiki, census paths `samsung/gta4xl/firmware/SM-P615` `[F]`/`[S, external]` |
| SoC | Samsung Exynos 9611, Mali-G72 MP3 (wiki/inventory context) | wiki `[S, external]`; inventory `soc`/`soc_source` empty `[F]` |
| Type / build variant | `tablet` / `mobile` | `site/data/device-types.csv` `[F]` |
| Device census | 49 rows / 292,501,472 B / 48 distinct md5 | coverage-matrix `[F]` |
| `boot` share | **6 rows / 212,476,452 B = 72.6412%** | coverage-matrix `[F]` |
| `extract_status_22.2` | `fails`; `count_csv_total=49` | inventory `[F]` |

## 2. Boot rows `[F]`

| path | filename | size B | md5 | db_type |
|---|---:|---:|---|---|
| `samsung/gta4xl/radio` | `boot.img` | 61,865,984 | `2c68c5e1a4aa55f4adb24e5190aec9c4` | `BOOT` |
| `samsung/gta4xl/radio` | `dtbo.img` | 8,388,608 | `56557e6f7e8a93e53c0bcc79cf85b5c0` | `DTB` |
| `samsung/gta4xl/radio` | `recovery.img` | 71,106,560 | `5f18bb46e86f066c52f120f5ff4128c4` | `BOOT` |
| `samsung/gta4xl/radio` | `unsparse_super_empty.img` | 4,644 | `2661586e1e54c0b26a50028ebe25883d` | `BOOT` |
| `samsung/gta4xl/radio` | `vbmeta.img` | 4,096 | `5ee3cca39ecb2d1b5ceb9951634e7413` | `AVB` |
| `samsung/gta4xl/vendor/etc` | `recovery.img` | 71,106,560 | `5f18bb46e86f066c52f120f5ff4128c4` | `BOOT` |

Facts: 5 distinct md5 in 6 rows; `recovery.img` is the same md5 recorded at `radio` and `vendor/etc` (duplicate-path pair) `[F]`. Paths: `radio` 5, `vendor/etc` 1. `db_type`: BOOT 4, DTB 1, AVB 1 `[F]`.

## 3. Grammar / interpretation `[I, via prior]`

Per `research/fleet/boot-family-spec.md` (#829), `boot.img`/`recovery.img` are Android boot-image class rows, `dtbo.img` is a dt_table/DTBO class row, and `vbmeta.img` is AVB class; `unsparse_super_empty.img` at 4,644 B is in the sparse-stub size law range and should be treated as a sparse stub, not a boot image `[I, via prior]`. This is an Exynos/Samsung device package; I do not claim Qualcomm bootchain internals, lk/PIL behavior, or payload-verified header fields `[N]`.

## 4. Public vendor census cross-check `[F]`

I fetched all `proprietary/*` blobs from `TheMuppets/proprietary_vendor_samsung_gta4xl` and `..._gta4xl-common` (HEAD trees, 2026-12-01, size+SHA-1 verified, sha256 computed) into `data/fleet/Galaxy_Tab_S6_LTE-census.csv` (163 rows / 131,052,053 B, sha256 `9bc367ecf76343f01f060584767b3468057665278ae1315c200c686c5db3c374`). None of the 6 boot rows has a filename+size match in those vendor proprietary trees `[F]` — expected because radio/boot images are not shipped as `proprietary/vendor/*` blobs in these repos. No md5 verification against public vendor blobs is possible for this family `[N]`.

## 5. Honest negatives `[N]`/`[U]`

- No payload read; no `ANDROID!`, AVB, dt_table, or sparse-header field verified on bytes.
- No bootloader/chain-of-trust claim; no Exynos secure boot claim.
- `unsparse_super_empty.img` `db_type=BOOT` is a corpus classification observation, not a reclassification performed by reading bytes.
- Inventory SoC fields empty; Exynos 9611 identity is from wiki/cdsp.md prior art `[S, external]`/`[F, via prior]`.
- `extract_status_22.2=fails` is recorded, not explained `[U]`.

## 6. Reproduce

```bash
python3 -I -c "
import csv
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
w=[r for r in rows if r['device']=='Galaxy_Tab_S6_LTE' and r['blob_family']=='boot']
print(len(w),sum(int(r['size_bytes']) for r in w),len({r['md5_db'] for r in w}))
for r in sorted(w,key=lambda x:(x['db_path'],x['filename'])):
    print(r['db_path'],r['filename'],r['size_bytes'],r['md5_db'])
"
```
