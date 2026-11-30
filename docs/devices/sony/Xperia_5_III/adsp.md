# sony Xperia_5_III (pdx214) — `adsp` family (6 rows / 8,873,216 B, the 6-file `bm2n` platform fleet shared byte-for-byte with Xperia_10_V)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1960](https://github.com/adineo-cmd/open-device/issues/1960).

Gate −1: extends device work; `Xperia_10_V/adsp.md` (#1924, the byte-identical
six-row twin), `research/laptop/qualcomm-adsp-bm2n-fleet.md`,
`-variant-matrix.md` and `-container-header.md` (48/48-measured container),
`Xperia_1_V/adsp.md` (#1942, the later `bm3a` fleet), `Xperia_5_II/adsp.md`
(#1951, the 0-row sibling control) and `Xperia_5_III/gpu.md` (#1964) are cited
and reused, not rebuilt. Gate 0: comment 7277809470 — 4 exact GitHub code-search
queries, **PARTIAL**: 1 / 0 / 0 / 1 hits; public pdx214 extraction logs, vendor
manifests and kernel configs only, no ADSP payload decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; four public pdx214 files; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`,
`[M, via prior]`. No payload bytes were read or committed.

## 1. Census `[F]`

| property | value |
|---|---|
| device slice | 43 rows / 137,685,863 B (`other` 22 · `gpu` 7 · `adsp` 6 · `boot` 3 · `wifi` 3 · `modem` 1 · `tz` 1) |
| `adsp` rows | **6 / 8,873,216 B / 6 md5** (6.4445 % of the device slice) |
| filenames / sizes / md5 / (size,md5) pairs | 6 / 6 / 6 / **6 (bijection)** |
| `db_path` | `sony/pdx214/vendor/lib/rfsa/adsp` on 6/6 |
| `db_type` | `MODEM` on 6/6; `interface_documented=n`, blank ISA/SHA-256/subfamily |

| filename | bytes | md5 | devices with this md5 |
|---|---:|---|---:|
| `bm2n06.bin` | 864,824 | `9010bb1a…` | 25 |
| `bm2n08.bin` | 3,091,896 | `1275a2d2…` | 25 |
| `bm2n12.bin` | 2,623,528 | `5c86c8fc…` | 26 |
| `bm2n13.bin` | 1,106,944 | `bf635d90…` | 25 |
| `bm2n14.bin` | 103,168 | `805176af…` | 26 |
| `bm2n15.bin` | 1,082,856 | `2ce8163c…` | 26 |

Sum check 864,824 + 3,091,896 + 2,623,528 + 1,106,944 + 103,168 + 1,082,856 =
**8,873,216 B** `[F]`. The same six md5s appear on 25–26 devices fleet-wide;
`bm2n06.bin` has 34 rows / 34 devices / **2** md5 overall, `bm2n08.bin` 34/34/4,
`bm2n12.bin` 33/33/3, `bm2n13.bin` 32/32/2, `bm2n14.bin` 32/32/2, `bm2n15.bin`
32/32/2 `[F]`. `MODEM` is a corpus column, not a payload-role claim `[I]`.

## 2. Byte-identical to Xperia_10_V's six-row slice `[F]`/`[S, via prior]`

`Xperia_10_V` (pdx235) carries the same six `bm2n` filenames, sizes and md5s,
for the same 8,873,216 B; I recomputed the 6/6 triple identity independently
`[F]`. #1924 documented the pdx235 census and applied the prior container
study to it `[S, via prior]`. The same six-file `bm2n` platform fleet is thus
shared across a Snapdragon 865 device and this Snapdragon 888 device `[I]`;
#1924's pdx235 manifests differed from the pdx214 ones here (§3), so corpus
identity holds even where public manifests differ `[F]`/`[I]`.

Prior byte work measured the `bm2n` container header on 48/48 payloads
(`qualcomm-adsp-bm2n-container-header.md`) and catalogued all six identities in
the variant matrix `[M, via prior]`. I apply no new header, ISA or signature
claim to the pdx214 rows `[N]`/`[U]`. The six md5s give identity only; no
version, build date or calibration content is inferred `[I]`/`[U]`.

## 3. Four public pdx214 files: a two-drop capture split `[S, external]`/`[I]`

| public file @ HEAD | lines | `bm2n` | `rfsa/adsp` | bytes |
|---|---:|---:|---:|---:|
| `BYZYB/android_vendor_sony_pdx214` `pdx214-vendor.mk` | 2,486 | **6** | 39 | 243,436 |
| `faust93/android_device_sony_pdx214` `extract.log` | 2,894 | **6** | 41 | 134,329 |
| `TheMuppets/proprietary_vendor_sony_pdx214` `pdx214-vendor.mk` | 838 | **0** | 0 | 116,851 |
| `sonyxperiadev/device-sony-pdx214` `device.mk` | 93 | 0 | 0 | 4,345 |

The two full drops list all six `bm2n` names directly (as
`vendor_lib_rfsa_adsp_bm2nNN_bin` variables in the vendor `.mk`, as
`- vendor/lib/rfsa/adsp/bm2nNN.bin` lines in the extraction log), alongside
other `rfsa/adsp` `.so` libraries and `adsp_avs_config.acdb` `[S, external]`.
TheMuppets' shorter vendor blob and Sony's own device `.mk` omit them `[N]`.
No public file gives sizes or md5s for the six payloads `[U]`; manifest
completeness varies by drop, so omission is not hardware absence `[I]`/`[U]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/6** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM8350 Snapdragon 888` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer ADSP hardware `[U]`.
- No new container-header, ELF, signature or ISA measurement `[N]`; prior
  `bm2n` measurements are inherited only as `[M, via prior]` `[S, via prior]`.
- No claim about why two public drops omit the `bm2n` family `[U]`.

## 5. Status

`adsp` on Xperia_5_III is **present as 6 rows / 8,873,216 B**: the canonical
six-file `bm2n` platform fleet, byte-identical to `Xperia_10_V` (#1924) and
shared fleet-wide with 25–26 devices per md5. Four public pdx214 files show a
two-drop capture split (two list all six, two list none). Deliverable is the
filing-level census plus inherited prior byte art; no new byte-level or
hardware claim is made.
