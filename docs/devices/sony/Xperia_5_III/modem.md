# sony Xperia_5_III (pdx214) — `modem` family (1 row / 6,868 B, a device-unique IPA firmware header, not a cellular modem)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1965](https://github.com/adineo-cmd/open-device/issues/1965).

Gate −1: extends device work; `Xperia_5_II/modem.md` (#1956, sibling IPA
header), `Xperia_10_V/modem.md` (#1929, `ipa_fws.mdt` is an IPA header),
`Xperia_1_V/modem.md` (#1947), `research/fleet/qualcomm-modem-mdt-hash-
attestation.md` and `Xperia_5_III/adsp.md` (#1960, this device's 43-row
identity) are cited and reused, not rebuilt. Gate 0: comment 7278848430 — 4
exact GitHub code-search queries, **PARTIAL**: 5 / 10 / 0 / 58 hits; public
device/vendor manifests, kernel DTS and wiki pages only, no IPA/MDT decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; four public pdx214 files; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 1 row `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `ipa_fws.mdt` | 6,868 | `f922a2b96076ba0f4b6781b57853c614` | `ELF64` | `sony/pdx214/vendor/firmware` | **1** |

Rows / bytes / distinct md5: **1 / 6,868 / 1**, 0.0050 % of the device's
137,685,863-B slice `[F]`. Fleet-wide `ipa_fws.mdt` has 77 rows / 77 devices /
61 md5s `[F]`. The 6,868-B size is a new Sony capture size: pdx206/pdx215 carry
7,276 B (#1956/#1938), while this md5 is corpus-unique `[F]`/`[F, via prior]`.

This is **not a cellular modem blob**: `ipa_fws` is the IPA (IP accelerator)
firmware split-image family, and #1929 classified its `.mdt` as the header of
a multi-segment IPA container `[S, via prior]`. The `modem` family label is a
corpus filing decision, not a payload-role claim `[I]`. No MDT hash segment,
signature, ELF magic or IPA register claim is made `[N]`/`[U]`.

## 2. Four public pdx214 drops: three list the full split chain `[S, external]`/`[N]`

| public file @ HEAD | lines | `ipa_fws` | `ipa_uc` | cellular tokens (`modem.img`/`md1img`/`amss`) |
|---|---:|---:|---:|---:|
| `BYZYB/android_vendor_sony_pdx214` `pdx214-vendor.mk` | 2,486 | **15** | 0 | 0 |
| `faust93/android_device_sony_pdx214` `extract.log` | 2,894 | **15** | 0 | 0 |
| `TheMuppets/proprietary_vendor_sony_pdx214` `pdx214-vendor.mk` | 838 | **15** | 0 | 0 |
| `sonyxperiadev/device-sony-pdx214` `device.mk` | 93 | **0** | 0 | 0 |

The three fuller drops list `ipa_fws.rc`, `ipa_fws.b00`–`.b04`, `ipa_fws.elf`
and `ipa_fws.mdt` (15 lines including variable declarations), but no cellular
modem image `[S, external]`/`[N]`. Sony's own short device `.mk` omits the
family entirely `[N]`. The corpus captures only the `.mdt` header here; the
`.bNN` and `.elf` segments are manifest-only `[I]`. No manifest gives sizes or
md5s, so header-to-segment byte identity is `[U]`. This pattern differs from
pdx206's three-manifest split where only the fullest drop listed `ipa_fws`
(#1956) `[S, via prior]`/`[I]`: manifest completeness varies by drop, so
absence in the short `.mk` is not hardware absence `[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/1** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM8350 Snapdragon 888` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer cellular or IPA hardware `[U]`.
- No claim about why Sony's device `.mk` omits the IPA split chain `[U]`.

## 4. Status

`modem` on Xperia_5_III is **present as 1 row / 6,868 B**: a device-unique
`ipa_fws.mdt` IPA header, not a cellular modem blob. Three of four public
pdx214 drops list the `.rc`, five `.bNN` segments, `.elf` and `.mdt`; the short
Sony `.mk` lists none. Deliverable is the filing-level census and the
IPA-header false-positive guard; hardware and segment-level claims remain `[U]`.
