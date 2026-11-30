# sony Xperia_1_II (pdx215-labelled row) — `modem` family (1 row / 7,276 B, an `ipa_fws.mdt` IPA header shared only with `Xperia_5_II`)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1938](https://github.com/adineo-cmd/open-device/issues/1938).

Gate −1: extends device work; `Xperia_10_V/modem.md` (#1929, the
`ipa_fws.mdt` header-not-modem rule and 1-of-8 split capture),
`Redmi_Note_8/modem.md` (#1893), `Xperia_10/modem.md` (#1902, the 7,276-B Sony
pair), `Xperia_1_II/tz.md` (#1940, this device's 26-row identity and the
`Xperia_5_II` sibling) and `research/fleet/qualcomm-modem-mdt-hash-attestation.md`
are cited and reused, not rebuilt. Gate 0: comment 7272327144 — 4 exact GitHub
code-search queries, **PARTIAL**: 0 / 9 / 1 / 1 hits; public vendor trees,
a gadget database and an unrelated Snapdragon 888 note, no modem payload or
decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; two public pdx215 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 1 row `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `ipa_fws.mdt` | 7,276 | `2435c91e081ad0e5dbff294e910a3960` | `ELF64` | `sony/pdx215/vendor/firmware` | **2** (`Xperia_1_II`, `Xperia_5_II`) |

`interface_documented=n`, blank `isa_identified`, `blob_subfamily` and
`sha256_if_listed` `[F]`. The row is 0.0032 % of this device's 226,929,812-B
slice `[F]`.

This is a **`modem` family label on a non-modem file**: `ipa_fws.mdt` is the
header of an IPA (IP Accelerator) firmware split image, not a cellular modem
image (#1893, #1902, #1929) `[S, via prior]`. `db_type=ELF64` is a corpus
column, not a header read `[I]`/`[N]`. `Xperia_1_II/cdsp.md` (#1936) listed this
same row among twelve `.mdt` false-positive guards `[F, via prior]`. The
filing-level count is 1; **no cellular modem payload exists in this slice**
`[I]`/`[N]`.

## 2. The 7,276-B header is the Sony sibling pair's build `[F]`/`[S, via prior]`

Fleet-wide `ipa_fws.mdt` has 77 rows with six sizes (3,424 / 3,724 / 4,204 /
6,868 / 7,020 / 7,276 B) `[F]`; #1929 documented the earlier four-size view and
the 6,868-B trio (`Xperia_10_IV`/`Xperia_10_V`/`Xperia_5_III`) `[S, via prior]`.
This device and `Xperia_5_II` (pdx206) both carry **7,276 B** at the same md5
`2435c91e…` and at their respective `sony/pdx215` / `sony/pdx206` paths `[F]` —
exactly the pair named in #1902 `[S, via prior]`. The whole-device sibling
identity is already established in #1940 (26 rows, 25 shared filenames, 15
md5-identical rows) `[F, via prior]`, so this header is part of the 15/26
byte-identical subset `[I]`.

## 3. Both public pdx215 manifests show a 15-file, two-split capture gap `[S, external]`/`[I]`

`XperiaLabs/device_sony_pdx215-clo` `proprietary-files.txt` (116,112 B, 2,867
lines) and `TheMuppets/proprietary_vendor_sony_pdx215` `pdx215-vendor.mk`
(117,311 B, 841 lines) each list **15** `ipa_fws` entries `[S, external]`:

| stem | files | corpus capture |
|---|---|---|
| `ipa_fws` | `.rc` + `.b00`–`.b04` + `.elf` + `.mdt` (**8**) | **1 of 8** — the `.mdt` header only |
| `yupik_ipa_fws` | `.b00`–`.b04` + `.elf` + `.mdt` (**7**) | **0 of 7** |

So the 1-row corpus capture is header-only for one of two IPA firmware sets,
and the entire `yupik` set is uncaptured `[I]`. This is the same header-only
shape as the pdx235/pdx225 twins (#1929, #1911) `[S, via prior]`; here it is
corroborated by two independent public manifests that agree with each other
(unlike their ADSP/CDSP disagreements in #1933/#1936) `[F]`.

The manifests contain **0** `modem.img`, `md1img` and `amss` entries
`[S, external]`/`[N]`. They do list 12 / 8 `.mbn` files respectively, but those
are `evass*`, `tzwidevine`/`tzwvcpybuf` and `vpu20_*` images, not a cellular
modem payload `[S, external]`/`[I]`. Gate 0's `modem.img` hit is an unrelated
Snapdragon 888 note `[N]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/1** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- No ELF/MDT hash-segment decode, signature check, ISA measurement, IPA role
  proof or disassembly was performed `[N]`/`[U]`.
- The inventory has two `Xperia_1_II` rows: `pdx203` with
  `soc=Qualcomm SM8250 Snapdragon 865` (`soc_source=builds.csv`,
  `in_builds_csv=y`) and `pdx215` with a blank `soc` `[F]`; the codename is
  contested by #1934/#1937 and no cellular hardware claim is made `[U]`.
- No claim about why neither manifest's firmware segments appear in the corpus
  `[U]`.

## 5. Status

`modem` on Xperia_1_II is **present as 1 row / 7,276 B**, but the row is an
`ipa_fws.mdt` IPA firmware header, not a cellular modem image `[S, via prior]`.
Its md5 is shared only with the `Xperia_5_II` sibling, and both public pdx215
manifests list 15 `ipa_fws` split files (8 + 7) of which the corpus captured
one header. Deliverable is the filing-level census; container, role and
hardware claims remain `[U]`.
