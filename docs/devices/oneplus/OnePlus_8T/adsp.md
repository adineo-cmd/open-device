# OnePlus_8T — `adsp` family (structural absence)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1510](https://github.com/adineo-cmd/open-device/issues/1510), titled
"verify absence".

Gate −1: extends the device-stub pattern; the OnePlus_8 `tz` and `other` work
(#1508, #1507) and the fleet-level ADSP docs are cited, not rebuilt. Gate 0:
comment 7245448638, decision **PARTIAL** — 8 exact GitHub code-search queries;
kernel defconfigs (`kebab_defconfig`) and community porting docs show the
hardware has an ADSP, while queries for the exact payload filenames
(`adsp.mdt`, `adsp.b00`) on this device return zero.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 rows,
123 devices). Stdlib Python 3 with `python3 -I`, `csv`/`collections` only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Corpus absence `[F]`

| property | value |
|---|---|
| `OnePlus_8T` / `adsp` rows | **0** |
| rows with `filename` containing `adsp` (any family) | **0** |
| total `OnePlus_8T` rows | 106 |
| families present | `other` 98 / `boot` 4 / `gpu` 3 / `modem` 1 |
| `soc` on all 106 rows | Qualcomm SM8250 Snapdragon 865 |

No `adsp.mdt`, `adsp.bNN`, `adsp_dtb.*`, or any other `adsp`-named file appears
on this device. The absence is in the corpus, not in the hardware: public
`kebab_defconfig` enables ADSP support `[F]`.

## 2. Sibling contrast `[F]`

| device | SoC | `adsp` rows | filenames | unique md5 | bytes |
|---|---|---:|---:|---:|---:|
| OnePlus_8T | SM8250 | **0** | 0 | 0 | 0 |
| OnePlus_8 | SM8250 | 22 | 22 | 22 | 15,996,414 |
| OnePlus_8_Pro | SM8250 | 22 | 22 | 22 | 15,996,414 |
| OnePlus_9R | SM8250 | **0** | 0 | 0 | 0 |

OnePlus_8 and OnePlus_8_Pro have **identical** `(filename, size, md5)` triple
sets for their 22 ADSP rows `[F]`. OnePlus_9R, like OnePlus_8T, has zero ADSP
rows. The absence therefore tracks the *dump/coverage* of these two
SM8250 devices, not the SoC generation `[I]`.

None of the 22 OnePlus_8 ADSP md5 values appears anywhere in the 106-row
OnePlus_8T census, under any family `[F]`.

## 3. Twin-device coverage `[F]`

OnePlus_8T and OnePlus_9R each have 106 rows with the same family mix
(98/4/3/1). They share 99/106 `(family, filename, size, md5)` triples; the 7
differences are four boot images (`boot.img`, `dtbo.img`, `recovery.img`,
`vbmeta.img`) and three small `other` files (`calibrationOutput_uw.bin`,
`distortion_result.bin`, `gfp9678.mdt`), each with device-specific md5s `[F]`.
Both devices lack ADSP rows.

## 4. Honest negatives `[N]` / `[U]`

- **Structural absence proven**: zero rows and zero filenames in the corpus
  `[F]`. This is a census gap, not proof the ADSP hardware or its firmware is
  absent from the physical device `[N]`/`[I]`.
- No OnePlus_8T payload tree is on disk, so no direct firmware image can be
  checked `[N]`. Whether an `adsp.mdt` exists in an unindexed firmware build
  is `[U]`.
- Kernel defconfigs show ADSP *support* compiled for `kebab` (OnePlus_8T), but
  a driver config is not evidence that a particular blob was shipped `[I]`.

## 5. Status

`adsp` on OnePlus_8T is **absent from the corpus** (0 rows), with the absence
explained as a coverage difference against same-SoC siblings that carry 22
identical ADSP rows. The deliverable is an honest-negative absence proof; no
container, ISA or interface facts are asserted.
