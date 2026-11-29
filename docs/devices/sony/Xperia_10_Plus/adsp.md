# sony Xperia_10_Plus (mermaid / pdx201) — `adsp` family: verified absent (0 rows), vendor drops ship libraries but no `bm2n` payload

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1915](https://github.com/adineo-cmd/open-device/issues/1915).

Gate −1: extends device work; `Xperia_10/adsp.md` (#1898, absence contrast),
`Xperia_10_IV/adsp.md` (#1906, the six-row `bm2n` fleet),
`research/laptop/qualcomm-adsp-bm2n-fleet.md`,
`research/laptop/qualcomm-adsp-bm2n-container-header.md` and
`research/laptop/qualcomm-adsp-mdt-hash-attestation.md` are cited and reused,
not rebuilt. Gate 0: comment 7259451493 — 5 exact GitHub code-search queries,
decision **PARTIAL**; two zero counts and two public vendor-manifest fetches
`[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; local payloads under `data-fetch/` searched by md5.
Stdlib Python 3 with `python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`,
`[S, via prior]`, `[S, external]`. No payload bytes were read.

## 1. Verdict `[F]`/`[N]`

`adsp` is **absent** from this device's census slice: **0 rows out of 29**
`[F]`. The 29 rows total **36,307,096 B** and partition as `wifi` 13 · `gpu` 10 ·
`other` 4 · `boot` 1 · `tz` 1 `[F]`. No filename begins with `bm2n`, no path
contains `rfsa/adsp`, and no `.mdt` ADSP image appears `[F]`.

`device-inventory.csv` records `vendor=sony`, `model=Xperia_10_Plus`,
`build_codename=mermaid`, `soc=Qualcomm SDM636 Snapdragon 636`,
`soc_source=builds.csv`, `in_builds_csv=y`, `extract_status_22.2=completes`,
`blob_rows_devices_sql=29`, `total_bytes_devices_sql=36,307,096` `[F]`. So the
absence is on a *complete* 22.2-era extract, not a shallow sample `[I]` —
unlike the shallower `Xperia_10` case (#1898), where absence was a genuine
census gap `[S, via prior]`.

## 2. Vendor manifests: ADSP libraries, no `bm2n` payload `[S, external]`/`[I]`

Three public vendor manifests were fetched and counted `[S, external]`:

| repo | ref | bytes / lines | `rfsa/adsp` entries | `bm2n` entries |
|---|---|---:|---:|---:|
| `AndroidBlobs/vendor_sony_mermaid` | tag `mermaid-user-9-P-GANGES-CAF-190723-0604-1-dev-keys` | 248,644 / 1,947 | 14 | **0** |
| `lineageos-on-pdx201/proprietary_vendor_sony_pdx201` | `lineage-21` | 177,072 / 1,318 | 14 | **0** |
| `TheMuppets/proprietary_vendor_sony_mermaid` | `lineage-24.0` | 30,161 / 371 | 0 | **0** |

The first two list 14 `vendor/lib[/64]/rfsa/adsp/*.so` entries each — `libadsp_fd_skel.so`,
`libVC1Dec.so`, `libdspCV_skel.so`, `libfastcvadsp.so`,
`libsns_device_mode_skel.so`, the aptX codec, and others — plus an `adsprpcd`
daemon and ADSP RPC support `.so`s `[S, external]`. No manifest lists a
`bm2nXX.bin` container `[S, external]`. The TheMuppets drop lists one
`libmmcamera_imglib_faceproc_adspstub` (a camera stub) and no `rfsa` lines at all
`[S, external]`. So the ADSP userspace stack is present in public vendor drops,
but the six-file `bm2n` payload class that #1906 found on the SDM6375 sibling
is absent both from the corpus slice and from all three vendor lists `[I]`.

## 3. Contrast with SDM6375 siblings `[F]`/`[S, via prior]`/`[I]`

`Xperia_10_IV` (#1906) has six `bm2n06/08/12/13/14/15` rows totalling 8,873,216 B,
byte-identical to `Xperia_10_V` and `Xperia_5_III` and shared across a 25–26-device
fleet `[S, via prior]`. This device (SDM636/mermaid) has **0** `[F]`. The two are
different Qualcomm generations: SM6375 (6 nm) vs SDM636 (14 nm), and #1906's
`bm2n` family correlates with the newer generation in this corpus `[I]` — no
silicon-causation claim is made `[U]`.

`Xperia_10` (kirin) has 0 `adsp` rows and a shallow 28-row slice (#1898) `[S,
via prior]`; this device independently confirms the absence on a deeper,
"completes" extract `[I]`. The `bm2n` container header rules established on
48/48 files in `qualcomm-adsp-bm2n-container-header.md` and the separate PIL
MDT class in `qualcomm-adsp-mdt-hash-attestation.md` have nothing to operate on
here `[S, via prior]`/`[N]`.

## 4. Local payload check and honest negatives `[F]`/`[N]`/`[U]`

- **0/29** rows have byte-identical local payloads in `data-fetch/`; the local
  dumps (`instantnoodle`, `larry`, `enchilada`) contain no mermaid/pdx201 tree
  `[F]`, so the local check cannot add evidence either way `[U]`.
- No ELF parse, hash-segment decode, container-header read, signature check or
  disassembly was performed `[N]`/`[U]`.
- `db_type` values on this device (e.g. `WIFI`, `ELF64`, `BOOT`) are corpus
  columns `[I]`; no ADSP role is inferred from any of them `[U]`.
- The `soc` cell is populated `[F]`; no on-device DSP capability claim is
  derived from it `[U]`.
- No bytes were fetched or committed.

## 5. Status

`adsp` on Xperia_10_Plus is **verifiably absent** from a complete 29-row
extract. Public vendor manifests list ADSP userspace libraries but zero
`bm2n` payloads, and the device has no local payload matches. Deliverable is
the device-level census-absence verdict; all hardware and capability claims
remain `[U]`.
