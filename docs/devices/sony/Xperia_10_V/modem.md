# sony Xperia_10_V (pdx235) — `modem` family (1 row / 6,868 B, an `ipa_fws.mdt` header only)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1929](https://github.com/adineo-cmd/open-device/issues/1929).

Gate −1: extends device work; `Redmi_Note_8/modem.md` (#1893, `ipa_fws.mdt` is
an IPA header, not a modem image), `Xperia_10/modem.md` (#1902, five Sony
siblings with one header each), `Xperia_10_IV/modem.md` (#1911, this exact
row's twin), `Xperia_10_V/cdsp.md` (#1927, the same header as an MDT false
positive) and `research/fleet/qualcomm-modem-mdt-hash-attestation.md` are cited
and reused, not rebuilt. Gate 0: comment 7269783292 — 4 exact GitHub
code-search queries, **PARTIAL**: 0 / 1 / 0 / 4 hits, vendor manifest and
news-data noise only; no cellular modem payload or decoder for this exact
header.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; public `pdx235-vendor.mk`; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 1 row `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `ipa_fws.mdt` | 6,868 | `8ba9427c92a6a3df58b9d1341226984c` | `ELF64` | `sony/pdx235/vendor/firmware` | **2** (`Xperia_10_IV`, this device) |

`interface_documented=n`, blank `isa_identified`, `blob_subfamily` and
`sha256_if_listed`, `priority=P3` `[F]`. The row is 0.0051 % of this device's
135,826,337-B slice `[F]` (6,868 / 135,826,337).

This is a **`modem` family label on a non-modem file**. #1893 and #1902
established that `ipa_fws.mdt` is the header of an **IPA (IP Accelerator)
firmware** split image, not a cellular modem image `[S, via prior]`. So the
family count of 1 is a filing fact; no cellular modem payload exists in this
slice `[I]`/`[N]`. `Xperia_10_V/cdsp.md` (#1927) independently listed this row
as one of three `.mdt` false-positive guards `[F, via prior]`.

## 2. Twin pairing and fleet placement `[F]`/`[S, via prior]`

Fleet-wide `ipa_fws.mdt` appears on 77 devices with 61 distinct md5s and four
common sizes (7,020 B dominant, 6,868 B, 7,276 B, 4,204 B) `[S, via prior]`.
The 6,868-B Sony trio is `Xperia_10_IV`, `Xperia_10_V` and `Xperia_5_III`,
while `Xperia_1_II` and `Xperia_5_II` use 7,276 B `[S, via prior]`. This
device's md5 is **shared only with `Xperia_10_IV`** `[F]` — exactly the twin
whose `adsp` rows are 6/6 shared and whose `boot` rows are 0/3 shared
`[F, via prior]`. Three families, three sharing behaviours (6/6, 0/3, 1/1),
one device pair `[I]`.

## 3. Vendor manifest bounds the capture `[S, external]`/`[I]`

`blackshibe/android_vendor_sony_pdx235` `pdx235-vendor.mk` @ HEAD (122,629 B)
lists **8** `ipa_fws` entries `[S, external]`:

- `vendor/etc/init/ipa_fws.rc`;
- `vendor/firmware/ipa_fws.b00` through `.b04` (five segments);
- `vendor/firmware/ipa_fws.elf` (the ELF image);
- `vendor/firmware/ipa_fws.mdt` (the header captured in the corpus).

So the corpus holds **1 of 8** listed files `[S, external]`/`[I]`: the header
but not the segments, ELF image or init script. This is the same header-only
capture shape found for `a508_zap` (#1901) and the four `other` TAs (#1903)
`[S, via prior]` and for the pdx225 twin (#1911) `[F, via prior]`. No
`modem.img`, `md1img`, `mbn`, `amss` or `mcfg` payload is listed in the
manifest `[S, external]`; Gate 0 found 0 hits for `"pdx235" "modem.img"` `[N]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/1** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  Unlike this device's 6/6 local ADSP matches (#1924), none covers this row
  `[F, via prior]`.
- `db_type=ELF64` is the corpus's container column, not a header read here; no
  ELF/MDT hash-segment decode, signature check, ISA measurement, IPA role proof
  or disassembly was performed `[N]`/`[U]`.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer cellular hardware or IPA
  capability `[U]`.
- No bytes were fetched or committed.

## 5. Status

`modem` on Xperia_10_V is **present as 1 row / 6,868 B**, but the row is an
`ipa_fws.mdt` IPA firmware header rather than a cellular modem payload
`[S, via prior]`. It is byte-identical only to the pdx225 twin, and the public
vendor manifest shows 1 of 8 split-image files captured. Deliverable is the
filing-level verdict; role and container claims remain `[U]`.
