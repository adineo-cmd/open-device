# Samsung Galaxy_Tab_S6_LTE (gta4xl, SM-P615 Tab S6 Lite LTE) — `modem` family (2 rows / 48,575,696 B)

Analysis date: 2026-12-01. Analyst: OC-1 (`100milionseek`), issue [#508](https://github.com/adineo-cmd/open-device/issues/508).
Gate 0: comment 7287763505 (PARTIAL, 2026-11-30). Gate −1: `docs/devices/samsung/Galaxy_Tab_S6_LTE/cdsp.md` (#1126) identifies `modem.bin`/`modem_debug.bin` as the Exynos 9611's own modem, not Qualcomm PIL; cited, not re-derived.

Inputs: `upstream-contribution/blob-database/coverage-matrix.csv`, `device-inventory.csv`, `site/data/device-types.csv`, `docs/devices/samsung/Galaxy_Tab_S6_LTE/cdsp.md`, public LineageOS wiki `gta4xl.yml` [S, external, 2026-11-30]. No payload fetched/read; no payload bytes committed.

## 1. Identity and scope `[F]`/`[S, external]`

| fact | value | source |
|---|---|---|
| DB device / codename | `samsung/Galaxy_Tab_S6_LTE` / `gta4xl` | inventory, matrix `[F]` |
| Identity correction | Actual device: **Galaxy Tab S6 Lite (LTE), SM-P615, Samsung Exynos 9611** | `cdsp.md` (#1126), wiki, `firmware/SM-P615` path `[F]`/`[S, external]` |
| Type / build variant | `tablet` / `mobile` | `site/data/device-types.csv` `[F]` |
| Device census | 49 rows / 292,501,472 B / 48 distinct md5 | coverage-matrix `[F]` |
| `modem` share | **2 rows / 48,575,696 B = 16.6070%** | coverage-matrix `[F]` |

## 2. Modem rows `[F]`

| path | filename | size B | md5 | db_type |
|---|---:|---:|---|---|
| `samsung/gta4xl/firmware/SM-P615` | `modem.bin` | 43,332,816 | `bc9050d2ad0d545b0caf8846cc9f0c79` | `UNKNOWN` |
| `samsung/gta4xl/firmware/SM-P615` | `modem_debug.bin` | 5,242,880 | `6aed75a8ef0947071573b400779b8780` | `UNKNOWN` |

Both rows live under the model-specific firmware path `samsung/gta4xl/firmware/SM-P615` `[F]`. `db_type` is `UNKNOWN` for both `[F]`.

## 3. Interpretation `[I, via prior]` / `[N]`

`cdsp.md` (#1126) already classifies these as the Exynos 9611's own modem images, not a Qualcomm PIL/MDT modem set `[F, via prior]`. I adopt that classification and do **not** claim Qualcomm modem image format, ELF/PIL segments, MBA/AMSS layout, or baseband ISA. The filenames and path are consistent with Samsung/Exynos modem packaging, but no payload bytes were read to confirm internal container format `[N]`.

## 4. Public vendor census cross-check `[F]`

The public TheMuppets `gta4xl`/`gta4xl-common` proprietary census (`data/fleet/Galaxy_Tab_S6_LTE-census.csv`, 163 rows / 131,052,053 B, sha256 `9bc367ecf76343f01f060584767b3468057665278ae1315c200c686c5db3c374`) contains no filename+size match for either modem row `[F]`. These are model firmware-partition artifacts, not `proprietary/vendor/*` blobs in those repos `[I]`. No md5 verification against public vendor blobs is possible `[N]`.

## 5. Honest negatives `[N]`/`[U]`

- No payload read; no internal modem container format, signature, compression, or ISA claim.
- No claim about cellular capability beyond the device's public LTE identity `[S, external]`.
- `modem_debug.bin` purpose is not verified from bytes; name alone is not evidence.
- `extract_status_22.2=fails` recorded, not explained `[U]`.

## 6. Reproduce

```bash
python3 -I -c "
import csv
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
w=[r for r in rows if r['device']=='Galaxy_Tab_S6_LTE' and r['blob_family']=='modem']
print(len(w),sum(int(r['size_bytes']) for r in w))
for r in w: print(r['db_path'],r['filename'],r['size_bytes'],r['md5_db'],r['db_type'])
"
```
