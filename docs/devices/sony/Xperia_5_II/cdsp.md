# sony Xperia_5_II (pdx206) — `cdsp` family: verified absent (0 rows), twelve `.mdt` guards and userspace-only public manifests

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1954](https://github.com/adineo-cmd/open-device/issues/1954).

Gate −1: extends device work; `Xperia_1_II/cdsp.md` (#1936, the same twelve
`.mdt` guards), `Xperia_1_V/cdsp.md` (#1945, three guards and userspace-only
manifests), `Xperia_5_II/adsp.md` (#1951, this device's 26-row identity),
`research/cdsp-fleet/census.md` (23-file canonical grammar) and
`research/fleet/other-gpu-compute.md` (`COMPUTE` is the corpus's `cdsp`-only
label) are cited and reused, not rebuilt. Gate 0: comment 7276054461 — 4 exact
GitHub code-search queries, **PARTIAL**: 16 / 0 / 0 / 0 hits; public
device/vendor manifests only, no CDSP firmware payload or decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; three public pdx206 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 26** `[F]`.
The 26 rows total **226,947,936 B** and partition as `other` 12 · `gpu` 7 ·
`boot` 4 · `wifi` 1 · `modem` 1 · `tz` 1 `[F]`. No filename contains `cdsp`,
and no `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or `cdspr.jsn` row exists `[F]`.
No `COMPUTE` `db_type` exists — the corpus's `cdsp`-only label (880 of 940
fleet `cdsp` rows) `[F]`/`[S, via prior]`. All 12 Sony devices in the corpus
have zero `cdsp` rows `[F]`.

This device carries **twelve `.mdt` rows**, the largest guard set in the recent
Sony batch, matching the pdx203-labelled sibling's twelve (#1936) `[F]`/`[S,
via prior]`:

| filename | bytes | family | guard role |
|---|---:|---|---|
| `a615_zap.mdt` | 6,708 | `gpu` | Adreno shader ZAP |
| `a620_zap.mdt` | 6,860 | `gpu` | Adreno shader ZAP |
| `a650_zap.mdt` | 7,116 | `gpu` | Adreno shader ZAP |
| `egista.mdt` | 7,516 | `other` | fingerprint TA |
| `ipa_fws.mdt` | 7,276 | `modem` | IPA header (not CDSP) |
| `ipa_uc.mdt` | 7,116 | `other` | IPA header |
| `tzhdcp.mdt` | 7,720 | `tz` | TZ TA |
| `tzsecuredata.mdt` | 7,720 | `other` | TZ TA |
| `tzsuntory.mdt` | 7,720 | `other` | TZ TA |
| `tztpm.mdt` | 7,720 | `other` | TZ TA |
| `tzwidevine.mdt` | 7,720 | `other` | TZ TA |
| `tzwvcpybuf.mdt` | 7,720 | `other` | TZ TA |

None is CDSP-named, so there is no `cdsp` false positive to correct `[I]`.
The canonical 23-file CDSP grammar in `research/cdsp-fleet/census.md` appears
on no Sony device `[S, via prior]`.

## 2. Public manifests: a three-way CDSP-support split `[S, external]`/`[N]`

| public file @ HEAD | lines | `cdsp` lines | `cdsprpc` | firmware payload |
|---|---:|---:|---:|---:|
| `XperiaLabs/device_sony_pdx206` `proprietary-files.txt` (31,306 B) | 700 | **0** | 0 | 0 |
| `TheMuppets/proprietary_vendor_sony_pdx206` `pdx206-vendor.mk` (99,768 B) | 689 | **0** | 0 | 0 |
| `danhancach/vendor_sony_pdx206` `pdx206-vendor.mk` (314,307 B) | 2,285 | **8** | 4 | 0 |

The third-party manifest lists only userspace support: `cdsprpcd`,
`vendor.qti.cdsprpc-service.rc`, `libcdsp_default_listener.so`, `libcdsprpc.so`
and `libsysmon_cdsp_skel.so` at `lib`/`lib64` `[S, external]`. Neither it nor
the two shorter manifests lists `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or
`cdspr.jsn` `[N]`. This is the same userspace-only shape as pdx215 (#1936) and
pdx234 (#1945), but here the two short public manifests omit even the support
files `[S, via prior]`/`[I]` — manifest completeness varies by drop, so this
is not proof of hardware absence `[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/26** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM8250 Snapdragon 865` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer CDSP capability `[U]`.
- No ELF/MDT hash-segment, signature or ISA inspection was performed `[N]`;
  `db_type=ELF64` on the twelve rows is a corpus column `[I]`.
- No claim about why neither the corpus nor any manifest reaches CDSP firmware
  `[U]`.

## 4. Status

`cdsp` on Xperia_5_II is **verifiably absent** from the 26-row census slice — a
further confirmation of the all-12-Sony zero. Twelve `.mdt` rows are guarded as
GPU/fingerprint/IPA/TZ headers, and public manifests list only CDSP userspace
support (8 lines in the fullest drop, 0 in two others). Deliverable is the
device-level census-absence verdict; no hardware claim is made.
