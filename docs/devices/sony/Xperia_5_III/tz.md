# sony Xperia_5_III (pdx214) — `tz` family (1 row / 7,312 B, a device-unique `tzhdcp.mdt` header beside three `other`-filed TAs)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1967](https://github.com/adineo-cmd/open-device/issues/1967).

Gate −1: extends device work; `Xperia_10_V/tz.md` (#1931, absence with vendor
TZ chains), `Xperia_1_II/tz.md` (#1940, five-TA identity),
`Xperia_5_III/other.md` (#1966, three `other`-filed TAs),
`research/fleet/tz-fleet-pil.md`, `research/fleet/tz-hyp.md` and
`Xperia_5_III/adsp.md` (#1960, this device's 43-row identity) are cited and
reused, not rebuilt. Gate 0: comment 7279400395 — 4 exact GitHub code-search
queries, **PARTIAL**: 2 / 2 / 1 / 0 hits; public device/vendor manifests and an
unrelated CSV only, no TZ/PIL decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; four public pdx214 files; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 1 row `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `tzhdcp.mdt` | 7,312 | `2c31d4fce775ee8f5a8ac62137f4e36a` | `ELF64` | `sony/pdx214/vendor/firmware` | **1** |

Rows / bytes / distinct md5: **1 / 7,312 / 1**, 0.0053 % of the device's
137,685,863-B slice `[F]`. Fleet-wide `tzhdcp.mdt` has 8 rows / 8 devices / 3
md5, with three observed sizes 7,208 / 7,312 / 7,720 B `[F]`. This md5 is
corpus-unique to pdx214 `[F]`.

Three other `tz*`-named `.mdt` rows — `tzsecuredata.mdt`, `tzsuntory.mdt` and
`tztpm.mdt` (7,312 B each) — are filed under `other` and documented in
`other.md` (#1966), not here `[F]`/`[S, via prior]`. Together with this row they
form a four-TA group of identical size but four distinct md5s `[F]`. Their
`ELF64` tag is a corpus column, not a header read `[I]`/`[N]`; prior PIL/MDT
structure work on other devices is inherited only as `[S, via prior]`, with no
new hash-segment, signature or ISA claim here `[N]`/`[U]`.

## 2. Four public pdx214 drops: a two-way TA-chain split `[S, external]`/`[I]`

| public file @ HEAD | lines | `tzhdcp` | `tzsecuredata` / `tzsuntory` / `tztpm` | `tzwidevine` / `tzwvcpybuf` |
|---|---:|---:|---:|---:|
| `BYZYB/android_vendor_sony_pdx214` `pdx214-vendor.mk` | 2,486 | **9** | 9 / 9 / 9 | 1 / 1 (`.mbn`) |
| `faust93/android_device_sony_pdx214` `extract.log` | 2,894 | **9** | 9 / 9 / 9 | 1 / 1 (`.mbn`) |
| `TheMuppets/proprietary_vendor_sony_pdx214` `pdx214-vendor.mk` | 838 | 0 | 0 / 0 / 0 | 0 / 0 |
| `sonyxperiadev/device-sony-pdx214` `device.mk` | 93 | 0 | 0 / 0 / 0 | 0 / 0 |

The two full drops list `tzhdcp.b00`–`.b07` plus `.mdt` (9 lines) and the same
nine-piece chains for the three `other`-filed TAs, plus two `.mbn` files
(`tzwidevine.mbn`, `tzwvcpybuf.mbn`) absent from the corpus `[S, external]`/
`[N]`. The two short drops list no TZ entries at all `[N]`. This four-way
completeness split repeats the `adsp`/`bt`/`cdsp`/`modem` pattern on this device
(#1960/#1962/#1963/#1965) `[S, via prior]`/`[I]`: manifest absence is not
hardware absence `[U]`. No sizes or md5s are given in any manifest `[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/1** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM8350 Snapdragon 888` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer TrustZone hardware `[U]`.
- No TA role, ELF header, MDT hash-segment, signature or ISA claim `[N]`/`[U]`;
  the filename taxonomy is the only basis for the TA label `[I]`.
- No claim about why the two short drops omit every TZ chain `[U]`.

## 4. Status

`tz` on Xperia_5_III is **present as 1 row / 7,312 B**: a device-unique
`tzhdcp.mdt`, one of four same-size TA headers on this device (three filed
under `other`). Two full public pdx214 drops list its nine-piece chain and
three other TA chains plus two `.mbn`; two short drops list none. Deliverable
is the filing-level census; byte-level, container and hardware claims remain
`[U]`.
