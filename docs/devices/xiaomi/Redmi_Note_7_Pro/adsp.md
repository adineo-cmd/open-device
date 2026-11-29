# xiaomi Redmi_Note_7_Pro — `adsp` family: verified absent (0 rows)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1879](https://github.com/adineo-cmd/open-device/issues/1879).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_Note_7_Pro/tz.md` (#1886,
this device's 10-row / 4-family slice), `boot.md` (#1880), `Redmi_8/adsp.md`
(#1861, sibling boot-only absence), `Redmi_4A/adsp.md` and
`Redmi_K60_Pro/adsp.md` (#1870) are cited and reused, not rebuilt. Gate 0:
comment 7254789919 — 5 exact GitHub code-search queries, two zero counts, the
rest other-device vendor lists/dumps; decision **PARTIAL**.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. Verdict `[F]`/`[N]`

`adsp` is **absent** from this device's census slice: **0 rows out of 10**
`[F]`. The 10 rows total **142,697,259 B** and partition as `boot` 5 · `gpu` 3 ·
`modem` 1 · `other` 1, at `xiaomi/violet/radio` (5) and
`xiaomi/violet/vendor/firmware` (5) `[F]`.

A keyword scan over the 10 filenames found only false positives for ADSP
markers: `a612_zap.mdt` and `ipa_fws.mdt` are `.mdt` split-image headers of
other families (GPU shader ZAP and IPA firmware), and `tas2563_uCDSP.bin` is a
TAS2563 audio-amplifier coefficient blob whose `uCDSP` substring is not an ADSP
firmware `[F]`/`[I]`. No `adsp.bNN`, `adspr.jsn`, `misound_*` or `bm2n` file is
present `[F]`.

The inventory records `xiaomi/Redmi_Note_7_Pro (violet)` with 10 rows and a
blank SoC cell `[F]`; the corpus supplies no silicon identification `[U]`. The
verdict is a **census absence**, not a hardware claim `[I]` — consistent with
the sibling-depth study in `tz.md` (#1886), where five shared boot filenames are
followed by disjoint, slice-specific extras (GPU/modem/audio here, ADSP on
`Mi_10T_5G`), neither reaching a secure-world file `[S, via prior]`/`[I]`.

## 2. Local payload check `[F]`/`[I]`

A recursive md5 scan of `data-fetch/` found **1/10** corpus md5s locally:
`a630_sqe.fw` (32,136 B) matches
`data-fetch/enchilada/tree_firmware/a630_sqe.fw` `[F]`. This is a GPU shader
firmware, not an ADSP file; it does not alter the `adsp` absence verdict `[I]`.
The other 9/10 rows have no local match `[F]`.

## 3. Honest negatives `[N]`/`[U]`

- No container, ELF, ISA or signature claim is made for any row `[U]`; the one
  local match is an md5 identity only `[F]`/`[I]`.
- No claim is made about ADSP hardware presence on this device — only that this
  corpus slice reaches no ADSP file `[N]`/`[U]`.
- No bytes were fetched or committed.

## 4. Status

`adsp` on Redmi_Note_7_Pro is **verifiably absent** from the 10-row census
slice. Deliverable is the device-level census-absence verdict with a documented
false-positive guard and an honest 1/10 unrelated local-payload match; no
hardware claim is made.
