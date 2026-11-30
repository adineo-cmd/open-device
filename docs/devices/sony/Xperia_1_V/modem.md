# sony Xperia_1_V (pdx234) — `modem` family: verified absent (0 rows), no IPA/TZ/fingerprint `.mdt` false positive either

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1947](https://github.com/adineo-cmd/open-device/issues/1947).

Gate −1: extends device work; `Xperia_1_V/adsp.md` (#1942, this device's
69-row identity), `Xperia_10_V/modem.md` (#1929, `ipa_fws.mdt` is an IPA
header), `Xperia_1_II/modem.md` (#1938), `Xperia_1_V/cdsp.md` (#1945, the
three-`.mdt` guard set) and `research/fleet/qualcomm-modem-mdt-hash-attestation.md`
are cited and reused, not rebuilt. Gate 0: comment 7274457011 — 4 exact GitHub
code-search queries, **PARTIAL**: 0 / 8 / 4 / 0 hits; public device/vendor
manifests and unrelated gadget/news pages, no modem payload or decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; two public pdx234 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`modem` is **absent** from this device's census slice: **0 rows out of 69**
`[F]`. The 69 rows total **470,583,271 B** and partition as `adsp` 45 · `other`
14 · `boot` 5 · `gpu` 4 · `wifi` 1 `[F]`. No filename contains `modem`,
`ipa_fws`, `md1img`, `amss`, `mbn` or `mcfg`, and no `MODEM` `db_type` exists
outside the 45 `adsp`-filed `bm3a*` rows `[F]`/`[I]`.

This is the **cleanest** modem absence in the recent Sony batch: unlike
`Xperia_10_V` (#1929) and `Xperia_1_II` (#1938), which each carry a single
`ipa_fws.mdt` *IPA header* under the `modem` label, this device has no
`ipa_fws.mdt` row at all `[F]`/`[S, via prior]`. The three `.mdt` rows it does
have (`CAMERA_ICP.mdt`, `a740_zap.mdt`, `evass.mdt`) are already guarded in
`cdsp.md` (#1945) as camera/audio/GPU headers `[F, via prior]`.

## 2. Public manifests: an init script but no modem payload `[S, external]`/`[N]`

Both public pdx234 manifests were checked for four modem-payload tokens:

| token | `XperiaLabs/device_sony_pdx234` `proprietary-files.txt` (96,006 B, 2,490 lines) | `pa-sony-sm8550/vendor_sony_pdx234` `pdx234-vendor.mk` (127,613 B, 1,825 lines) |
|---|---:|---:|
| `ipa_fws` | 1 (`vendor/etc/init/ipa_fws.rc`) | 1 (same `.rc`) |
| `modem.img` | 0 | 0 |
| `md1img` | 0 | 0 |
| `amss` | 0 | 0 |
| `mbn` | 13 | 13 |

The 13 `.mbn` entries are `CAMERA_ICP`, `evass`, `egisap`, `a740_zap`,
`tzsecuredata`, `tzsuntory`, `tztpm` and `vpu20_*` images — none is a cellular
modem payload `[S, external]`/`[I]`. So the manifests ship an IPA init script
and assorted trustlet/camera/video images, but no `modem.img`, `md1img`, `amss`
or `ipa_fws` split firmware: the corpus absence is corroborated at the
manifest level `[I]`. No Gate 0 hit supplies a decoder or payload `[N]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/69** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer cellular hardware `[U]`.
- No MDT hash-segment, signature, ISA or container claim was made `[N]`/`[U]`.
- No claim about why neither the corpus nor either manifest contains modem
  firmware `[U]`.

## 4. Status

`modem` on Xperia_1_V is **verifiably absent** from the 69-row census slice,
with no `ipa_fws.mdt` false positive to guard. Both public pdx234 manifests
contain an IPA init script and 13 non-modem `.mbn` images but no modem payload.
Deliverable is the device-level census-absence verdict; no cellular hardware
claim is made.
