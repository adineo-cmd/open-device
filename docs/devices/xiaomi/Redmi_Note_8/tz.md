# xiaomi Redmi_Note_8 — `tz` family: verified absent (0 rows)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1895](https://github.com/adineo-cmd/open-device/issues/1895).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_8/tz.md` (#1868, the
fleet-wide absence study and depth argument), `Redmi_Note_7_Pro/tz.md` (#1886,
depth-control triangle), `Redmi_Note_8/gpu.md` (#1892, the
`fpctzappfingerprint.mdt` fingerprint-TA guard), `research/fleet/other-fingerprint.md`
and `research/qualcomm/docs/trustzone-census.md` are cited and reused, not
rebuilt. Gate 0: comment 7255660225 — 5 exact GitHub code-search queries,
decision **PARTIAL**; one zero count, the rest wiki/tracker/script noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. Verdict `[F]`/`[N]`

`tz` is **absent** from this device's census slice: **0 rows out of 28**
`[F]`. The 28 rows total **143,544,144 B** and partition as `boot` 4 · `wifi` 12 ·
`gpu` 5 · `modem` 1 · `other` 6 `[F]`. No filename matches the nine-file Qualcomm
secure-world chain (`abl`, `xbl`, `tz`, `hyp`, `keymaster`, `cmnlib`, `cmnlib64`,
`devcfg`, `uefisecapp`) or the MTK pair (`tee.img`, `gz.img`) `[F]`.

Four `.mdt` rows could be misread as secure-world files by a substring search;
all are explicitly other families `[F]`/`[I]`:

- `ipa_fws.mdt` (7,020 B, `modem`) — IPA firmware header (#1884/#1893);
- `a610_zap.mdt` (6,860 B, `gpu`) — Adreno shader ZAP (`.zapfw` binding, #1874);
- `goodixfp.mdt` (7,260 B, `other`) — Goodix fingerprint TZ app;
- `fpctzappfingerprint.mdt` (7,260 B, `gpu`) — FPC fingerprint TZ app
  (`research/fleet/other-fingerprint.md`, #1892).

Per #1778's taxonomy this is **cause B** — no secure-world file extracted — with
zero residue `[F, via prior]`/`[I]`; it is neither MTK naming (`tee.img`/`gz.img`)
nor a partial chain mislabelled `[F]`.

## 2. Depth context `[S, via prior]`/`[I]`

`Redmi_8/tz.md` (#1868) established that blank `tz` counts in this Xiaomi cohort
are extraction-depth artefacts, not silicon facts, with the 34-device cause-B
list and an empty cause-C set. `Redmi_Note_7_Pro/tz.md` (#1886) refined this into
a three-device triangle: identical five-name boot sets followed by disjoint
slice-specific extras, none reaching a secure-world file. This device shares
four boot filenames with both siblings (`boot.img`, `recovery.img`, `dtbo.img`,
`vbmeta.img`), lacks their `unsparse_super_empty.img`, and adds Wi-Fi CPP,
GPU/modem MDT and touch/fingerprint files — still no secure-world image
`[F]`/`[I]`. No documented extractor policy is claimed `[U]`.

## 3. Local payload check `[F]`/`[I]` and honest negatives `[N]`/`[U]`

- 1/28 rows have a local md5 match — `a630_gmu.bin` (32,768 B) in the
  `enchilada` tree — but it is GPU microcode, not a secure-world image
  `[F]`/`[I]`, #1888. 27/28 rows have no local match `[F]`.
- **Census depth is not a silicon fact**: the hardware may have a secure world;
  this extract did not reach it `[N]`/`[I]`.
- No ELF program headers, hashes, signatures or magic bytes were inspected
  `[N]`/`[U]`; no bytes were fetched or committed.

## 4. Status

`tz` on Redmi_Note_8 is **verifiably absent** from the 28-row census slice,
with four documented `.mdt` false-positive guards and a sibling depth-control
context. Deliverable is the device-level census-absence verdict; no hardware
claim is made.
