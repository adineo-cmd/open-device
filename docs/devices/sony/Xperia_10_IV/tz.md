# sony Xperia_10_IV (pdx225) — `tz` family: verified absent (0 rows), the vendor ships three differently named split images

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1913](https://github.com/adineo-cmd/open-device/issues/1913).

Gate −1: extends device work; `Xperia_10/tz.md` (#1904, the Sony sibling's TZ
audit), `Xperia_10_IV/boot.md` (#1907, AVB chain), `cdsp.md` (#1909, `.mdt`
guard), `research/fleet/qualcomm-modem-mdt-hash-attestation.md` and the
`XperiaLabs`/`Paranoid-Xperia` vendor-manifest method from #1897–#1905 are cited
and reused, not rebuilt. Gate 0: comment 7259203550 — 5 exact GitHub code-search
queries, decision **PARTIAL**; two zero counts plus a public vendor-manifest
fetch `[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. Verdict `[F]`/`[N]`

`tz` is **absent** from this device's census slice: **0 rows out of 23** `[F]`.
The 23 rows total **135,973,079 B** and partition as `other` 7 · `adsp` 6 ·
`boot` 3 · `wifi` 3 · `gpu` 3 · `modem` 1 `[F]`. No filename begins with `tz`,
and no `TZ`/`TRUSTZONE` `db_type` row exists `[F]`. This matches the sibling
`Xperia_10` (#1904) and the rest of the Sony cohort `[S, via prior]`.

Three `.mdt` rows could be misread as TZ headers by extension: `evass.mdt`
(8,068 B, `other`), `ipa_fws.mdt` (6,868 B, `modem`) and `a615_zap.mdt` (6,708 B,
`gpu`), all guarded in `cdsp.md` (#1909) and `modem.md` (#1911) `[F]`/`[I]`.
`research/fleet/qualcomm-modem-mdt-hash-attestation.md` documents the general
PIL MDT class `[S, via prior]`; none of the three is a TZ application `[I]`.

## 2. The vendor drop uses different TZ names `[S, external]`/`[I]`

`XperiaLabs/vendor_sony_pdx225` `pdx225-vendor.mk` @ `main` (270,175 B, 2,027
lines) lists **30** `tz`-named entries `[S, external]`:

| stem | files | shape |
|---|---:|---|
| `tzsecuredata` | 9 | `.b00`–`.b07` + `.mdt` |
| `tzsuntory` | 9 | `.b00`–`.b07` + `.mdt` |
| `tztpm` | 9 | `.b00`–`.b07` + `.mdt` |
| `tz_whitelist.json` | 1 | SSG configuration |
| `tzwidevine` | 1 | firmware entry |
| `tzwvcpybuf` | 1 | firmware entry |

No `tz.mdt` or `tz.bNN` entry appears `[S, external]`. So the two zero-count
Gate 0 queries (`"pdx225" "tz.mdt"`, `"pdx225" "tz.b00"`) reflect Sony's naming,
not the absence of trust-zone images from the vendor drop `[I]`. The corpus
nevertheless captures none of these 27 split files, nor the three single TZ
entries: **0/23 corpus rows** for any TZ-named payload `[F]`/`[S, external]`.

The same mismatch was seen for `cdsp` (#1909) and `modem` (#1911): Sony's
vendor manifests contain support/split files under names the generic family
searches miss, while the corpus slice stays empty or header-only `[I]`. A
search-by-generic-name verdict must therefore be corroborated against the
vendor manifest, which is what this issue does `[N]`→`[S, external]`.

## 3. Local payloads and honest negatives `[F]`/`[N]`/`[U]`

- 11 of the device's 23 rows have byte-identical local payloads in `data-fetch/`
  (#1908), but none is TZ-named or TZ-filed `[F]`.
- No PIL header decode, signature check, hash-segment read, ISA measurement or
  disassembly was performed `[N]`/`[U]`; `db_type=ELF64` on unrelated `.mdt` rows
  is a corpus column, not a TZ header read `[I]`/`[N]`.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`) `[F]` is not
  used to infer TrustZone hardware or TA presence `[U]`; the Nethunter/DTS
  search hits are not evidence of a captured payload `[N]`/`[U]`.
- No bytes were fetched or committed.

## 4. Status

`tz` on Xperia_10_IV is **verifiably absent** from the 23-row census slice, in
line with the Sony cohort. The vendor manifest nevertheless lists three
9-file, differently named TZ split images plus three single entries, showing
that generic-name searches alone undercount Sony's trust-zone material; none
of those files is captured in the corpus. Deliverable is the device-level
census-absence verdict; hardware and TA claims remain `[U]`.
