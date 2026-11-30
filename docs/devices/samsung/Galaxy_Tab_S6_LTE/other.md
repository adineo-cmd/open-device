# Samsung Galaxy_Tab_S6_LTE (gta4xl, SM-P615 Tab S6 Lite LTE) — `other` family (41 rows / 31,449,324 B)

Analysis date: 2026-12-01. Analyst: OC-1 (`100milionseek`), issue [#508](https://github.com/adineo-cmd/open-device/issues/508).
Gate 0: comment 7287763505 (PARTIAL, 2026-11-30). Gate −1: `docs/devices/samsung/Galaxy_Tab_S6_LTE/cdsp.md` (#1126) provides the Exynos 9611 identity correction and is cited.

Inputs: `upstream-contribution/blob-database/coverage-matrix.csv`, `device-inventory.csv`, `site/data/device-types.csv`, `docs/devices/samsung/Galaxy_Tab_S6_LTE/cdsp.md`, public LineageOS `gta4xl.yml`, `android_device_samsung_gta4xl/proprietary-files.txt`, and TheMuppets `gta4xl`/`gta4xl-common` vendor trees [S, external, 2026-11-30/2026-12-01]. No payload fetched/read except public vendor blobs fetched for hash verification only; no payload bytes committed.

## 1. Identity and scope `[F]`/`[S, external]`

| fact | value | source |
|---|---|---|
| DB device / codename | `samsung/Galaxy_Tab_S6_LTE` / `gta4xl` | inventory, matrix `[F]` |
| Actual identity | **Galaxy Tab S6 Lite (LTE), SM-P615, Samsung Exynos 9611** | `cdsp.md` (#1126), wiki, `firmware/SM-P615` path `[F]`/`[S, external]` |
| Type / build variant | `tablet` / `mobile` | `site/data/device-types.csv` `[F]` |
| Device census | 49 rows / 292,501,472 B / 48 distinct md5 | coverage-matrix `[F]` |
| `other` share | **41 rows / 31,449,324 B = 10.7519%** | coverage-matrix `[F]` |
| `db_type` | `UNKNOWN` 39, `AUDIOAMP` 2 | coverage-matrix `[F]` |

## 2. Row groups `[F]`

| group | rows | bytes | path(s) | public vendor md5 match |
|---|---:|---:|---|---|
| SM-P615 firmware partition | 5 | 13,014,424 | `samsung/gta4xl/firmware/SM-P615` | 0/5 (not in TheMuppets proprietary trees) |
| PLMN/config | 5 | 38,102 | `samsung/gta4xl/vendor/etc` | 5/5 `[F]` |
| Wi-Fi/SLSI config+firmware | 3 | 2,301,234 | `samsung/gta4xl/vendor/etc/wifi` | 3/3 `[F]` |
| Vendor firmware misc | 28 | 16,095,564 | `samsung/gta4xl/vendor/firmware` | 28/28 `[F]` |

Total public-vendor md5 matches: **36/41** rows matched by filename+size+md5 against blobs fetched from `TheMuppets/proprietary_vendor_samsung_gta4xl` and `..._gta4xl-common` `[F]`. The 5 unmatched rows are the SM-P615 firmware-partition files (`cm.bin`, `keystorage.bin`, `sboot.bin`, `uh.bin`, `up_param.bin`) which are not present in those `proprietary/*` vendor trees `[F]`.

## 3. Notable rows `[F]`

- **Firmware partition (SM-P615):** `cm.bin` 7,340,032, `keystorage.bin` 8,192, `sboot.bin` 4,194,304, `uh.bin` 284,056, `up_param.bin` 1,187,840. Names suggest Samsung bootchain/keystore/param roles `[I]`, but no payload bytes were read and no role claim is verified `[N]`.
- **PLMN deltas:** `plmn_delta*.bin`, `plmn_se13.bin` under `vendor/etc`; all 5 md5-match public TheMuppets `gta4xl` vendor repo `[F]`.
- **SLSI Wi-Fi:** `mx140.bin`, `mx140_t.bin`, `slsi_reg_database.bin` under `vendor/etc/wifi`; md5-match `gta4xl-common` `[F]`. These are SLSI/WLAN artifacts by path/name `[I]`; no format parse performed `[N]`.
- **Audio/DSP/amp:** `AP*_AUDIO_SLSI*.bin`, `CP_AUDIO_SLSI_SEA.bin`, `SoundBoosterParam.bin`, `calliope_*.bin`, `dax_param.bin`, `dbmd8_va_*.bin`, `spkamp.bin`; `cs35l41-dsp1-spk-prot*.bin` are the only rows typed `AUDIOAMP` `[F]`.
- **Camera/ISP:** `fimc_is_lib.bin`, `fimc_is_rta.bin`, `setfile_4ha.bin`, `setfile_5e9.bin`, `mfc_fw.bin` `[F]`.
- **NPU/vision kernels:** `kernel_bin_enf/inception/mfb/mobile_vgg/nfd.bin` `[F]`; function not verified from bytes `[N]`.
- **CC/firmware blobs:** `CC_DRAM_CODE_FLASH.bin`, `CC_DTCM_CODE_FLASH.bin`, `CC_ITCM_CODE_FLASH.bin` `[F]`.

## 4. Public vendor census `[F]`

`data/fleet/Galaxy_Tab_S6_LTE-census.csv` covers 163 proprietary blobs / 131,052,053 B from `TheMuppets/proprietary_vendor_samsung_gta4xl` (58 blobs) and `..._gta4xl-common` (105 blobs), fetched 2026-12-01 via GitHub git-blobs API with size+SHA-1 verification; csv sha256 `9bc367ecf76343f01f060584767b3468057665278ae1315c200c686c5db3c374`. This public census is larger than the 41-row `other` matrix slice and includes many non-matrix vendor blobs; matrix-vs-vendor is a layer difference, not a contradiction `[I]`.

## 5. Honest negatives `[N]`/`[U]`

- No payload bytes read/committed; no decompilation, signature verification, or ISA claim.
- `UNKNOWN` db_type for 39 rows is preserved as-is from matrix `[F]`; I do not promote types without byte evidence.
- The 5 SM-P615 firmware-partition rows are not publicly md5-verifiable from TheMuppets proprietary trees in this session `[N]`.
- The device's DB name is misleading (Tab S6 LTE vs actual Tab S6 Lite LTE SM-P615) — identity correction is documented in `cdsp.md` and repeated here `[F, via prior]`.
- `extract_status_22.2=fails`; upstream count 49 equals matrix rows, but public vendor proprietary trees contain 163 files — different artifact scopes `[F]`/`[I]`.

## 6. Reproduce

```bash
python3 -I -c "
import csv,collections
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
w=[r for r in rows if r['device']=='Galaxy_Tab_S6_LTE' and r['blob_family']=='other']
print(len(w),sum(int(r['size_bytes']) for r in w))
print(collections.Counter(r['db_type'] for r in w))
"
```
