# xiaomi Redmi_10S — `adsp` family: verified absent (0 rows), MTK DSP under `other`

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1843](https://github.com/adineo-cmd/open-device/issues/1843).

Gate −1: extends the device-stub pattern; `research/mediatek/rosemary-census.md`,
#1850 (`Redmi_10S/tz.md`: 89-row slice and MTK-naming absence class) and #1778
(`Poco_12C/tz.md`: fleet-wide zero-`tz` decomposition) are cited and reused, not
rebuilt. Gate 0: comment 7252704836, decision **PARTIAL** — 5 exact GitHub
code-search queries returned this repo's `fragmentation-half.md` and a device
tracker; no source reports an ADSP blob for this device.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; local payloads under `data-fetch/` searched by md5.
Stdlib Python 3 with `python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`adsp` is **structurally absent** from this device's census slice: **0 rows
out of 89**. The 89 rows are `other` 80 · `boot` 5 · `wifi` 2 · `modem` 1 ·
`bt` 1 — no `adsp`, `tz`, `gpu` or `cdsp` rows.

The inventory records `xiaomi/Redmi_10S (rosemary)` with 89 blob rows /
163,136,897 B and a blank SoC cell `[F]`; `research/mediatek/rosemary-census.md`
identifies the hardware as **MT6785 Helio G95** `[F, via prior research]`.
Qualcomm ADSP PIL grammar (`adsp.mdt` + `adsp.bNN` + servreg JSON, or the
FastRPC `bm2n` set) does not apply to MediaTek silicon; the 0-row result is a
silicon/category fact, not an extract-depth gap `[I]`. This places `adsp` in
the same MTK-naming absence class that #1778/#1850 proved for `tz` on both MTK
devices in the corpus `[I, via prior art]`.

## 2. The DSP files that do exist `[F]`

| file | bytes | md5 prefix | family | `db_type` | path |
|---|---:|---|---|---|---|
| `audio_dsp.img` | 1,404,928 | `506d942e1a2d…` | `other` | UNKNOWN | `xiaomi/rosemary/radio` |
| `AW_DSP.bin` | 11,724 | `a69f614197c8…` | `other` | UNKNOWN | `xiaomi/rosemary/vendor/etc/smartpa_param` |

These are the only 2 of 89 filenames containing `dsp` `[F]`. `AW_DSP.bin` is an
Awinic SmartPA parameter file, not DSP executable firmware `[I]`.
`audio_dsp.img` is MTK's audio-DSP partition; the rosemary census documents
MTK's `scp.img`/`sspm.img` co-processor set and the audio path `[F, via prior
research]`. Neither file matches the lab's `adsp` grammar, so neither is
reclassified `[F]`/`[U]`.

Other MTK co-processor partitions in the census are `scp.img` (2,330,624 B),
`sspm.img` (663,552 B) and `spmfw.img` (16,384 B), all filed under `other`
`[F]`. Deep decode of any of these files is `[U]`.

## 3. Local payload absence `[N]`

0 of the 89 rows have a byte-identical local payload by md5 in `data-fetch/`
(the only local trees are OnePlus_8 `instantnoodle` and Realme `larry`) `[F]`.
This issue makes no byte-level claim from local payloads `[N]`.

## 4. Honest negatives `[U]`

- 0/89 is a database-census fact; the device obviously has DSP hardware, but
  its firmware travels under MTK names outside this family's grammar `[N]`/`[I]`.
- No container, ELF class, ISA or signature claim is made for `audio_dsp.img`
  or any `other` row; no payload was fetched or parsed `[N]`/`[U]`.
- `db_type=UNKNOWN` on both `dsp`-named rows is a corpus tag, not a container
  determination `[I]`.
- Whether a future upstream schema would place `audio_dsp.img` under an `adsp`
  family is `[U]`; this doc follows the current matrix taxonomy.

## 5. Status

`adsp` on Redmi_10S is **verifiably absent** from the corpus: 0/89 rows, MT6785
silicon, with the DSP-named corpus rows identified and left under `other`. The
deliverable is the device-level absence verdict with the two substitute files
enumerated; no bytes were fetched or committed.
