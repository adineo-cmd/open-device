# xiaomi Redmi_10S — `cdsp` family: verified absent (0 rows), MTK co-processors under `other`

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1846](https://github.com/adineo-cmd/open-device/issues/1846).

Gate −1: extends the device-stub pattern; `research/mediatek/rosemary-census.md`
(MT6785 Helio G95, MTK SCP/SSPM/VPU), #1843 (`Redmi_10S/adsp.md`: MTK absence
class) and #1850/#1778 (0-row absence decomposition) are cited and reused, not
rebuilt. Gate 0: comment 7252857490, decision **PARTIAL** — 5 exact GitHub
code-search queries returned this repo's research and noise; no source reports
a CDSP blob for this device.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **structurally absent** from this device's census slice: **0 rows
out of 89**. The 89 rows are `other` 80 · `boot` 5 · `wifi` 2 · `modem` 1 ·
`bt` 1 — no `cdsp`, `adsp`, `tz`, `gpu` or `modem.bNN` rows. The hardware is
MT6785 Helio G95 (`research/mediatek/rosemary-census.md`, `[F, via prior
research]`), so Qualcomm CDSP PIL grammar (`cdsp.mdt` + `cdsp.bNN` +
`cdspr.jsn`) does not apply `[I]`.

## 2. MTK compute/co-processor substitutes `[F]`

| file | bytes | md5 prefix | path (all `other`/UNKNOWN) |
|---|---:|---|---|
| `scp.img` | 2,330,624 | `981608d9eef7…` | `xiaomi/rosemary/radio` |
| `sspm.img` | 663,552 | `cc1936008c5c…` | `xiaomi/rosemary/radio` |
| `cam_vpu1.img` | 1,150,976 | `83f59efcd513…` | `xiaomi/rosemary/radio` |
| `cam_vpu2.img` | 12,165,120 | `0ac03a8f024d…` | `xiaomi/rosemary/radio` |
| `cam_vpu3.img` | 143,360 | `06d0f9975829…` | `xiaomi/rosemary/radio` |
| `audio_dsp.img` | 1,404,928 | `506d942e1a2d…` | `xiaomi/rosemary/radio` |

These six are the compute-ish filenames in the slice `[F]`. The rosemary
census documents MTK's SCP (system control processor), SSPM (system security
platform manager) and camera VPU firmware `[F, via prior research]`. None
matches the lab's `cdsp` grammar, so all stay under `other` `[F]`; no container
or ISA claim is made for any of them `[U]`.

## 3. Local payload absence `[N]`

0 of the 89 rows have a byte-identical local payload by md5 in `data-fetch/`
(only `instantnoodle` and `larry` trees are local) `[F]`. No payload was fetched
or parsed in this issue `[N]`.

## 4. Honest negatives `[U]`

- 0/89 is a database-census fact; the device has co-processors, but their
  firmware travels under MTK names outside this family's grammar `[N]`/`[I]`.
- No ELF class, ISA, program-header count or signature claim is made for any
  substitute; all structure is `[U]`.
- `db_type=UNKNOWN` on all six rows is a corpus tag, not a container fact `[I]`.
- Whether a future taxonomy would file `scp.img`/`sspm.img` under `cdsp` is
  `[U]`; this doc follows the current matrix taxonomy.

## 5. Status

`cdsp` on Redmi_10S is **verifiably absent** from the corpus: 0/89 rows, MT6785
silicon, with the MTK co-processor substitutes enumerated and left under
`other`. The deliverable is the device-level absence verdict; no bytes were
fetched or committed.
