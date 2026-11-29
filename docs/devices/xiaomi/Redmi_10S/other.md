# xiaomi Redmi_10S — `other` family (80 rows / 23,918,468 B, MTK residual catch-all)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1849](https://github.com/adineo-cmd/open-device/issues/1849).

Gate −1: extends the device-stub pattern; `research/mediatek/rosemary-census.md`
(MT6785 12-partition map), `research/fleet/other-touch.md` (Goodix GT9886
container and md5 collapse), `research/drivers/audio.md` (aw87xxx), and
`sharing-clusters.csv` are cited and reused, not rebuilt. Gate 0: comment
7253050104, decision **PARTIAL** — 5 exact GitHub code-search queries returned
this repo's own research and noise; no device-level decomposition exists.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict and group decomposition `[F]`

`other` is **present** as the residual catch-all of this device's 89-row census:
**80 rows / 23,918,468 B**, spread over 5 `db_path` values
(`vendor/firmware` 61 rows, `radio` 9, `vendor/etc/camera` 8, `vendor/etc` 1,
`vendor/etc/smartpa_param` 1) `[F]`. `db_type` census: UNKNOWN 39 · PROXIMITY 24
· AUDIOAMP 17 `[F]`. **67 distinct md5s** across the 80 rows `[F]`; 8 md5 groups
repeat (largest: 6 GT9886 names share `bfaefcab2763…`) `[F]`.

A filename-grammar decomposition, verified by a single Python pass that sums to
80 rows and 23,918,468 B with disjoint groups `[F]`:

| group | rows | bytes | basis |
|---|---:|---:|---|
| A — MTK firmware partitions | 9 | 21,688,320 | `audio_dsp.img`, `cam_vpu1/2/3.img`, `gz.img`, `scp.img`, `spmfw.img`, `sspm.img`, `tee.img` |
| B — Goodix GT9886 panel / fingerprint | 14 | 1,236,480 | 13 `gt9886_firmware_*` + `goodix_firmware.bin`, all 88,320 B |
| C — Awinic AW8622 haptic/proximity cfg | 24 | 685,764 | `aw8622_{high,mid,low}_f0_{…}_cfg.bin` |
| D — other touch panel | 2 | 118,512 | `gt1151_default_firmware2.img`, `focaltech_ts_fw_samsung.bin` |
| E — `soc1_0` MCU connectivity pair | 2 | 145,062 | `ram_mcu_2a_1_hdr.bin` 122,712 B + `patch_mcu_2a_1_hdr.bin` 22,350 B |
| F — camera tuning | 8 | 27,314 | 5 `CFR_para_*`, 2 `para_ini_*`, `libalfpc_tuning_K7B.bin` |
| G — MT6631 FM radio | 2 | 2,120 | `mt6631_fm_v1_patch.bin` 1,028 B + `_coeff.bin` 1,092 B |
| H — misc sensor/audio parameters | 2 | 13,816 | `AW_DSP.bin` 11,724 B + `default_pd_calibration.bin` 2,092 B |

Group A alone is **90.676%** of the family bytes `[F]`; no single group is a
coherent standalone firmware family — this is a taxonomy remainder `[I]`.

## 2. MTK firmware partitions (group A) `[F, via rosemary-census.md]`

| file | bytes | md5 prefix | prior finding |
|---|---:|---|---|
| `cam_vpu2.img` | 12,165,120 | `0ac03a8f024d…` | ARM32 Thumb-2 camera VPU `VPU6` |
| `tee.img` | 2,560,000 | `6da75e38ae44…` | MTK TEE / ATF, byte-swapped `TEE `/` MTK` magic |
| `scp.img` | 2,330,624 | `981608d9eef7…` | ARM Cortex-M4 (Thumb), FreeRTOS strings |
| `audio_dsp.img` | 1,404,928 | `506d942e1a2d…` | Cadence HiFi3 (Xtensa), name-level ID |
| `gz.img` | 1,253,376 | `67e36a812f2d…` | mtk_hdr container, unsigned `unmap2` payloads |
| `cam_vpu1.img` | 1,150,976 | `83f59efcd513…` | ARM32 Thumb-2 camera VPU `VPU6` |
| `sspm.img` | 663,552 | `cc1936008c5c…` | ARM Cortex-M4 per tinysys record names |
| `cam_vpu3.img` | 143,360 | `06d0f9975829…` | VPU3 stub/placeholder payload |
| `spmfw.img` | 16,384 | `bc595bb277be…` | tiny firmware, no ISA claim |

All 9 are `db_type=UNKNOWN` and filed under `other` because the matrix taxonomy
has no MTK partition families `[F]`/`[I]`. Every ISA/container statement above
is credited from `rosemary-census.md`, not re-derived here `[I]`/`[U]`.

## 3. Goodix GT9886 set (group B) `[F, via other-touch.md]`

14 rows, all exactly 88,320 B; **7 distinct md5s** `[F]`.
`research/fleet/other-touch.md` §6/§9 byte-verified the container on an
independently fetched MTK tree: `0x100` header + 11 segment descriptors summing
to 88,064 B = 88,320 B on 14/14 files, checksum `BE16(sum(bytes[6:])) mod
2^16` `[F, via prior research]`. The six SoC-suffix names
`6781v01/6853v01/6873v01/6877v01/6885v01/6893v01` all share
`bfaefcab276398f6e369e8837b2fa2c8`; `6877af`/`6885af` share
`3e7fd375e0e9…`; the other six names are singletons `[F]`.
`gt9886_firmware_6885b0.bin` self-identifies as GT9885 in its header despite
the GT9886 filename — a filename/header disagreement documented in the touch
study `[F, via prior research]`. `goodix_firmware.bin` also self-identifies as
GT9885 `[F, via prior]`. No bytes were read for this device `[N]`; all structure
claims are transferred on the exact `(filename, size, md5)` match with the
study's 14 files `[I]`.

## 4. Awinic and remaining groups `[F]`/`[I]`

- **AW8622 (24 rows, 685,764 B)** — `PROXIMITY` tuning configs in three `f0`
  bands (`high`/`mid`/`low`) × M/Q/Z/LONG/cali/need_setup variants. Three
  LONG/cali pairs are byte-identical (`f52678da…`, `19fb9602…`, `4076deed…`)
  `[F]`; this is a configuration set, not DSP code `[I]`.
- **AW87xxx (17 rows, 1,080 B)** — `AUDIOAMP` configs, 2–142 B each; two
  `vmax` names share `fccd1558…`, and `pid_59_music_1`/`pid_59_voice_1` share
  `db2549e7…` `[F]`. `research/drivers/audio.md` documents the family; no
  container/format claim is made here `[I]`/`[U]`.
- **`soc1_0` MCU pair (2 rows)** — the two connectivity MCU files omitted from
  the `wifi-bt-combo` subfamily (`Poco_12C/boot.md` §2 and `bt.md`, reused)
  `[F, via prior research]`.
- **Camera tuning (8 rows)** — 5 identical-size `CFR_para_*` files (2,126 B
  each, three share `ed38040c…`), 2 `para_ini_*` (8,192 B each) and one 300 B
  fingerprint tuning file `[F]`; format is `[U]`.
- **FM + misc** — MT6631 FM coeff/patch (2,120 B total) and the 11,724 B
  `AW_DSP.bin` Awinic SmartPA parameter file `[F]`/`[I]`.

## 5. Local payload absence `[N]`

0/80 rows have a byte-identical local payload by md5 in `data-fetch/` (only
`instantnoodle` and `larry` trees are local) `[F]`. No payload was fetched and
no bytes are committed `[F]`.

## 6. Honest negatives `[U]`

- No ISA, container or checksum claim is made from bytes in this issue; every
  structural fact is credited from the cited studies `[I]`.
- `db_type` tags (UNKNOWN/PROXIMITY/AUDIOAMP) are corpus annotations, not
  verified payload formats `[I]`.
- Group boundaries are a device-specific filename grammar chosen for this doc;
  upstream subfamily tags are blank on all 80 rows `[F]`/`[I]`.
- Whether a future taxonomy would move the 9 MTK partitions out of `other` is
  `[U]`; this doc follows the current matrix.

## 7. Status

`other` on Redmi_10S is **present** as an 80-row / 23,918,468 B catch-all,
decomposed into 8 verified groups with 67 distinct md5s and 0 local payloads.
The MTK partition and Goodix container findings are credited from prior
research; no new bytes were fetched or committed.
