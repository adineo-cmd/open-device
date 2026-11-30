# sony Xperia_5_V (pdx237) — `modem` family: verified absent (0 rows), three public vendor drops list only non-cellular camera/audio/video `.mbn` images

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1974](https://github.com/adineo-cmd/open-device/issues/1974).

Gate −1: extends device work; `Xperia_1_V/modem.md` (#1947, the SM6375 twin's
clean 0-row verdict), `Xperia_5_III/modem.md` (#1965, IPA-header false
positive), `Xperia_5_II/modem.md` (#1956, shared `ipa_fws.mdt` guard),
`research/fleet/qualcomm-modem-mdt-hash-attestation.md` and
`Xperia_5_V/cdsp.md` (#1972, this device's 69-row census control) are cited and
reused, not rebuilt. Gate 0: comment 7282383800 — 4 exact GitHub code-search
queries, **PARTIAL**: 0 / 3 / 1 / 0 hits; kernel defconfigs, a wiki/data CSV
and unrelated files only, no modem payload or decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; three public pdx237 vendor `.mk` files; `python3 -I`
stdlib only. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`,
`[S, external]`. No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`modem` is **absent** from this device's census slice: **0 rows out of 69** on
a 470,583,279-B slice `[F]`. The families partition as `adsp` 45 · `other` 14 ·
`boot` 5 · `gpu` 4 · `wifi` 1 `[F]`. No filename contains `modem`, `ipa_fws`,
`md1img`, `amss`, `mbn` or `mcfg`, and the slice has **0** `.mbn` rows `[F]`.

The **45** `db_type=MODEM` rows are all `bm3a68*` / `bm3a73*` audio-DSP payloads
filed under `blob_family=adsp` at `sony/pdx237/vendor/lib/rfsa/adsp` `[F]`; the
type column is a shape guess, not a cellular-modem role `[I]`. This is the
same clean absence shape as the twin's #1947 verdict: no `ipa_fws.mdt` false
positive to guard, unlike `Xperia_10_V` (#1929), `Xperia_1_II` (#1938),
`Xperia_5_II` (#1956) or `Xperia_5_III` (#1965) `[F]`/`[S, via prior]`. The
three `.mdt` rows here (`CAMERA_ICP.mdt`, `a740_zap.mdt`, `evass.mdt`) are
already guarded in `cdsp.md` (#1972) as camera/GPU/audio headers `[F, via
prior]`.

## 2. Three public pdx237 drops: nine non-cellular `.mbn` images `[S, external]`/`[I]`

| public file @ HEAD | bytes | lines | `modem.img` / `md1img` / `amss` / `ipa_fws` / `mba` / `mpss` / `modem` | `.mbn` | IPA `.rc` |
|---|---:|---:|---:|---:|---:|
| `TheMuppets/proprietary_vendor_sony_pdx237` `pdx237-vendor.mk` | 49,721 | 636 | **0 / 0 / 0 / 0 / 0 / 0 / 0** | 9 | **0** |
| `EmanuelCN/proprietary_vendor_sony_pdx237` `pdx237-vendor.mk` | 46,469 | 614 | **0 / 0 / 0 / 0 / 0 / 0 / 0** | 9 | **0** |
| `kyasu/proprietary_vendor_sony_pdx237` `pdx237-vendor.mk` | 46,603 | 614 | **0 / 0 / 0 / 0 / 0 / 0 / 0** | 9 | **0** |

The nine `.mbn` names are `CAMERA_ICP`, `a740_zap`, `evass`, `vpu20_4v`,
`vpu20_4v_unsigned`, `vpu30_4v`, `vpu30_4v_unsigned`, `vpu33_4v` and
`vpu33_4v_unsigned` — camera, GPU-ZAP, audio and video images, none a
cellular-modem payload `[S, external]`/`[I]`. All three drops therefore agree
with the corpus absence at the manifest level `[I]`; this is a leaner shape
than the twin's public trees, which had one `ipa_fws.rc` and 13 `.mbn` images
(#1947) `[S, via prior]`. Manifest coverage varies, so absence is not cellular
hardware absence `[U]`. No manifest gives sizes or md5s for these images `[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/69** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer cellular hardware `[U]`.
- No MDT hash-segment, signature, ISA or container claim `[N]`/`[U]`; `MODEM`
  and `ELF64` are corpus columns `[I]`.
- No claim about why neither the corpus nor the three manifests reach modem
  firmware `[U]`.

## 4. Status

`modem` on Xperia_5_V is **verifiably absent** from the 69-row census slice,
as on the SM6375 twin and unlike the IPA-header `modem` rows on several other
Sony devices. The 45 `MODEM`-typed rows are all `adsp`-filed audio-DSP
payloads, and all three public pdx237 drops list only nine non-cellular
camera/GPU/audio/video `.mbn` images. Deliverable is the device-level
census-absence verdict; no cellular hardware claim is made.
