# sony Xperia_5_II (pdx206) — `modem` family (1 row / 7,276 B, an IPA firmware header shared with the pdx215-labelled sibling — not a cellular modem)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1956](https://github.com/adineo-cmd/open-device/issues/1956).

Gate −1: extends device work; `Xperia_1_II/modem.md` (#1938, the sibling's
identical `ipa_fws.mdt`), `Xperia_10_V/modem.md` (#1929, `ipa_fws.mdt` is an IPA
header), `Xperia_1_V/modem.md` (#1947, the 0-row control),
`research/fleet/qualcomm-modem-mdt-hash-attestation.md` and
`Xperia_5_II/adsp.md` (#1951, this device's 26-row identity) are cited and
reused, not rebuilt. Gate 0: comment 7276664122 — 4 exact GitHub code-search
queries, **PARTIAL**: 0 / 17 / 0 / 16 hits; public device/vendor manifests and
unrelated pages only, no IPA/MDT decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; three public pdx206 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 1 row `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `ipa_fws.mdt` | 7,276 | `2435c91e081ad0e5dbff294e910a3960` | `ELF64` | `sony/pdx206/vendor/firmware` | **2** (`Xperia_1_II`, `Xperia_5_II`) |

Rows / bytes / distinct md5: **1 / 7,276 / 1**, 0.0032 % of the device's
226,947,936-B slice `[F]`. Fleet-wide `ipa_fws.mdt` has 77 rows / 77 devices /
61 md5s `[F]`.

This is **not a cellular modem blob**: `ipa_fws` is the IPA (IP accelerator)
firmware split-image family, and #1929 classified its `.mdt` as the header of
a multi-segment IPA container `[S, via prior]`. The `modem` family label is a
corpus filing decision, not a payload-role claim `[I]`. No MDT hash segment,
signature, ELF magic or IPA register claim is made `[N]`/`[U]`.

## 2. Sibling identity and the three-manifest capture split `[F]`/`[S, external]`

`Xperia_1_II` (pdx215-labelled rows) carries the same 7,276-B `ipa_fws.mdt` with
md5 `2435c91e…`; #1938 documented it from the other side `[F]`/`[S, via
prior]`. Across the two 26-row sibling devices, 25 filenames are shared and 15
rows are md5-identical (#1940); this row is one of the conserved set `[S, via
prior]` — the modem slice is byte-identical while boot, speaker and other
families split `[I]`.

| public file @ HEAD | lines | `ipa_fws` | `ipa_uc` | cellular tokens (`modem.img`/`md1img`/`amss`) |
|---|---:|---:|---:|---:|
| `XperiaLabs/device_sony_pdx206` `proprietary-files.txt` (31,306 B) | 700 | **0** | 0 | 0 |
| `TheMuppets/proprietary_vendor_sony_pdx206` `pdx206-vendor.mk` (99,768 B) | 689 | **0** | 0 | 0 |
| `danhancach/vendor_sony_pdx206` `pdx206-vendor.mk` (314,307 B) | 2,285 | **7** | 4 | 0 |

The third-party `.mk` lists `ipa_fws.rc`, `ipa_fws.b00`–`.b04` and
`ipa_fws.mdt` — a six-segment split chain plus init script — as well as four
`ipa_uc` segments `[S, external]`. The two short public manifests omit both
families entirely `[N]`. The corpus captures only the `.mdt` header here; the
`.bNN` segments are manifest-only `[I]`. No manifest gives sizes or md5s, so
header-to-segment byte identity is `[U]`. This three-way split repeats the
pattern already seen for `adsp`, `bt`, `cdsp` and `gpu` on this device
(#1951/#1953/#1954/#1955) `[S, via prior]`, so manifest absence is not hardware
absence `[I]`/`[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/1** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM8250 Snapdragon 865` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer cellular or IPA hardware
  `[U]`.
- No claim about why the two short public manifests omit the IPA split chain
  `[U]`.

## 4. Status

`modem` on Xperia_5_II is **present as 1 row / 7,276 B**, a sibling-shared
`ipa_fws.mdt` IPA header — not a cellular modem blob. The fullest public pdx206
manifest lists six `.bNN` segments plus the header and an init script; the two
short manifests list none. Deliverable is the filing-level census and the
false-positive guard; hardware and segment-level claims remain `[U]`.
