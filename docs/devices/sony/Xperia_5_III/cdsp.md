# sony Xperia_5_III (pdx214) — `cdsp` family: verified absent (0 rows), fourteen `.mdt` guards and a four-file userspace-only manifest split

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1963](https://github.com/adineo-cmd/open-device/issues/1963).

Gate −1: extends device work; `Xperia_5_II/cdsp.md` (#1954, twelve `.mdt`
guards), `Xperia_1_V/cdsp.md` (#1945, three guards), `research/cdsp-fleet/
census.md` (23-file canonical grammar), `research/fleet/other-gpu-compute.md`
(`COMPUTE` is the corpus's `cdsp`-only label) and `Xperia_5_III/adsp.md`
(#1960, this device's 43-row identity) are cited and reused, not rebuilt. Gate
0: comment 7278566451 — 4 exact GitHub code-search queries, **PARTIAL**:
2 / 0 / 0 / 0 hits; public device/vendor manifests only, no CDSP payload or
decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; four public pdx214 files; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 43**
`[F]`. The 43 rows total **137,685,863 B** and partition as `other` 22 · `gpu`
7 · `adsp` 6 · `boot` 3 · `wifi` 3 · `modem` 1 · `tz` 1 `[F]`. No filename
contains `cdsp`, and no `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*`, `cdspr.jsn` or
`COMPUTE` `db_type` exists `[F]`. Fleet-wide there are 940 `cdsp` rows, 880 of
them `COMPUTE` `[F]`; no Sony device has a `cdsp` row `[F]`/`[S, via prior]`.

This device carries **fourteen `.mdt` rows**, the largest guard set in the
Sony batches, five distinct sizes (6,708 / 6,868 / 7,108 / 7,312 / 8,068 B)
`[F]`:

| family | filenames | bytes each |
|---|---|---:|
| `gpu` | `a615_zap.mdt`, `a660_zap.mdt` | 6,708 |
| `other` | `egista.mdt` | 7,108 |
| `other` | `evass-lt.mdt`, `evass.mdt`, `vpu20_1v.mdt`, `vpu20_2v.mdt`, `vpu20_4v.mdt` | 8,068 |
| `modem` | `ipa_fws.mdt` | 6,868 |
| `other` | `yupik_ipa_fws.mdt` | 6,868 |
| `tz` | `tzhdcp.mdt` | 7,312 |
| `other` | `tzsecuredata.mdt`, `tzsuntory.mdt`, `tztpm.mdt` | 7,312 |

None is CDSP-named, so there is no CDSP false positive to correct `[I]`.
`evass`/`vpu20` are vision/video processor headers and `yupik_ipa_fws` an IPA
header by filename taxonomy only; no TA role or MDT hash-segment claim is made
`[U]`. The canonical 23-file CDSP grammar in `research/cdsp-fleet/census.md`
appears on no Sony device `[S, via prior]`.

## 2. Four public pdx214 drops: a four-way CDSP-support split `[S, external]`/`[I]`

| public file @ HEAD | lines | `cdsp` | `cdsprpc` | firmware payload |
|---|---:|---:|---:|---:|
| `BYZYB/android_vendor_sony_pdx214` `pdx214-vendor.mk` | 2,486 | **5** | 3 | 0 |
| `faust93/android_device_sony_pdx214` `extract.log` | 2,894 | **8** | 4 | 0 |
| `TheMuppets/proprietary_vendor_sony_pdx214` `pdx214-vendor.mk` | 838 | 0 | 0 | 0 |
| `sonyxperiadev/device-sony-pdx214` `device.mk` | 93 | 0 | 0 | 0 |

The two full drops list only userspace support: `cdsprpcd`,
`vendor.qti.cdsprpc-service.rc`, `libcdsp_default_listener.so`, `libcdsprpc.so`
and `libsysmon_cdsp_skel.so` at `lib`/`lib64` `[S, external]`. The two shorter
drops list none `[N]`. None of the four lists `cdsp.bNN`, `cdsp.mdt`,
`cdsp_dtb.*` or `cdspr.jsn` `[N]`. This is the same userspace-only shape seen
on pdx206 (#1954), pdx215 (#1936) and pdx234 (#1945) `[S, via prior]`; with
four drops the completeness split is sharper, so manifest absence is not
hardware absence `[I]`/`[U]`. No sizes or md5s are given in any manifest `[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/43** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM8350 Snapdragon 888` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer CDSP capability `[U]`.
- No MDT hash-segment, ELF, signature or ISA inspection was performed `[N]`;
  `db_type=ELF64` on the fourteen rows is a corpus column `[I]`.
- No claim about why neither corpus nor any manifest reaches CDSP firmware
  `[U]`.

## 4. Status

`cdsp` on Xperia_5_III is **verifiably absent** from the 43-row census slice —
a further confirmation of the all-Sony zero. Fourteen `.mdt` rows are guarded
as GPU/fingerprint/vision/IPA/TZ headers, and public pdx214 drops give a
four-way support-only split (5 and 8 lines in the two full drops, 0 in the two
short ones). Deliverable is the device-level census-absence verdict; no
hardware claim is made.
