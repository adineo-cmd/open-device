# sony Xperia_5_V (pdx237) — `gpu` family (4 rows / 149,484 B, a mainline-coherent a740 set sharing 3 of 4 md5s with its SM6375-labelled twin)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1973](https://github.com/adineo-cmd/open-device/issues/1973).

Gate −1: extends device work; `Xperia_1_V/gpu.md` (#1946, this device's twin
with the 10 → 10 → 6 → 1 sharing ladder), `Redmi_K60_Pro/gpu.md` (#1874,
mainline `a7xx_catalog.c` a740 binding), `research/fleet/gpu-mali-csffw.md`
(`sequence_manifest.bin` size class), `research/fleet/other-gpu-compute.md`
and `Xperia_5_V/cdsp.md` (#1972, the `a740_zap` guard) are cited and reused,
not rebuilt. Gate 0: comment 7282043680 — 4 exact GitHub code-search queries,
**PARTIAL**: 3 / 3 / 0 / 3 hits; public SM8550 firmware lists, pdx237 vendor
manifests and unrelated pages only, no GPU container decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; three public pdx237 vendor `.mk` files; `python3 -I`
stdlib only. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`,
`[S, external]`. No payload bytes were read or committed.

## 1. The 4 rows `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | fleet rows / devices / md5 |
|---|---:|---|---|---|---:|
| `a740_zap.mdt` | 4,044 | `c2c264ef7a8262fd86b99a8619311cb5` | `ELF64` | `sony/pdx237/vendor/firmware` | 14 / 10 / 7 |
| `a740_sqe.fw` | 76,724 | `0211fdf6aa6f523e9d392f31ffbf10a1` | `UNKNOWN` | `sony/pdx237/vendor/firmware` | 10 / 10 / 2 |
| `gmu_gen70200.bin` | 66,844 | `e7b1bad8c1b24f941e563f2c50ff03bc` | `UNKNOWN` | `sony/pdx237/vendor/firmware` | 10 / 10 / 1 |
| `sequence_manifest.bin` | 1,872 | `b55e3177412bdc498ff49884ee1603a4` | `UNKNOWN` | `sony/pdx237/vendor/gpu/kbc` | 50 / 50 / 5 |

Rows / bytes / md5 / paths: **4 / 149,484 / 4 / 2** (0.0318 % of the device's
470,583,279-B slice) `[F]`. `UNKNOWN`/`ELF64` are corpus columns, not header
reads `[I]`/`[N]`. All four names form the gen7 a740 chip entry bound by
mainline `a7xx_catalog.c` in #1874; the 1,872-B manifest is an exact a740
marker and `gmu_gen70200.bin` is the 10-device cohort's sole md5
`[S, via prior]`. No ISA, signature or container parse is performed here
`[N]`/`[U]`.

## 2. Twin control: 3 of 4 md5s identical `[F]`/`[S, via prior]`

Against `Xperia_1_V` (pdx234) the four filenames and two paths are identical,
and **3 of 4 md5s** match: `a740_sqe.fw` `0211fdf6…`, `gmu_gen70200.bin`
`e7b1bad8…`, `sequence_manifest.bin` `b55e3177…`. The sole difference is
`a740_zap.mdt`: `c2c264ef…` here versus `6ac52d8d…` on pdx234 — **both 4,044
B at `sony/pdx23x/vendor/firmware`** `[F]`/`[S, via prior]`. The twin note
(#1946) already recorded this pair and flagged the corpus `soc=Qualcomm
SM6375 Snapdragon 695` cell against public-spec SM8550-AB evidence; this note
cites that contradiction rather than re-deriving or resolving it `[S, via
prior]`/`[U]`.

The fleet ladder is unchanged: `gmu` 10 devices · `manifest` 10 · `sqe` 6 ·
`zap` 1 md5 per build; all 10 devices that carry `gmu_gen70200.bin` also carry
the other three names `[F]`/`[I]`. The pdx237 ZAP md5 is shared only with this
device, despite 14 rows / 10 devices / 7 md5s fleet-wide `[F]`. Shared GPU
generation does not imply shared build; only the md5 discriminates the twin
ZAPs `[I]`.

## 3. Three public pdx237 drops: the same 6 / 1 / 1 capture `[S, external]`/`[I]`

| public file @ HEAD | bytes | lines | `a740_zap` / `a740_sqe` / `gmu_gen70200` | `sequence_manifest` |
|---|---:|---:|---:|---:|
| `TheMuppets/proprietary_vendor_sony_pdx237` `pdx237-vendor.mk` | 49,721 | 636 | 6 / 1 / 1 | **0** |
| `EmanuelCN/proprietary_vendor_sony_pdx237` `pdx237-vendor.mk` | 46,469 | 614 | 6 / 1 / 1 | **0** |
| `kyasu/proprietary_vendor_sony_pdx237` `pdx237-vendor.mk` | 46,603 | 614 | 6 / 1 / 1 | **0** |

All three list `.b00`–`.b02`, `.elf`, `.mbn` and `.mdt` for the ZAP plus one
line each for the SQE and GMU; none lists `sequence_manifest.bin` `[S,
external]`/`[N]`. The manifest's absence is a filing/coverage difference
against the corpus's `vendor/gpu/kbc` path, not a hardware claim `[I]`/`[U]`.
No manifest gives sizes or md5s, so manifest-file byte identity is `[U]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/4** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- No MDT/ELF hash-segment, signature, ISA or KBC container claim `[N]`/`[U]`.
- The `soc` cell `Qualcomm SM6375 Snapdragon 695` `[F]` is not used to infer
  GPU hardware; the a740 naming and cohort laws are the basis `[S, via
  prior]`/`[I]`, with the documented contradiction left `[U]`.
- No claim about why the manifests omit the KBC manifest `[U]`.

## 5. Status

`gpu` on Xperia_5_V is **present as 4 rows / 149,484 B**: a mainline-coherent
a740 set with three fleet-shared md5s and a device-unique ZAP. Three of four
md5s are identical to the SM6375-labelled twin, differing only in the ZAP at
equal size and path. All three public pdx237 drops capture the ZAP chain, SQE
and GMU but omit the KBC manifest. Deliverable is the census and twin-ladder;
container and hardware claims remain `[U]`.
