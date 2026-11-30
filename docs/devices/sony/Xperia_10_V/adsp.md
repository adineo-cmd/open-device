# sony Xperia_10_V (pdx235) — `adsp` family (6 rows / 8,873,216 B, the 6-file `bm2n` platform fleet)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1924](https://github.com/adineo-cmd/open-device/issues/1924).

Gate −1: extends device work; `docs/devices/sony/Xperia_10_V/leverage-families.md`
(already lists these six rows), `docs/devices/sony/Xperia_10_V/gpu.md` (#1928,
same-device whole-device twin diff), `research/laptop/qualcomm-adsp-bm2n-fleet.md`,
`qualcomm-adsp-bm2n-container-header.md` (48/48-measured container),
`qualcomm-adsp-bm2n-variant-matrix.md` (all six identities public),
`qualcomm-adsp-mdt-hash-attestation.md` (separate PIL MDT class), and
`docs/devices/sony/Xperia_10_IV/adsp.md` (#1906, byte-identical pdx225 twin) are
cited and reused, not rebuilt. Gate 0: comment 7269398378 — 5 exact GitHub
code-search queries, **PARTIAL**: only manifests/CSV hits and two zero counts,
no public format decoder or interface documentation. DELTA: apply the already
verified prior art to this pdx235 census; document cross-device identity and the
honest `[U]` limits. No payload bytes were fetched or committed.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; `python3 -I` stdlib only. Evidence classes: `[F]`
command-verified, `[I]` inference, `[N]` negative, `[U]` unknown, `[S, via
prior]` prior study, `[S, external]` public vendor manifest, `[M, via prior]`
prior byte measurement.

## 1. Census `[F]`

| property | value |
|---|---|
| rows | **6** of the device's 20 (30.0 %) |
| bytes | **8,873,216** (6.5328 % of the device's 135,826,337 B slice) |
| distinct md5 / filename / path | 6 / 6 / 1 |
| path | `sony/pdx235/vendor/lib/rfsa/adsp` |
| `db_type` | `MODEM` on 6/6 |
| `interface_documented` | `n` on 6/6 (and 20/20 device rows) |
| `isa_identified`, `sha256_if_listed` | empty on 6/6 |

| file | bytes | md5 (`db_type=MODEM`) | devices with this md5 |
|---|---:|---|---:|
| `bm2n06.bin` | 864,824 | `9010bb1a7c08222a058aaef7edd938c6` | 25 |
| `bm2n08.bin` | 3,091,896 | `1275a2d212e5bccce734d3055ff10156` | 25 |
| `bm2n12.bin` | 2,623,528 | `5c86c8fcc7451f51e11d38276253aac8` | 26 |
| `bm2n13.bin` | 1,106,944 | `bf635d9084b54633526f9ad8a84d299b` | 25 |
| `bm2n14.bin` | 103,168 | `805176afaae27821520b79647fa5d498` | 26 |
| `bm2n15.bin` | 1,082,856 | `2ce8163cda60f33cbf2b50f03a3d0ea1` | 26 |

864,824 + 3,091,896 + 2,623,528 + 1,106,944 + 103,168 + 1,082,856 =
**8,873,216 B** `[F]`. `db_type=MODEM` is the corpus classification, not a claim
that these are modem images: they sit under `vendor/lib/rfsa/adsp` `[I]`.
`#1928` already verified that this device's **whole-device** twin diff is
family-selective: all six ADSP md5s are identical to `Xperia_10_IV` while
`boot`/`wifi`/`other` rows differ `[F, via prior]`.

## 2. Platform-level identity, credited `[F]`/`[S, via prior]`/`[I]`

The exact `(filename, md5)` multiset is identical to `Xperia_10_IV` (pdx225) and
`Xperia_5_III` (pdx214) — **6/6** with neither name nor md5 differing `[F]`. Each
md5 recurs on **25 or 26 devices**, spanning Sony, OnePlus, Realme, Motorola,
Fairphone, Nothing, Edge and other identities `[F]`. `Xperia_10/adsp.md` (#1897)
already identified this six-file set as the reason the `kirin`-era Sony siblings
have zero ADSP rows while SM6375/SM8350 Sony devices do `[F, via prior]`.

`research/laptop/qualcomm-adsp-bm2n-variant-matrix.md` located all six exact DB
identities in public vendor trees (OnePlus `sm8350-common`, Motorola
`sm7325-common`, Sony `sm6375-common` etc.) `[S, via prior]`; these rows are
platform-common `bm2nXX.bin` payloads, not device-unique firmware `[I]`.

## 3. Container and interface facts, credited `[S, via prior]`/`[M, via prior]`

`research/laptop/qualcomm-adsp-bm2n-container-header.md` measured the container
on **48/48** files: little-endian load base at `0x00`/`0x1c`, build-id length at
`0x08`, 7-hex-char ASCII build-id at `0x0c`, magic `0xfa0000fa` at `0x14`,
constant `4` at `0x18`, segment count at `0x20`, `(u32 addr, u32 flags)` segment
table at `0x24`, and a self-describing terminator `((~n & 0xffff) << 16) | n`
`[M, via prior]`. Segment addresses are load addresses, not file offsets; the
documented sample shows `bm2n13.bin` with build-id `5371806`, load base
`0x200000` and 3 segments `[M, via prior]`. No bytes are re-read or reproduced
here `[N]`.

The separate PIL `adsp.mdt`/`adsp.bNN` hash-segment class documented in
`qualcomm-adsp-mdt-hash-attestation.md` is **not** present on this device `[F]`;
these six rows are `bm2n` container files, not split MDT images `[I]`. No public
specification for the container appeared in the five Gate 0 searches `[N]`.

## 4. Vendor-manifest corroboration `[S, external]`/`[I]`

`blackshibe/android_vendor_sony_pdx235` `pdx235-vendor.mk` @ HEAD (122,629 B)
lists **six** `bm2n` filenames (`bm2n06`, `08`, `12`, `13`, `14`, `15`) among
ADSP libraries (aptX codecs, `libadsp_*_skel`, `libapps_mem_heap`) `[S,
external]`. Its tree contains six `proprietary/vendor/lib/rfsa/adsp/bm2n*.bin`
entries at exactly the six corpus sizes `[S, external]`. Two smaller
`pdx235-vendor.mk` drops (`TheMuppets/…` 10,968 B; `sony-sm6375/…` 11,001 B)
list **0** `bm2n` lines `[S, external]`. So the corpus subset is corroborated by
a fuller public vendor drop; the smaller manifests are partial `[I]`. No public
format documentation appeared in any manifest `[N]`.

## 5. Inventory and honest negatives `[F]`/`[N]`/`[U]`

- `sony`/`pdx235`, `soc=Qualcomm SM6375 Snapdragon 695` with
  `soc_source=builds.csv`, `in_builds_csv=y` in `device-inventory.csv` `[F]`;
  no silicon claim is derived from a payload `[U]`.
- **0/6** md5s have a local payload under the workspace `data-fetch/` trees;
  no data-fetch directory is present in this workspace now `[F]`/`[N]`. No bytes
  were fetched in this issue `[N]`.
- No new ELF parse, hash-segment decode, signature check, ISA measurement or
  disassembly was performed `[N]`/`[U]`; interface status remains `n` in the
  corpus `[F]`.
- No claim is made about on-device DSP capability or why identical bytes ship
  across 25–26 device identities `[U]`.

## 6. Status

`adsp` on Xperia_10_V is **present as 6 rows / 8,873,216 B / 6 md5**, the
six-file `bm2n06/08/12/13/14/15` platform fleet, byte-identical to the
`Xperia_10_IV` and `Xperia_5_III` twins and shared with a 25–26-device fleet.
Container structure is credited from prior byte-level work, and a full public
vendor manifest corroborates the six rows; no new byte-level claim is made.
