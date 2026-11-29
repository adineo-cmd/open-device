# sony Xperia_10 — `other` family (4 rows / 28,832 B, header-only Trusted Application captures)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1903](https://github.com/adineo-cmd/open-device/issues/1903).

Gate −1: extends device work; `docs/devices/sony/Xperia_10/tz.md` (#1904 — the
equal-size 5-TA split, the `tz` substring trap and the five-device cohort),
`boot.md` (#1898), `gpu.md` (#1901), `adsp.md` (#1897), `bt.md` (#1899),
`cdsp.md` (#1900), `modem.md` (#1902) and
`research/qualcomm/docs/trustzone-census.md` (secure-world TAs filed under
`other`) are cited and reused, not rebuilt. Gate 0: comment 7257077488 — 5 exact
GitHub code-search queries, decision **PARTIAL**; two zero counts plus public
vendor-manifest fetches `[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. The 4 rows `[F]`

| filename | bytes | md5 | devices sharing this md5 | `db_path` |
|---|---:|---|---:|---|
| `tzsuntory.mdt` | 7,208 | `6a4c9aa1b7dc7e1925d7b888e019fd92` | 2 | `sony/kirin/vendor/etc/firmware` |
| `tztpm.mdt` | 7,208 | `2cea06f49c7faa8e93a69c6948743ba7` | 5 | `sony/kirin/vendor/etc/firmware` |
| `tzwidevine.mdt` | 7,208 | `7e72df5149db362fa21d30a17b5a1a93` | 5 | `sony/kirin/vendor/firmware` |
| `tzwvcpybuf.mdt` | 7,208 | `e0dcf09a10fc9e0d2b162c048f8853a1` | 5 | `sony/kirin/vendor/firmware` |

Rows / bytes / distinct md5: **4 / 28,832 / 4** — four different 7,208-B
payloads, `db_type=ELF64` on all four `[F]`. `interface_documented=n`,
`isa_identified` and `sha256_if_listed` blank on 4/4 `[F]`. Fleet-wide `other`
holds 14,987 rows / 120 devices / 2,787 filenames `[F]`, so this slice is a
small, sharply patterned corner of it `[I]`.

## 2. The 5-TA split, from the `other` side `[F]`/`[S, via prior]`

`tz.md` (#1904) established that this device carries **five** `tz*`-prefixed
filenames at exactly **7,208 B with five distinct md5s**: `tzhdcp.mdt` filed
`tz` plus the four rows above filed `other` `[S, via prior]`. The `other`
family is therefore the larger half of the TZ-named set (4 of 5 files, 28,832 of
36,040 B) `[F]`/`[I]`. The split is a `db_path`/family labelling fact, not a
cryptographic role distinction: `trustzone-census.md` and `Poco_12C/tz.md`
(#1778) establish that secure-world TAs are routinely filed under `other`, and
that `tz` substring searches overcount `[S, via prior]`. No TA role is asserted
here `[U]`.

Per-file sharing partitions the four rows into **two cohorts** `[F]`:

- `tzsuntory.mdt` — **2 devices**: this one and `Xperia_10_Plus`;
- the other three — **5 devices** each: this one, `Xperia_10_Plus`,
  `Xperia_XA2`, `Xperia_XA2_Plus`, `Xperia_XA2_Ultra`.

All four md5s are also byte-identical to `Xperia_10_Plus`'s entire 4-row `other`
set `[F]`. That five-device group is the same one that shares all GPU microcode
(#1901) and `tzhdcp.mdt` (#1904), while their boot images all differ (#1898) —
three families, three sharing behaviours, one device set `[S, via prior]`/`[I]`.

## 3. Vendor manifests: 4 of 36 files captured `[S, external]`/`[I]`

`AndroidBlobs/vendor_sony_kirin` `kirin-vendor.mk` @
`kirin-user-9-P-GANGES-CAF-190726-0522-1-dev-keys` (243,269 B, 1,938 lines)
lists **36** lines for these four stems — each a complete **9-file** set
(`.b00`–`.b07` + `.mdt`) `[S, external]`:

| stem | `db_path` in vendor list | files in vendor list | files in this corpus slice |
|---|---|---:|---:|
| `tzsuntory` | `vendor/etc/firmware` | 9 | 1 (`mdt`) |
| `tztpm` | `vendor/etc/firmware` | 9 | 1 (`mdt`) |
| `tzwidevine` | `vendor/firmware` | 9 | 1 (`mdt`) |
| `tzwvcpybuf` | `vendor/firmware` | 9 | 1 (`mdt`) |

The public `TheMuppets/proprietary_vendor_sony` `kirin/kirin-vendor.mk` @
`lineage-19.1` (50,002 B, 385 lines) lists only the 9-file `tzsuntory` set and
nothing for the other three stems `[S, external]`. Both manifest paths match the
corpus `db_path` for each file `[F]`/`[S, external]`.

So the 4 `.mdt` rows are **headers without their segment payloads**: the corpus
captured **4 of 36** vendor files (11.1 %) `[S, external]`/`[I]`. This is the
same partial-capture shape already found for GPU `a508_zap` (#1901) and for the
Sony siblings' `ipa_fws.mdt` (#1902) `[S, via prior]`/`[I]`. No claim is made
about why the segments were not extracted, or whether all 36 vendor files are
needed on-device `[U]`.

## 4. Local payload check and honest negatives `[N]`/`[U]`

- **0/4** rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- `db_type=ELF64` is the corpus's container column, not a header read here; no
  ELF parse, MDT hash-segment decode, signature check, ISA measurement or TA
  role assignment was performed `[N]`/`[U]`.
- Names (`suntory`, `tpm`, `widevine`, `wvcpybuf`) are suggestive but unverified;
  no claim is made about what any TA does `[U]`.
- The inventory `soc` cell is blank `[F]`, so no platform or generation claim is
  available `[U]`.
- No bytes were fetched or committed.

## 5. Status

`other` on Xperia_10 is **present as 4 rows / 28,832 B / 4 md5**, all 7,208-B
`.mdt` headers of TZ-named Trusted Application sets. They are the `other`-filed
half of the equal-size 5-TA split, byte-identical to `Xperia_10_Plus` and (for
three of four) to three further Xperia siblings, and a public vendor manifest
shows only the headers were captured (4 of 36 files). No payload-level claim is
made.
