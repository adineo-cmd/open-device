# sony Xperia_5_II (pdx206) — `adsp` family: verified absent (0 rows), with six `bm2n` files in a third-party vendor manifest and none in two public manifests

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1951](https://github.com/adineo-cmd/open-device/issues/1951).

Gate −1: extends device work; `Xperia_1_II/adsp.md` (#1933, the sibling's
0-row verdict and the six-`bm2n` device-tree guard),
`Xperia_1_V/adsp.md` (#1942, the exact 45-row `bm3a` set on pdx234/pdx235),
`Xperia_10_V/adsp.md` (#1924, six-file `bm2n` fleet) and
`research/laptop/qualcomm-adsp-bm2n-fleet.md` / `-container-header.md` /
`-variant-matrix.md` are cited and reused, not rebuilt. Gate 0: comment
7275642563 — 4 exact GitHub code-search queries, **PARTIAL**: 16 / 0 / 0 /
36 hits; public device/vendor trees and kernel defconfigs only, no ADSP payload
or decoder. A follow-up fetch of the top manifest is recorded in §2.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; three public pdx206 manifests; `python3 -I` stdlib
only. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`,
`[S, external]`. No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`adsp` is **absent** from this device's census slice: **0 rows out of 26** `[F]`.
The 26 rows total **226,947,936 B** and partition as `other` 12 · `gpu` 7 ·
`boot` 4 · `wifi` 1 · `modem` 1 · `tz` 1 `[F]`. No filename contains `adsp`,
`bm2n` or `bm3a`, and no `MODEM`-typed row exists `[F]`.

Four rows contain the substring `dsp`; all four are speaker-amplifier
calibration/protection files under `other`, not DSP payloads `[F]`/`[I]`:
`L-cs35l41-dsp1-spk-cali.bin` 1,536 B, `L-cs35l41-dsp1-spk-prot.bin` 5,160 B,
`R-cs35l41-dsp1-spk-cali.bin` 1,544 B and `R-cs35l41-dsp1-spk-prot.bin` 5,160 B
`[F]`. The `.mdt` rows (3 GPU ZAPs, `egista`, `ipa_fws`, `ipa_uc`, six TAs) are
guarded in #1939/#1936/#1940 and none is ADSP-named `[F, via prior]`.

So pdx206 joins the pdx203/pdx215 0-row cohort, distinct from the 45-row
`bm3a` set on pdx234/pdx235 (#1942, #1969) and the six-file `bm2n` fleet on
pdx225/pdx235 (#1924, #1906) `[F]`/`[S, via prior]`. Inventory lists
`soc=Qualcomm SM8250 Snapdragon 865` (`soc_source=builds.csv`) `[F]`, but no
DSP hardware inference is made `[U]`.

## 2. Three public manifests disagree about `rfsa/adsp` `[S, external]`/`[I]`

| public file @ HEAD | lines | `rfsa/adsp` lines | `bm3a` | `adsp` substring |
|---|---:|---:|---:|---:|
| `XperiaLabs/device_sony_pdx206` `proprietary-files.txt` (31,306 B) | 700 | **0** | 0 | 0 |
| `TheMuppets/proprietary_vendor_sony_pdx206` `pdx206-vendor.mk` (99,768 B) | 689 | **0** | 0 | 0 |
| `danhancach/vendor_sony_pdx206` `pdx206-vendor.mk` (314,307 B) | 2,285 | **25** | 0 | 32 |

The third-party manifest lists 25 DSP skel/library `.so` files under
`vendor/lib/rfsa/adsp/` (e.g. `capi_v2_aptX_CLHDADV_Encoder.so`,
`libapps_mem_heap.so`, `libbitml_nsp_skel.so`, `libcamera_nn_skel.so`,
`libhexagon_nn_skel.so`) plus `adsprpcd` and `libadsprpc.so` `[S, external]`.
None is a `bm2n`/`bm3a` firmware payload `[S, external]`/`[N]` — this is
**userspace/skeleton support**, not the ADSP firmware region. #1933's pdx215
device-tree manifest lists six `bm2n` files while the Muppets pdx215 vendor
`.mk` lists zero `[S, via prior]`; here all three checked pdx206 manifests
list zero `bm2n`, and only the third-party one names userspace `.so` files
`[S, external]`/`[I]`. No manifest provides sizes or md5s; no byte-level claim
is possible `[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/26** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- No `bm2n` container parse, ELF/ISA observation, signature check or load
  interface claim was applied: there is no payload to operate on `[N]`/`[U]`.
- No claim about why all three public pdx206 manifests lack DSP firmware
  while the corpus also captures none `[U]`.

## 4. Status

`adsp` on Xperia_5_II is **verifiably absent** from the 26-row census slice —
the same verdict as sibling pdx203/pdx215 (#1933). One third-party vendor
manifest names 25 `rfsa/adsp` skel/library `.so` files, but no firmware payload
appears in any manifest; capture and hardware claims remain `[U]`.
