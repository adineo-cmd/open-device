# xiaomi Redmi_Note_8 — `adsp` family: verified absent (0 rows)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1888](https://github.com/adineo-cmd/open-device/issues/1888).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_Note_8/gpu.md` (#1892,
this device's 28-row / 5-family slice), `Redmi_Note_7_Pro/adsp.md` (#1879,
sibling ADSP absence), `Redmi_8/adsp.md` (#1861) and
`research/laptop/sharing-clusters.csv` are cited and reused, not rebuilt. Gate 0:
comment 7255271179 — 5 exact GitHub code-search queries, decision **PARTIAL**;
three zero/near-zero counts, the rest porting docs.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. Verdict `[F]`/`[N]`

`adsp` is **absent** from this device's census slice: **0 rows out of 28**
`[F]`. The 28 rows total **143,544,144 B** and partition as `boot` 4 · `wifi` 12 ·
`gpu` 5 · `modem` 1 · `other` 6, at `xiaomi/ginkgo/radio` (4) and
`xiaomi/ginkgo/vendor/firmware` (24) `[F]`.

A filename scan found **0** matches for `adsp`, `dsp`, `bm2n` or `misound` `[F]`.
Four `.mdt` rows are explicit false positives, all of other families `[F]`/`[I]`:

- `a610_zap.mdt` (6,860 B, `gpu`) — Adreno shader ZAP (`.zapfw` binding, #1874);
- `fpctzappfingerprint.mdt` (7,260 B, `gpu`) — FPC fingerprint TZ app
  (`other-fingerprint.md`, #1892);
- `goodixfp.mdt` (7,260 B, `other`) — Goodix fingerprint app;
- `ipa_fws.mdt` (7,020 B, `modem`) — IPA firmware header (#1884).

No `adsp.bNN`, `adspr.jsn` or `misound_*` file is present `[F]`.

## 2. Local payload check `[F]`/`[I]` and honest negatives `[N]`/`[U]`

- 1/28 rows have a local md5 match — `a630_gmu.bin` (32,768 B) is byte-identical
  to `data-fetch/enchilada/tree_firmware/a630_gmu.bin` `[F]`. It is GPU
  microcode, not ADSP; it does not alter the absence verdict `[I]`.
- 27/28 rows have no local md5 match `[F]`.
- The inventory `soc` cell is blank `[F]`; no container, ELF, ISA or signature
  claim is made for any row `[U]`, and no claim is made about ADSP hardware
  presence — only that this corpus slice reaches no ADSP file `[N]`/`[I]`.
- No bytes were fetched or committed.

## 3. Status

`adsp` on Redmi_Note_8 is **verifiably absent** from the 28-row census slice,
with explicit `.mdt` false-positive guards and an honest 1/28 unrelated local
match. Deliverable is the device-level census-absence verdict; no hardware
claim is made.
