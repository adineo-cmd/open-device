# xiaomi Redmi_Note_8 — `cdsp` family: verified absent (0 rows)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1891](https://github.com/adineo-cmd/open-device/issues/1891).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_Note_8/gpu.md` (#1892,
this device's 28-row / 5-family slice), `adsp.md` (#1888, the four `.mdt`
false-positive guards), `bt.md` (#1890), `Redmi_Note_7_Pro/cdsp.md` (#1882,
vendor-list contrast) and `research/cdsp-fleet/census.md` are cited and reused,
not rebuilt. Gate 0: comment 7255467222 — 5 exact GitHub code-search queries,
decision **PARTIAL**; three zero/near-zero counts.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 28**
`[F]`. The 28 rows total **143,544,144 B** and partition as `boot` 4 · `wifi` 12 ·
`gpu` 5 · `modem` 1 · `other` 6 `[F]`. No `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or
`cdspr.jsn` row is present, and no filename contains `cdsp` `[F]`.

Four `.mdt` rows are explicit false positives of other families `[F]`/`[I]`:
`ipa_fws.mdt` (7,020 B, modem), `a610_zap.mdt` (6,860 B, GPU shader ZAP),
`goodixfp.mdt` (7,260 B, Goodix fingerprint) and `fpctzappfingerprint.mdt`
(7,260 B, FPC fingerprint TZ app) — the same set documented in `adsp.md` (#1888).

## 2. External lists vs corpus coverage `[S, external]`/`[I]`

GitHub code search found vendor proprietary-file lists containing `cdsp.bNN`
entries for other Xiaomi devices (`wayne`, `jasmine_sprout`, `whyred`) and a
ginkgo porting guide mentioning CDSP `[S, external]`. Those are evidence that
the platform class exists in vendor drops, not that this corpus slice extracted
it. The slice reached boot, Wi-Fi (`cpp_firmware`), GPU, IPA and touch/fingerprint
files but no CDSP row `[F]`; the gap is a **coverage artefact**, not a hardware
absence `[I]`. `research/cdsp-fleet/census.md` documents the canonical 23-file
CDSP grammar from 64 devices `[S, via prior]`; none of it appears here `[F]`.

## 3. Local payload check `[F]`/`[I]` and honest negatives `[N]`/`[U]`

- 1/28 rows have a local md5 match — `a630_gmu.bin` (32,768 B) in the
  `enchilada` tree — but it is GPU microcode, not CDSP `[F]`/`[I]`, #1888.
  27/28 rows have no local match `[F]`.
- No container, ELF, hash-table, signature or ISA claim is made for any row
  `[N]`/`[U]`; the inventory `soc` cell is blank `[F]`, so no silicon claim is
  available `[U]`.
- No bytes were fetched or committed.

## 4. Status

`cdsp` on Redmi_Note_8 is **verifiably absent** from the 28-row census slice,
with four documented `.mdt` false positives and an honest 1/28 unrelated local
match. Deliverable is the device-level census-absence verdict; no hardware
claim is made.
