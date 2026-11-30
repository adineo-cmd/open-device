# sony Xperia_10_V (pdx235) — `tz` family: verified absent (0 rows), the vendor ships three differently named split images

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1931](https://github.com/adineo-cmd/open-device/issues/1931).

Gate −1: extends device work; `Xperia_10_IV/tz.md` (#1913, the identical
twin-shape audit), `Xperia_10/tz.md` (#1904, the five equal-size Sony TZ TAs),
`Xperia_10_V/other.md` (#1930) and `Xperia_10_V/cdsp.md` (#1927, the three
`.mdt` guards), `research/fleet/qualcomm-modem-mdt-hash-attestation.md`,
`research/fleet/tz-image-cross-device.md` and `research/fleet/tz-hyp.md` are
cited and reused, not rebuilt.
Gate 0: comment 7270145188 — 4 exact GitHub code-search queries, **PARTIAL**:
1 / 0 / 0 / 0 hits, only the public vendor manifest; no TZ payload or decoder
for this device.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; public `pdx235-vendor.mk`; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`tz` is **absent** from this device's census slice: **0 rows out of 20** `[F]`.
The 20 rows total **135,826,337 B** and partition as `adsp` 6 · `other` 5 ·
`boot` 3 · `gpu` 3 · `wifi` 2 · `modem` 1 `[F]`. No filename begins with `tz`,
and no `TZ`/`TRUSTZONE` `db_type` value exists `[F]`. This matches the twin
`Xperia_10_IV` (#1913), `Xperia_10` (#1904) and the rest of the Sony cohort
`[S, via prior]`.

Three `.mdt` rows could be misread as TZ headers by extension: `evass.mdt`
(8,068 B, `other`), `ipa_fws.mdt` (6,868 B, `modem`) and `a615_zap.mdt`
(6,708 B, `gpu`), all already guarded in `cdsp.md` (#1927), `modem.md` (#1929)
and `other.md` (#1930) `[F]`/`[I]`. None is a TrustZone application `[I]`.

## 2. The vendor drop uses three differently named TZ split images `[S, external]`/`[I]`

`blackshibe/android_vendor_sony_pdx235` `pdx235-vendor.mk` @ HEAD (122,629 B)
lists **28** `tz`-matching lines `[S, external]`:

| stem | files | shape |
|---|---:|---|
| `tzsecuredata` | 9 | `.b00`–`.b07` + `.mdt` |
| `tzsuntory` | 9 | `.b00`–`.b07` + `.mdt` |
| `tztpm` | 9 | `.b00`–`.b07` + `.mdt` |
| `tz_whitelist.json` | 1 | SSG configuration |

No `tz.mdt` or `tz.bNN` entry appears, and unlike the pdx225 twin (#1913) there
is no `tzwidevine`/`tzwvcpybuf` line `[S, external]` — so the pdx235 drop
carries three 9-file split images plus the SSG whitelist, 28 of 28 lines
accounted for `[F]`.

The corpus captures **none** of the 27 split files nor the whitelist: **0/20
corpus rows** for any TZ-named payload `[F]`/`[S, external]`. That is the same
naming mismatch documented for `cdsp` (#1927) and the twin's `tz` (#1913): a
generic-name search undercounts Sony's trust-zone material, so a search-by-name
verdict must be corroborated against the vendor manifest `[I]`/`[N]`.

## 3. Sony cohort placement `[F]`/`[S, via prior]`

`Xperia_10/tz.md` (#1904) established that the `kirin`-era `Xperia_10` carries
exactly one TZ row (`tzhdcp.mdt`, 7,208 B) while **five** `tz*`-prefixed
filenames exist on that device split 1 `tz` / 4 `other` `[S, via prior]`. This
device carries **zero** TZ rows and **zero** `tz*` filenames `[F]` — it is the
second SM6375 Sony instance of that zero after `Xperia_10_IV` (#1913) `[S, via
prior]`, and the first with a complete 28-line vendor TZ inventory recorded for
the pdx235 codename `[F]`. For contrast, `Xperia_5_III` (pdx214, SM8350) does
carry one `tzhdcp.mdt` at 7,312 B / `2c31d4fc…` `[F]`, and neither that md5 nor
the `Xperia_10` `03426637…` build appears anywhere on this device `[F]`. The
`other` family here holds no TZ-named row either (#1930: `evass.mdt` and
`focaltech_ts_fw_.bin` are audio/touch, not TAs) `[F, via prior]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/20** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
- No PIL header decode, signature check, hash-segment read, ISA measurement or
  disassembly was performed `[N]`/`[U]`; `db_type=ELF64` on unrelated `.mdt`
  rows is a corpus column, not a TZ header read `[I]`/`[N]`.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer TrustZone hardware or TA
  presence `[U]`.
- No bytes were fetched or committed.

## 5. Status

`tz` on Xperia_10_V is **verifiably absent** from the 20-row census slice, in
line with the SM6375 Sony cohort. The public pdx235 vendor manifest nevertheless
lists three 9-file split images (`tzsecuredata`, `tzsuntory`, `tztpm`) plus the
SSG whitelist, none of which is captured in the corpus. Deliverable is the
device-level census-absence verdict; hardware and TA claims remain `[U]`.
