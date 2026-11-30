# sony Xperia_5_III (pdx214) — `boot` family (3 rows / 125,837,312 B: 96 MiB boot + 24 MiB dtbo + 8 KiB vbmeta)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1961](https://github.com/adineo-cmd/open-device/issues/1961).

Gate −1: extends device work; `Xperia_10_V/boot.md` (#1925, exact shape twin),
`Xperia_10_IV/boot.md` (#1907), `research/fleet/boot-dtb.md` (byte-verified
`dt_table` and AVB layers), `research/fleet/boot-family-spec.md` (boot/DTB/AVB
fleet laws), `Xperia_5_V/boot.md` (#1970) and `Xperia_5_III/adsp.md` (#1960,
this device's 43-row identity) are cited and reused, not rebuilt. Gate 0:
comment 7278094557 — 4 exact GitHub code-search queries, **PARTIAL**: 0 / 2 /
1 / 0 hits; unrelated catalogs, Sailfish profiles and HTML only, no boot-image
decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; four public pdx214 files; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 3 rows `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `boot.img` | 100,663,296 | `dc22de709c35c0e88e176a6d3d63bc1d` | `BOOT` | `sony/pdx214/radio` | **1** |
| `dtbo.img` | 25,165,824 | `b0337c9f3a31fbc22460d3e8f24b9043` | `DTB` | `sony/pdx214/radio` | **1** |
| `vbmeta.img` | 8,192 | `06b5e5c2ebc37dbf285e108d85cd291f` | `AVB` | `sony/pdx214/radio` | **1** |

Sum check 100,663,296 + 25,165,824 + 8,192 = **125,837,312 B** `[F]`, 91.3945 %
of the device's 137,685,863-B slice `[F]`. The sizes are 96 MiB / 24 MiB /
8 KiB. Fleet-wide the 96-MiB `boot.img` size occurs on 53 rows / 53 devices,
the 24-MiB `dtbo.img` size on 72 rows / 72 devices, and the 8-KiB `vbmeta.img`
size on 94 rows / 93 devices `[F]`. All three md5s are corpus-unique to this
device `[F]`. `interface_documented=n` and blank ISA/SHA-256 columns are corpus
metadata, not header reads `[I]`/`[N]`.

## 2. Exact-shape cohort and the zero-md5 law `[F]`/`[I]`

Exactly `{boot.img, dtbo.img, vbmeta.img}` and no other boot filename occurs on
**6 devices**: `Edge_20`, `Edge_2021`, `Nord_200`, `Xperia_10_IV` (pdx225),
`Xperia_10_V` (pdx235) and this device (pdx214) `[F]`. #1907 and #1925
established the Sony three-device subset and its all-distinct md5s `[S, via
prior]`; I reverify all three shapes and md5s independently `[F]`:

| device | boot.md5 | dtbo.md5 | vbmeta.md5 |
|---|---|---|---|
| `Xperia_10_V` | `579d4f10…` | `00ea77d2…` | `a4ae2495…` |
| `Xperia_10_IV` | `bcc88077…` | `a769104a…` | `c7e4d8be…` |
| `Xperia_5_III` | `dc22de70…` | `b0337c9f…` | `06b5e5c2…` |

Same 3 filenames, same 3 sizes, **0/3 shared md5s** across the Sony trio `[F]`.
By contrast the same devices' `adsp` rows are 6/6 identical across pdx214 and
pdx235 (#1960/#1924) — family-selective sharing `[I]`. Prior byte work verified
the Android boot header, `dt_table` container and AVB layers fleet-wide
(`boot-dtb.md`, `boot-family-spec.md`) `[S, via prior]`/`[M, via prior]`; I
apply no new header, signature, patch-level or root-of-trust claim to the
pdx214 rows `[N]`/`[U]`.

## 3. Four public pdx214 files: boot partitions are unlisted `[S, external]`/`[N]`

| public file @ HEAD | lines | `boot.img` / `dtbo.img` / `vbmeta.img` |
|---|---:|---:|
| `BYZYB/android_vendor_sony_pdx214` `pdx214-vendor.mk` | 2,486 | **0 / 0 / 0** |
| `faust93/android_device_sony_pdx214` `extract.log` | 2,894 | **0 / 0 / 0** |
| `TheMuppets/proprietary_vendor_sony_pdx214` `pdx214-vendor.mk` | 838 | **0 / 0 / 0** |
| `sonyxperiadev/device-sony-pdx214` `device.mk` | 93 | **0 / 0 / 0** |

All four public files list vendor firmware but no radio/boot partitions `[S,
external]`/`[N]`. This is the same absence seen in #1925's pdx235 manifests
`[S, via prior]`; the corpus radio slice is not mirrored there `[I]`. No boot
image size or hash is given by the manifests, so no cross-check is possible
`[U]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/3** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM8350 Snapdragon 888` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer boot-chain hardware `[U]`.
- No Android boot-header parse, `dt_table` decode, AVB descriptor parse,
  signature check or kernel/DTB content claim `[N]`/`[U]`; prior structural
  findings remain `[S, via prior]` only.

## 5. Status

`boot` on Xperia_5_III is **present as 3 rows / 125,837,312 B** in the familiar
96 MiB / 24 MiB / 8 KiB shape, corpus-unique to this device. It joins a
six-device exact-shape cohort and a Sony trio whose three rows are all
md5-distinct despite identical geometry, while `adsp` rows are byte-identical
across two of those devices. Four public pdx214 files list no boot partitions.
Deliverable is the filing-level census; byte-level and boot-chain claims remain
`[U]`.
