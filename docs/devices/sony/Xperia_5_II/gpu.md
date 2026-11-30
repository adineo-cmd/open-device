# sony Xperia_5_II (pdx206) — `gpu` family (7 rows / 158,896 B / 7 md5: three sibling-shared ZAP headers, two legacy SQE/GMU rows, and a genuine SM8250 `a650_gmu.bin`)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1955](https://github.com/adineo-cmd/open-device/issues/1955).

Gate −1: extends device work; `Xperia_1_II/gpu.md` (#1937, the identical
7-row slice and the payload-backed pdx215→pdx203 mislabel of `a650_gmu.bin`),
`research/laptop/qualcomm-adreno-a650-fleet.md` §4.1, `Xperia_10_V/gpu.md`
(#1928), `research/fleet/gpu-bdwlan.md`,
`research/soc/Qualcomm-SM8250-Snapdragon-865-gpu.md` and
`Xperia_5_II/adsp.md` (#1951, this device's 26-row identity) are cited and
reused, not rebuilt. Gate 0: comment 7276317665 — 4 exact GitHub code-search
queries, **PARTIAL**: 2 / 16 / 0 / 14 hits; linux-firmware hash lists and
public pdx206 manifests only, no GPU payload decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; three public pdx206 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`,
`[M, via prior]`. No payload bytes were read or committed.

## 1. The 7 rows `[F]`

| filename | bytes | md5 (prefix) | `db_type` | devices with this md5 |
|---|---:|---|---|---:|
| `a615_zap.mdt` | 6,708 | `9767ca05` | `ELF64` | **2** (`Xperia_1_II`, `Xperia_5_II`) |
| `a619_gmu.bin` | 32,768 | `9e23c520` | `GPU` | 26 |
| `a620_zap.mdt` | 6,860 | `97098b9c` | `ELF64` | **2** (same pair) |
| `a630_sqe.fw` | 32,264 | `df35307c` | `GPU` | 15 |
| `a650_gmu.bin` | 41,548 | `a2b9504e` | `AUDIO` | 14 |
| `a650_sqe.fw` | 31,632 | `353e247b` | `AUDIO` | 14 |
| `a650_zap.mdt` | 7,116 | `b56d71ce` | `ELF64` | **2** (same pair) |

Rows / bytes / distinct md5: **7 / 158,896 / 7** `[F]`; sum check
6,708 + 6,860 + 7,116 + 32,768 + 32,264 + 41,548 + 31,632 = **158,896 B**
`[F]`, 0.0700 % of the device's 226,947,936-B slice `[F]`. All seven sit at
`sony/pdx206/vendor/firmware` `[F]`. `ELF64`/`GPU`/`AUDIO` are corpus columns,
not header reads `[I]`/`[N]`. The two `AUDIO`-tagged rows are the known corpus
mislabel: `a650_gmu.bin` and `a650_sqe.fw` are GPU GMU/SQE payloads, not audio
blobs `[S, via prior]`.

Fleet shape: `a619_gmu.bin` has 24 rows / 24 devices / **1 md5** (32,768 B);
`a650_gmu.bin` 14/14/**1 md5** (41,548 B); `a650_sqe.fw` 14/14/**1 md5**
(31,632 B); `a630_sqe.fw` 51 devices / 7 md5; `a615_zap.mdt` 27 devices / 18
md5; `a620_zap.mdt` 7 devices / 3 md5; `a650_zap.mdt` 11 devices / 4 md5
`[F]`. The three Sony-unique ZAP md5s are the only rows in this slice shared
with exactly one other device `[F]`.

## 2. All 7 rows are byte-identical to the pdx215-labelled sibling `[F]`

`Xperia_1_II` has the same **26 rows** and the same seven GPU filenames, sizes
and md5s; all **7/7** GPU rows are identical `[F]`. #1937 documented this from
the other side `[S, via prior]`. #1940 established 25 shared filenames and 15
md5-identical rows across the whole pair, with four `cs35l41` speaker rows,
three boot rows, `egista.mdt`, touch-image names and `tzsecuredata.mdt` as the
differing ones `[S, via prior]`. So GPU is maximally conserved while those
families split — the family-selective sharing law from #1928/#1934 `[I]`.

## 3. The `a650` rows are genuine here, not a codename mislabel `[M, via prior]`/`[F]`

`research/laptop/qualcomm-adreno-a650-fleet.md` §4.1 proved from payload bytes
that `a650_gmu.bin` and `touch_module_id_0x83.img` are pdx203/SM8250 content
mislabelled under the pdx215 path on `Xperia_1_II` `[M, via prior]`. Here the
inventory states `build_codename=pdx206` and
`soc=Qualcomm SM8250 Snapdragon 865` (`soc_source=builds.csv`) `[F]`, so the
same `a650_gmu.bin`/`a650_sqe.fw`/`a650_zap.mdt` rows are consistent with the
documented SM8250 part `[I]`. No new byte-level claim is made: the md5s match
the sibling corpus rows `[F]`, and prior payload work supplies the part-number
reading `[M, via prior]`. I do not assign GPU capability, frequency or driver
support `[U]`.

## 4. Three public manifests show a capture split `[S, external]`/`[I]`

| token @ HEAD | XperiaLabs `proprietary-files.txt` (31,306 B, 700 lines) | TheMuppets `pdx206-vendor.mk` (99,768 B, 689 lines) | `danhancach/vendor_sony_pdx206` `pdx206-vendor.mk` (314,307 B, 2,285 lines) |
|---|---:|---:|---:|
| `a615_zap` | 5 (`.b00`–`.b04`) | 5 | 5 |
| `a619_gmu.bin` | 1 | 1 | 1 |
| `a620_zap` | 5 | 5 | 5 |
| `a630_sqe.fw` | 1 | 1 | 1 |
| `a650_gmu.bin` | **0** | **0** | **1** |
| `a650_sqe.fw` | **0** | **0** | **1** |
| `a650_zap` | **0** | **0** | 5 (`.b00`–`.b04`) |

All three manifests list the three ZAP split chains (`.b00`–`.b04`) and the
two legacy SQE/GMU files; only the third-party `.mk` lists the `a650` family
`[S, external]`. Corpus captures one `.mdt` header per ZAP stem, not the five
`.bNN` segments `[F]`/`[I]`; manifest sizes/md5s are absent, so manifest-file
byte identity is `[U]`. This is the same completeness split seen for `adsp`,
`bt`, `cdsp` and `regdb` on this device (#1951/#1953/#1954) `[S, via prior]`,
so manifest absence is not hardware absence `[I]`/`[U]`.

## 5. Honest negatives `[F]`/`[N]`/`[U]`

- **0/7** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- No GMU/SQE firmware container parse, MDT hash-segment decode, signature
  check, ISA measurement or disassembly was performed `[N]`/`[U]`; `AUDIO` is
  a mislabel in the corpus column, not an audio claim `[I]`.
- SoC label is a manifest/build fact, not a measured GPU `[F]`/`[U]`.

## 6. Status

`gpu` on Xperia_5_II is **present as 7 rows / 158,896 B / 7 md5**: three
sibling-shared ZAP headers, two legacy SQE/GMU rows and three `a650` rows that
are genuine SM8250 content here. All seven md5s match `Xperia_1_II` (#1937),
while public manifests split on whether the `a650` family is listed.
Deliverable is the filing-level census plus prior payload attribution; no new
byte-level or GPU-hardware claim is made.
