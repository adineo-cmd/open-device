# xiaomi Redmi_4A — `cdsp` family: verified absent (0 rows)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1855](https://github.com/adineo-cmd/open-device/issues/1855).

Gate −1: extends the device-stub pattern; #1852 (`adsp.md`: 17-row shape and
DSP-negative scan), #1853 (`boot.md`) and `wifi-cpp-firmware-family.md` are cited
and reused, not rebuilt. Gate 0: comment 7253337722, decision **PARTIAL** —
5 exact GitHub code-search queries, four of them zero.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 17**
(`wifi` 12 · `boot` 3 · `gpu` 2) `[F]`. A filename scan of all 17 rows found
**0** matches for `cdsp`, `dsp`, `mdt`, `vpu`, `npu` or `bm2n` `[F]`. No
Qualcomm CDSP PIL grammar (`cdsp.mdt` + `cdsp.bNN` + `cdspr.jsn`) appears in the
slice `[F]`.

The only compute-adjacent files are `a300_pfp.fw` (1,156 B) and `a300_pm4.fw`
(9,220 B), the Adreno 3xx GPU microcode pair documented by #1856 `[F, via prior
research]`. They are GPU shader/firmware, not a compute DSP, and remain under
`gpu` `[I]`.

## 2. Local payload absence and honest negatives `[N]`/`[U]`

- 0/17 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- 0/17 is a database-census fact; no claim is made about on-device compute DSP
  hardware or extract depth `[N]`/`[I]`. The inventory's `soc` cell is empty
  `[F]`, so no silicon argument is available `[U]`.
- No container, ELF, ISA or signature claim is made for any row `[U]`.

## 3. Status

`cdsp` on Redmi_4A is **verifiably absent** from the corpus: 0/17 rows with no
compute/DSP-named file at all, and the only compute-adjacent content is the
`gpu` microcode pair. Deliverable is the census-absence verdict; no bytes were
fetched or committed.
