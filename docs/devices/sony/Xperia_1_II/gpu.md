# sony Xperia_1_II (pdx215-labelled rows) — `gpu` family (7 rows / 158,896 B / 7 md5: three sibling-shared ZAP headers, two legacy SQE/GMU rows, and the payload-backed pdx203 mislabelling of `a650_gmu.bin`)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1937](https://github.com/adineo-cmd/open-device/issues/1937).

Gate −1: extends device work; `research/laptop/qualcomm-adreno-a650-fleet.md`
§4.1 (payload-backed pdx215→pdx203 attribution correction),
`research/fleet/gpu-bdwlan.md`, `Xperia_1_II/boot.md` (#1934, the contested
codename), `Xperia_1_II/tz.md` (#1940, the `Xperia_5_II` 26-row sibling),
`Xperia_10_V/gpu.md` (#1928, the a615/a630 ZAP + SQE shape) and
`research/soc/Qualcomm-SM8250-Snapdragon-865-gpu.md` are cited and reused, not
rebuilt. Gate 0: comment 7272179125 — 5 exact GitHub code-search queries,
**PARTIAL**: 2 / 0 / 0 / 0 / 64 hits; linux-firmware hash lists, public
pdx215 device/vendor trees and kernel defconfigs only, no payload decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; two public pdx215 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`,
`[M, via prior]`. No payload bytes were read or committed.

## 1. The 7 rows `[F]`

| filename | bytes | md5 | `db_type` | devices with this md5 |
|---|---:|---|---|---:|
| `a615_zap.mdt` | 6,708 | `9767ca057d012413dbfeace049a8eea2` | `ELF64` | **2** (`Xperia_1_II`, `Xperia_5_II`) |
| `a620_zap.mdt` | 6,860 | `97098b9c43d6a1b1e57238fda83c5279` | `ELF64` | **2** (same pair) |
| `a650_zap.mdt` | 7,116 | `b56d71ce556b5b1a65dbed5f14a1360a` | `ELF64` | **2** (same pair) |
| `a619_gmu.bin` | 32,768 | `9e23c52057bb573dee9ba31f1fdba4fa` | `GPU` | **26** |
| `a630_sqe.fw` | 32,264 | `df35307c61eaaf826f62bada432d47ee` | `GPU` | **15** |
| `a650_gmu.bin` | 41,548 | `a2b9504e3d1cb8686ae7fcca21a11e1a` | `AUDIO` | **14** |
| `a650_sqe.fw` | 31,632 | `353e247b2c4ea8c16c49cb31b574edc1` | `AUDIO` | **14** |

Rows / bytes / distinct md5: **7 / 158,896 / 7** `[F]`; sum check
6,708 + 6,860 + 7,116 + 32,768 + 32,264 + 41,548 + 31,632 = **158,896 B**
`[F]`, 0.0700 % of the device's 226,929,812-B slice `[F]`. All seven sit at
`sony/pdx215/vendor/firmware` `[F]`; `db_type` values are corpus columns, not
header reads `[I]`/`[N]`.

Both `AUDIO`-tagged rows are the known corpus mislabel: `a650_gmu.bin` and
`a650_sqe.fw` are GPU GMU/SQE payloads, not audio blobs `[S, via prior]`. The
same defect appears on the sibling pair in `tz.md` (#1940, where the six TZ TAs
are also filed `other`/`tz` inconsistently) `[F, via prior]`.

## 2. All 7 rows are byte-identical to the `Xperia_5_II` sibling `[F]`

`Xperia_5_II` (pdx206) has the same **26 rows** and the same **7-row GPU slice**;
all seven filenames and all seven md5s match exactly `[F]`. #1940 established
25 shared filenames and 15 md5-identical rows across the whole pair, with the
4 `cs35l41` speaker rows, the 3 boot rows, `egista.mdt`, the `touch_module_id_*`
names and `tzsecuredata.mdt` as the differing ones `[S, via prior]`. The GPU
slice is therefore **7/7 identical inside a family that is otherwise mixed**
`[I]`.

Sharing is tiered: the three `a6xx_zap.mdt` headers are sibling-only (2 devices
each), `a619_gmu.bin` is a 26-device fleet row, `a630_sqe.fw` is 15 devices and
the two `a650_*` rows are 14 devices `[F]`. The a619/a630 shape is the same
legacy a6xx GMU/SQE pair documented for SM6375 Sony devices in #1928 and
`research/fleet/gpu-bdwlan.md` `[F]`/`[S, via prior]`.

## 3. The `a650_gmu.bin` row is pdx203 content under a pdx215 path `[M, via prior]`/`[F]`

`research/laptop/qualcomm-adreno-a650-fleet.md` §4.1 proved from payload bytes
and mainline DTS that: (1) `Xperia_1_II` is **pdx203/SM8250** (Adreno 650) while
pdx215 is the **Xperia 1 III / SM8350** (Adreno 660); (2) the DB row
`Xperia_1_II | sony/pdx215 | a650_gmu.bin` contains **pdx203** firmware, matched
by the byte-identical `touch_module_id_0x83.img` in the pdx203 vendor tree; and
(3) the genuine pdx215 tree has `a660_gmu.bin` but **no** `a650_gmu.bin`
`[M, via prior]`. `device-inventory.csv` lists `Xperia_1_II` twice — `pdx203`
with SM8250 and `pdx215` with a blank `soc` — which is the source of the
crossed label `[F]`. I do not re-derive or fetch those bytes `[N]`.

This issue independently corroborates (3) at the manifest level: both public
pdx215 manifests list `a619_gmu.bin`, `a630_sqe.fw`, `a660_gmu.bin` and
`a660_sqe.fw`, and **zero** `a650_gmu.bin`/`a650_sqe.fw` entries `[S, external]`.
The corpus's seven rows nevertheless include the two a650 files, so the slice's
`db_path` prefix is not a reliable device identity for this row `[I]`/`[M, via
prior]`. Both manifests also list `a615_zap.*` and `a660_zap.*` split sets
(5 files each) but **no** `a620_zap.*` or `a650_zap.*` entries `[S, external]`,
so the captured a620/a650 ZAP headers have no public-manifest counterpart
`[I]`.

| captured corpus row | XperiaLabs pdx215 tree | TheMuppets pdx215 mk |
|---|---|---|
| `a615_zap.mdt` | `a615_zap.b00`–`.b04` + `.mdt` (5 split files) | same 5 |
| `a620_zap.mdt` | **0** | **0** |
| `a650_zap.mdt` | **0** | **0** |
| `a619_gmu.bin`, `a630_sqe.fw` | present | present |
| `a650_gmu.bin`, `a650_sqe.fw` | **0** | **0** |
| — | `a660_gmu.bin`, `a660_sqe.fw`, `a660_zap.*` (5) | same |

Both public files agree here (unlike their ADSP/CDSP disagreement in #1933 and
#1936) `[F]`/`[S, external]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/7** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched; the a650 attribution is inherited as `[M, via prior]`
  and is not re-measured here `[N]`.
- No ELF/MDT header decode, hash-segment read, signature check, ISA measurement
  or disassembly was performed `[N]`/`[U]`.
- `db_type=AUDIO` on the two a650 rows is a corpus label, not a functional role
  `[I]`/`[S, via prior]`; `ELF64` on the three ZAP rows is likewise a column
  value `[I]`.
- `soc=Qualcomm SM8250 Snapdragon 865` (`pdx203`, `soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer GPU capability independently of
  the cited payload-backed study `[U]`. The blank-`soc` `pdx215` row remains a
  contested identity `[F]`/`[U]`.

## 5. Status

`gpu` on Xperia_1_II is **present as 7 rows / 158,896 B / 7 md5**: three
sibling-only `a6xx_zap.mdt` headers, a 26-device `a619_gmu.bin`, a 15-device
`a630_sqe.fw` and the two 14-device `a650_*` rows whose `AUDIO` tag is a corpus
defect. All seven are byte-identical to `Xperia_5_II`. Prior art identifies the
`a650_gmu.bin` row as pdx203 content filed under a pdx215 path, and both public
pdx215 manifests corroborate the absent a650 files. Byte-level claims are
inherited as `[M, via prior]`; no new payload analysis was performed.
