# sony Xperia_1_V (pdx234) — `cdsp` family: verified absent (0 rows), both public manifests list only CDSP userspace support

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1945](https://github.com/adineo-cmd/open-device/issues/1945).

Gate −1: extends device work; `Xperia_10_V/cdsp.md` (#1927, the three-`.mdt`
guard set), `Xperia_1_II/cdsp.md` (#1936, the 12-guard superset),
`Xperia_1_V/adsp.md` (#1942, this device's 69-row identity),
`research/cdsp-fleet/census.md` (23-file canonical grammar) and
`research/fleet/other-gpu-compute.md` (`COMPUTE` is the corpus's `cdsp`-only
label) are cited and reused, not rebuilt. Gate 0: comment 7274196281 — 4 exact
GitHub code-search queries, **PARTIAL**: 4 / 0 / 0 / 0 hits, public pdx234
manifests only; no CDSP firmware payload or decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; two public pdx234 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 69** `[F]`.
The 69 rows total **470,583,271 B** and partition as `adsp` 45 · `other` 14 ·
`boot` 5 · `gpu` 4 · `wifi` 1 `[F]`. No filename contains `cdsp`, and no
`cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or `cdspr.jsn` row exists `[F]`. No
`COMPUTE` `db_type` exists — the label the corpus uses only for `cdsp`
payloads (880 of 940 fleet `cdsp` rows) `[F]`/`[S, via prior]`. All 12 Sony
devices in the corpus have zero `cdsp` rows `[F]`.

Three `.mdt` rows could be misread as CDSP by extension/type; all are
attributed to other families `[F]`/`[I]`:

| filename | bytes | family | role |
|---|---:|---|---|
| `CAMERA_ICP.mdt` | 5,484 | `other` | camera image-control processor header |
| `a740_zap.mdt` | 4,044 | `gpu` | Adreno shader ZAP |
| `evass.mdt` | 5,404 | `other` | EVA/audio header (`Xperia_10_V/cdsp.md` #1927 guard) |

Unlike the 12 headers on `Xperia_1_II` (#1936) or the 3 on `Xperia_10_V`
(#1927), this device has only 3 guards and none is TZ-named `[F]`. The
canonical 23-file CDSP grammar in `research/cdsp-fleet/census.md` appears on no
Sony device `[S, via prior]`.

## 2. Both public manifests list userspace-only CDSP support `[S, external]`/`[N]`

`XperiaLabs/device_sony_pdx234/proprietary-files.txt` @ HEAD (96,006 B, 2,490
lines) has **9** `cdsp`-matching lines `[S, external]`:

```
# CDSP
vendor/bin/cdsprpcd
vendor/etc/init/vendor.qti.cdsprpc-service.rc
vendor/lib/libcdsp_default_listener.so
vendor/lib/libcdsprpc.so
vendor/lib/libsysmon_cdsp_skel.so
vendor/lib64/libcdsp_default_listener.so
vendor/lib64/libcdsprpc.so
vendor/lib64/libsysmon_cdsp_skel.so
```

`pa-sony-sm8550/vendor_sony_pdx234/pdx234-vendor.mk` @ HEAD (127,613 B, 1,825
lines) has **5** `cdsp` lines — the `.rc`, `libcdsp_default_listener`,
`libcdsprpc`, `libsysmon_cdsp_skel` and `cdsprpcd` variable names `[S,
external]`. Neither lists `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or `cdspr.jsn`
`[S, external]`/`[N]`. The richer device-tree manifest shows the same
userspace-only shape as pdx215/pdx225/pdx235 (#1936, #1909, #1927) `[S, via
prior]`, and both public manifests agree here (unlike their ADSP/CDSP
disagreements on pdx215) `[F]`/`[I]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/69** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer CDSP capability `[U]`.
- No ELF/MDT hash-segment, signature or ISA inspection was performed `[N]`;
  `db_type=ELF64` on the three rows is the corpus's own column `[I]`.
- No claim about why neither the corpus nor either manifest reaches CDSP
  firmware `[U]`.

## 4. Status

`cdsp` on Xperia_1_V is **verifiably absent** from the 69-row census slice — a
further confirmation of the all-12-Sony zero. Both public pdx234 manifests list
only CDSP userspace support (9 and 5 lines) and no firmware payload; three
`.mdt` false-positive guards are documented. Deliverable is the device-level
census-absence verdict; no hardware claim is made.
