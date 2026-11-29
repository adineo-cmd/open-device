# sony Xperia_10_Plus (mermaid / pdx201) — `other` family (4 rows / 28,832 B, four 7,208-B TZ-named `.mdt` headers)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1921](https://github.com/adineo-cmd/open-device/issues/1921).

Gate −1: extends device work; `Xperia_10/other.md` (#1903, the identical 4-row
set and 2-/5-device cohorts), `Xperia_10/tz.md` (#1904, five-TA split and `tz`
substring trap), `Xperia_10_Plus/gpu.md` (#1919, the same five-device cohort),
`cdsp.md` (#1918, the `.mdt` guards) and
`research/qualcomm/docs/trustzone-census.md` are cited and reused, not rebuilt.
Gate 0: comment 7261567268 — 5 exact GitHub code-search queries, decision
**PARTIAL**; two zero counts plus three public vendor-manifest fetches
`[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. The 4 rows `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `tzsuntory.mdt` | 7,208 | `6a4c9aa1b7dc7e1925d7b888e019fd92` | `ELF64` | `sony/mermaid/vendor/etc/firmware` | **2** |
| `tztpm.mdt` | 7,208 | `2cea06f49c7faa8e93a69c6948743ba7` | `ELF64` | `sony/mermaid/vendor/etc/firmware` | 5 |
| `tzwidevine.mdt` | 7,208 | `7e72df5149db362fa21d30a17b5a1a93` | `ELF64` | `sony/mermaid/vendor/firmware` | 5 |
| `tzwvcpybuf.mdt` | 7,208 | `e0dcf09a10fc9e0d2b162c048f8853a1` | `ELF64` | `sony/mermaid/vendor/firmware` | 5 |

Rows / bytes / distinct md5: **4 / 28,832 / 4** — four different 7,208-B
payloads, all `db_type=ELF64` `[F]`. The byte total verifies as
7,208 × 4 = **28,832** `[F]`. These rows are 13.8 % of the device's 29 rows and
0.0794 % of its 36,307,096-B slice `[F]`.

**All four md5s are byte-identical to `Xperia_10`'s entire 4-row `other` set**
(#1903) — the `(filename, md5, bytes)` pairs match name-for-name `[F]`/`[S,
via prior]`. This device is the deeper half of the sibling pair documented
there: `tzsuntory.mdt` was a 2-device cohort then and remains 2 devices now;
the other three were 5-device cohorts and remain 5 `[F]`. The five-device group
(`Xperia_10`, `Xperia_10_Plus`, `Xperia_XA2`, `Xperia_XA2_Plus`,
`Xperia_XA2_Ultra`) is the same one that shares the a5xx GPU microcode (#1919),
while their boot images differ (#1898) `[S, via prior]`/`[I]`.

The `other`/`tz` split is a filing fact, not a role distinction: `tzhdcp.mdt`
(same 7,208 B shape) is filed under `tz` on this device (#1918), so a `tz*`
substring search overcounts the `other` family `[S, via prior]`/`[I]`. No TA
role is asserted here `[U]`.

## 2. Vendor manifests: 4 of 36 files captured `[S, external]`/`[I]`

Three public vendor manifests were fetched `[S, external]`:

| repo | ref | bytes | TA sets listed |
|---|---|---:|---|
| `AndroidBlobs/vendor_sony_mermaid` | 9-P-GANGES-CAF tag | 248,644 | 4 complete 9-file sets |
| `lineageos-on-pdx201/proprietary_vendor_sony_pdx201` | `lineage-21` | 177,072 | 4 complete 9-file sets |
| `TheMuppets/proprietary_vendor_sony_mermaid` | `lineage-24.0` | 30,161 | `tzsuntory` only (9 files) |

Each complete set is `.b00`–`.b07` + `.mdt` (9 files), so the first two manifests
list **36** files across the four stems, exactly matching the sibling `kirin`
manifest shape in #1903 `[S, external]`/`[S, via prior]`. The corpus holds only
the four `.mdt` headers — **4 of 36 files (11.1 %)** `[S, external]`/`[I]`. The
`db_path` split also matches: `tzsuntory`/`tztpm` under `vendor/etc/firmware`,
`tzwidevine`/`tzwvcpybuf` under `vendor/firmware` `[F]`/`[S, external]`.

This is the same header-only capture shape as GPU `a508_zap`/`a512_zap` (#1919),
`ipa_fws` (#1911) and the `Xperia_10_IV` ADSP trustlet (#1912) `[S, via prior]`/`[I]`.
No claim is made about why the segment files were not extracted or whether
all 36 are needed on-device `[U]`.

## 3. Local payload check and honest negatives `[F]`/`[N]`/`[U]`

- **0/4** rows have byte-identical local payloads in `data-fetch/`; no
  mermaid/pdx201 tree is local `[F]`.
- `db_type=ELF64` is the corpus container column, not a header read here; no
  ELF parse, MDT hash-segment decode, signature check, ISA measurement or TA
  role assignment was performed `[N]`/`[U]`.
- Names (`suntory`, `tpm`, `widevine`, `wvcpybuf`) are suggestive but unverified;
  no claim is made about what any TA does `[U]`.
- `soc=Qualcomm SDM636 Snapdragon 636` (`soc_source=builds.csv`) `[F]` is not
  used to infer secure-world capability `[U]`.
- No bytes were fetched or committed.

## 4. Status

`other` on Xperia_10_Plus is **present as 4 rows / 28,832 B / 4 md5** — four
7,208-B `.mdt` headers byte-identical to `Xperia_10`'s whole `other` set, split
into one 2-device and three 5-device cohorts. Three public vendor manifests
confirm four complete 9-file TZ-named sets, of which only the four headers are
captured. Deliverable is the filing-level census; all TA-role, container and
hardware claims remain `[U]`.
