# sony Xperia_10_Plus (mermaid / pdx201) — `modem` family: verified absent (0 rows), two complementary vendor drops, neither captured

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1920](https://github.com/adineo-cmd/open-device/issues/1920).

Gate −1: extends device work; `Xperia_10/modem.md` (#1902, five Sony siblings
with one `ipa_fws.mdt` each), `Xperia_10_IV/modem.md` (#1911, 1/8 header-only
capture), `Xperia_10_Plus/adsp.md` (#1915), `cdsp.md` (#1918) and
`research/fleet/qualcomm-modem-mdt-hash-attestation.md` are cited and reused,
not rebuilt. Gate 0: comment 7261433455 — 5 exact GitHub code-search queries,
decision **PARTIAL**; three zero counts and two public vendor-manifest fetches
`[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. Verdict `[F]`/`[N]`

`modem` is **absent** from this device's census slice: **0 rows out of 29**
`[F]`. The 29 rows total **36,307,096 B** and partition as `wifi` 13 · `gpu` 10 ·
`other` 4 · `boot` 1 · `tz` 1 `[F]`. No filename contains `modem`, `ipa_fws`,
`md1img`, `mbn`, `amss` or `mcfg`, and there is no `MODEM`-tagged row `[F]`.

In particular the device has **no `ipa_fws.mdt` row**, unlike five Sony siblings
documented in #1902 (`Xperia_10`, `Xperia_10_V`, `Xperia_5_III` at 6,868 B;
`Xperia_1_II`, `Xperia_5_II` at 7,276 B) and unlike `Xperia_10_IV` (#1911)
`[S, via prior]`. This is the first Sony device in this batch with **zero**
IPA-firmware headers as well as zero cellular images `[F]`/`[I]`.

## 2. Complementary vendor drops `[S, external]`/`[I]`

Two public vendor manifests were fetched and counted `[S, external]`:

| repo | ref | bytes | modem-ish entries | payload entries |
|---|---|---:|---:|---:|
| `AndroidBlobs/vendor_sony_mermaid` | 9-P-GANGES-CAF tag | 248,644 | 5 | **0** |
| `lineageos-on-pdx201/proprietary_vendor_sony_pdx201` | `lineage-21` | 177,072 | 7 (`ipa_fws`) | **0** captured |

The `AndroidBlobs` drop lists five userspace support entries: the
`vendor.somc.hardware.modemswitcher@1.0` service and library, the
`sony-modem-fota-updater` binary, and two init `.rc` scripts `[S, external]`.
It has **0** `ipa_fws`, `mbn`, `amss`, `mcfg`, `md1`, `fsg` or `mba` entries
`[S, external]`.

The `lineageos-on-pdx201` drop instead lists **7** `ipa_fws` entries —
`vendor/etc/init/ipa_fws.rc`, `vendor/firmware/ipa_fws.b00`–`.b04` and
`ipa_fws.mdt` — but no other modem payload `[S, external]`. Neither manifest
lists a cellular image (`modem.img`, `md1img`, `mbn`, `amss`, `mcfg`) `[S,
external]`. The two drops are complementary — one shows only modem userspace,
the other the IPA split image — and **neither** set of files appears in the
corpus slice `[I]`.

The missing `ipa_fws.mdt` is especially instructive: #1911 showed that
`Xperia_10_IV` captured 1 of 8 IPA files (header only) while the public vendor
list had all 8; here the vendor list has 7 IPA files but the corpus has **0**
`[F]`/`[S, external]`/`[I]`. Capture completeness varies even among Sony
devices `[I]`.

## 3. Local payload check and honest negatives `[F]`/`[N]`/`[U]`

- **0/29** rows have byte-identical local payloads by md5 in `data-fetch/`;
  no mermaid/pdx201 tree is local `[F]`, so the local check cannot add evidence
  either way `[U]`.
- No ELF/MDT header decode, hash-segment read, signature check, ISA measurement
  or disassembly was performed `[N]`/`[U]`. The `ipa_fws` role as an IPA (IP
  Accelerator) firmware header rather than a cellular modem is credited from
  #1893/#1902, not re-derived `[S, via prior]`.
- `soc=Qualcomm SDM636 Snapdragon 636` (`soc_source=builds.csv`) `[F]` is not
  used to infer cellular hardware `[U]`.
- No bytes were fetched or committed.

## 4. Status

`modem` on Xperia_10_Plus is **verifiably absent** from a complete 29-row
extract: no IPA header and no cellular image. Two public vendor drops are
complementary — one userspace-only, one with a 7-file IPA split image — but
neither payload set is captured in the corpus. Deliverable is the device-level
census-absence verdict; role and hardware claims remain `[U]`.
