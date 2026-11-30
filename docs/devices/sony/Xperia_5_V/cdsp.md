# sony Xperia_5_V (pdx237) — `cdsp` family: verified absent (0 rows), three public vendor drops list no CDSP support at all

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1972](https://github.com/adineo-cmd/open-device/issues/1972).

Gate −1: extends device work; `Xperia_1_V/cdsp.md` (#1945, the SM6375 twin's
0-row verdict and three `.mdt` guards), `Xperia_5_III/cdsp.md` (#1963,
14 `.mdt` guards), `Xperia_5_II/cdsp.md` (#1954),
`research/cdsp-fleet/census.md` (23-file canonical grammar),
`research/fleet/other-gpu-compute.md` (`COMPUTE` is the corpus's `cdsp`-only
label) and `Xperia_5_V/bt.md` (#1971, this device's 69-row census control) are
cited and reused, not rebuilt. Gate 0: comment 7281697579 — 4 exact GitHub
code-search queries, **PARTIAL**: 1 / 0 / 0 / 0 hits; one unrelated Xiaomi
proprietary-files list and no CDSP payload/decoder for pdx237.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; three public pdx237 vendor `.mk` files; `python3 -I`
stdlib only. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`,
`[S, external]`. No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 69** on a
470,583,279-B slice `[F]`. The families partition as `adsp` 45 · `other` 14 ·
`boot` 5 · `gpu` 4 · `wifi` 1 `[F]`. No filename contains `cdsp`; there is no
`cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or `cdspr.jsn` row `[F]`. No `COMPUTE`
`db_type` exists — the corpus label used on 880 of 940 fleet `cdsp` rows
`[F]`/`[S, via prior]`. All 12 Sony devices in the corpus have zero `cdsp`
rows `[F]`, continuing the all-Sony zero recorded on the twin `Xperia_1_V`
(#1945) `[S, via prior]`.

Three `.mdt` rows could be misread as CDSP by extension/`ELF64` type; all are
attributed to other families `[F]`/`[I]`:

| filename | bytes | md5 (prefix) | family | role guard |
|---|---:|---|---|---|
| `CAMERA_ICP.mdt` | 5,484 | `71e2a9da` | `other` | camera image-control processor header |
| `a740_zap.mdt` | 4,044 | `c2c264ef` | `gpu` | Adreno shader ZAP |
| `evass.mdt` | 5,404 | `cda23cbb` | `other` | EVA/audio header (`Xperia_10_V/cdsp.md` #1927 guard) |

All three have the same sizes as the twin's guards but **different md5s** on
pdx237 `[F]`; the 26-row / 25-device `CAMERA_ICP.mdt`, 14-row / 10-device
`a740_zap.mdt` and 53-row / 47-device `evass.mdt` fleets each show multiple
sizes/md5s `[F]`. The canonical 23-file CDSP grammar in
`research/cdsp-fleet/census.md` appears on no Sony device `[S, via prior]`.
`ELF64` is a corpus column, not a header read `[I]`/`[N]`.

## 2. Three public pdx237 drops: no CDSP support lines at all `[S, external]`/`[N]`

| public file @ HEAD | bytes | lines | `cdsp` / `cdsprpc` / `sysmon_cdsp` | CDSP firmware names |
|---|---:|---:|---:|---|
| `TheMuppets/proprietary_vendor_sony_pdx237` `pdx237-vendor.mk` | 49,721 | 636 | **0 / 0 / 0** | **0** |
| `EmanuelCN/proprietary_vendor_sony_pdx237` `pdx237-vendor.mk` | 46,469 | 614 | **0 / 0 / 0** | **0** |
| `kyasu/proprietary_vendor_sony_pdx237` `pdx237-vendor.mk` | 46,603 | 614 | **0 / 0 / 0** | **0** |

This differs from the twin's pdx234 trees, where `XperiaLabs/device_sony_pdx234`
`proprietary-files.txt` (96,006 B, 2,490 lines) listed **9** userspace CDSP
lines and `pa-sony-sm8550/vendor_sony_pdx234/pdx234-vendor.mk` (127,613 B,
1,825 lines) listed **5** `[S, via prior]`: public-manifest coverage varies by
drop and device, so absence here is not hardware absence `[U]`. None of the
three pdx237 files gives sizes or md5s for CDSP payloads `[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/69** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer CDSP capability `[U]`.
- No ELF/MDT hash-segment, signature or ISA inspection was performed `[N]`;
  the `ELF64` tag on the three guards is the corpus's column `[I]`.
- No claim about why neither the corpus nor the three manifests reach CDSP
  firmware `[U]`.

## 4. Status

`cdsp` on Xperia_5_V is **verifiably absent** from the 69-row census slice, as
it is on the SM6375 twin and every Sony device in this corpus. Three `.mdt`
false-positive guards are attributed to `other`/`gpu`, and all three public
pdx237 vendor drops list no CDSP lines at all. Deliverable is the device-level
census-absence verdict; no hardware claim is made.
