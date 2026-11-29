# xiaomi Redmi_Note_7_Pro — `cdsp` family: verified absent (0 rows)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1882](https://github.com/adineo-cmd/open-device/issues/1882).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_Note_7_Pro/tz.md` (#1886,
this device's 10-row / 4-family slice), `boot.md` (#1880), `adsp.md` (#1879),
`bt.md` (#1881), `research/cdsp-fleet/census.md` (canonical 23-file CDSP grammar)
and `Redmi_K60_Pro/cdsp.md` (#1873) are cited and reused, not rebuilt. Gate 0:
comment 7254933104 — 5 exact GitHub code-search queries, two zero counts;
vendor `violet-vendor.mk` lists CDSP blobs for the real device, but no corpus row
does; decision **PARTIAL**.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 10**
`[F]`. The 10 rows total **142,697,259 B** and partition as `boot` 5 · `gpu` 3 ·
`modem` 1 · `other` 1 `[F]`. No `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or
`cdspr.jsn` row is present `[F]`.

Two filename substring false positives are explicitly guarded:

- `tas2563_uCDSP.bin` (28,871 B, `other`) — a TAS2563 audio amplifier
  coefficient blob; the `uCDSP` substring does not denote a Compute DSP
  firmware `[F]`/`[I]`.
- `a612_zap.mdt` (GPU shader ZAP) and `ipa_fws.mdt` (IPA firmware) are `.mdt`
  headers of other families, not `cdsp.mdt` `[F]`/`[I]`, #1879.

## 2. External vendor lists vs corpus coverage `[S, external]`/`[I]`

GitHub code search found vendor `violet-vendor.mk` makefiles (TheMuppets,
crdroid, karthik558) that list CDSP blobs for the real `violet` device
`[S, external]`. That is evidence the hardware/firmware exists in the vendor
drop, **not** that the corpus extracted it. This slice reached only bootloader,
GPU, IPA and audio files `[F]`; the CDSP rows are a **coverage gap**, not a
hardware absence `[I]`. `tz.md` (#1886) placed the device at the middle of a
three-device depth-control triangle with disjoint slice-specific extras on each
sibling; the CDSP gap fits that extraction-depth pattern `[S, via prior]`/`[I]`.

## 3. Local payload check `[F]`/`[I]` and honest negatives `[N]`/`[U]`

- 1/10 rows have a local md5 match — `a630_sqe.fw` (32,136 B) in the
  `enchilada` tree — but it is GPU shader firmware, not CDSP `[F]`/`[I]`, #1879.
- 9/10 rows have no local md5 match `[F]`.
- No container, ELF, hash-table, signature or ISA claim is made for any row
  `[N]`/`[U]`; the inventory `soc` cell is blank `[F]`, so no silicon claim is
  available `[U]`.
- No bytes were fetched or committed.

## 4. Status

`cdsp` on Redmi_Note_7_Pro is **verifiably absent** from the 10-row census
slice. External vendor lists show the blobs exist on the real device; this
corpus slice simply does not contain them. Deliverable is the device-level
census-absence verdict with false-positive guards and an honest 1/10 unrelated
local match; no hardware claim is made.
