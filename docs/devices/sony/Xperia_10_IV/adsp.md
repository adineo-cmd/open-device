# sony Xperia_10_IV (pdx225) — `adsp` family (6 rows / 8,873,216 B, the 6-file `bm2n` platform fleet)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1906](https://github.com/adineo-cmd/open-device/issues/1906).

Gate −1: extends device work; `docs/devices/sony/Xperia_10_IV/leverage-families.md`
(already lists these six rows), `research/laptop/qualcomm-adsp-bm2n-fleet.md`,
`research/laptop/qualcomm-adsp-bm2n-container-header.md` (48/48 load-header and
segment-table invariants), `research/laptop/qualcomm-adsp-mdt-hash-attestation.md`
(the separate PIL MDT class), `research/fleet/second-device-larry.md` (6/6 byte
matches for the local `larry` copies), `Xperia_10/adsp.md` (#1897, the absence
contrast) and `qualcomm-adsp-bm2n-variant-matrix.md` are cited and reused, not
rebuilt. Gate 0: comment 7257513669 — 5 exact GitHub code-search queries,
**PARTIAL**; one zero count, the rest this repo's fleet docs and vendor
manifests, no public container spec.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`, `[M, via
prior]`. No payload bytes were read for this issue.

## 1. The 6 rows `[F]`

| file | bytes | md5 (`db_type=MODEM`) | devices with this md5 |
|---|---:|---|---:|
| `bm2n06.bin` | 864,824 | `9010bb1a7c08222a058aaef7edd938c6` | 25 |
| `bm2n08.bin` | 3,091,896 | `1275a2d212e5bccce734d3055ff10156` | 25 |
| `bm2n12.bin` | 2,623,528 | `5c86c8fcc7451f51e11d38276253aac8` | 26 |
| `bm2n13.bin` | 1,106,944 | `bf635d9084b54633526f9ad8a84d299b` | 25 |
| `bm2n14.bin` | 103,168 | `805176afaae27821520b79647fa5d498` | 26 |
| `bm2n15.bin` | 1,082,856 | `2ce8163cda60f33cbf2b50f03a3d0ea1` | 26 |

Rows / bytes / distinct md5: **6 / 8,873,216 / 6** — no duplicates, one path
`sony/pdx225/vendor/lib/rfsa/adsp` `[F]`. The byte total verifies as
864,824 + 3,091,896 + 2,623,528 + 1,106,944 + 103,168 + 1,082,856 = **8,873,216**
`[F]`. All six are `db_type=MODEM` despite sitting in `vendor/lib/rfsa/adsp`:
the type column tracks the upstream table, not the DSP role `[I]`. Fleet-wide
these six md5s recur on **25 or 26 devices each** `[F]`.

## 2. Platform-level identity, not a device-specific payload `[F]`/`[I]`

The exact `(filename, md5)` multiset is shared with `Xperia_10_V` (pdx235) and
`Xperia_5_III` (pdx214) — 6/6 with neither name nor md5 differing `[F]`. It is
also a 6-of-N exact subset of `OnePlus_9`, `OnePlus_9_Pro`, `OnePlus_9RT`,
`Realme_10_Pro` and `Realme_9_Pro` (each has 35 or 44 `adsp` rows, including the
six) `[F]`. Including this device, the six md5s appear across a 25–26-device
fleet spanning Sony, OnePlus, Realme, Motorola, Fairphone, Nord, Phone and
Edge identities `[F]`. This is the strongest cross-vendor sharing seen in the
Sony batch: the GPU and TZ rows of `Xperia_10` were shared by five Sony devices,
while these six are shared by a quarter of the matrix `[I]`.

This corrects the naive reading of the stub's "MODEM" label: `leverage-families.md`
listed the six rows as leverage blobs on this device, and #1897 already identified
the same six as the reason Sony siblings reach `adsp` while `Xperia_10` does not
`[F, via prior]`. The proper class is Qualcomm ADSP-region `bm2nXX.bin`
container payloads under `vendor/lib/rfsa/adsp` `[S, via prior]`/`[I]`.

## 3. Local payloads: 6/6 exact matches `[F]`/`[S, via prior]`

Unlike every other device in this batch, **all six md5s have byte-identical local
copies** under `data-fetch/second-device/larry/tree-vendor/lib/rfsa/adsp/`
`[F]`. `research/fleet/second-device-larry.md` established these six as
`6/6 EXACT MATCHES` against the OnePlus `larry` dump, including the
`bm2n12 ≡ bm2n37`, `bm2n14 ≡ bm2n55` and `bm2n15 ≡ bm2n31` filename aliases
`[S, via prior]`. So the pdx225 rows and the larry payloads are the same bytes
under different device folders `[I]`. No payload was re-fetched or re-read in
this issue, and no new byte-level claim is made `[N]`.

## 4. Container class, credited `[S, via prior]`/`[M, via prior]`

`qualcomm-adsp-bm2n-container-header.md` established the `bm2nXX.bin` container
on 48/48 files (12 distinct payloads): little-endian load base at `0x00`/`0x1c`,
build-id length at `0x08` and 7-hex-char ASCII build-id at `0x0c`, magic
`0xfa0000fa` at `0x14`, constant `4` at `0x18`, segment count at `0x20`, a
`(u32 addr, u32 flags)` segment table at `0x24`, and a self-describing
terminator `((~n & 0xffff) << 16) | n` `[M, via prior]`. Segment addresses are
load addresses, not file offsets `[M, via prior]`. The documented sample shows
`bm2n13.bin` carrying build-id `5371806`, load base `0x200000` and 3 segments
`[M, via prior]`; only ≤16-byte samples are recorded in that doc and none is
reproduced here `[N]`. The separate `adsp.mdt`/`adsp.bNN` PIL MDT hash-segment
class is documented in `qualcomm-adsp-mdt-hash-attestation.md` and is **not**
present on this device `[F]`/`[S, via prior]` — these are `bm2n` container files,
not MDT split images `[I]`.

## 5. Vendor-manifest corroboration `[S, external]`/`[I]`

`XperiaLabs/vendor_sony_pdx225` `pdx225-vendor.mk` @ `main` (270,175 B) lists
**25** `vendor/sony/pdx225/proprietary/vendor/lib/rfsa/adsp/` entries including
all six `bm2nXX.bin` files and 19 neighbouring ADSP libraries (aptX codecs,
`libadsp_*_skel.so`, `libapps_mem_heap.so`) `[S, external]`. So the six corpus
rows are a deliberate subset of a complete vendor ADSP directory, not a
capture accident `[I]`. No public specification for `bm2nXX.bin` appeared in
the five code searches `[N]`.

## 6. Inventory and honest negatives `[F]`/`[N]`/`[U]`

- `sony`/`pdx225`, `soc=Qualcomm SM6375 Snapdragon 695` with
  `soc_source=builds.csv`, `in_builds_csv=y` in `device-inventory.csv` `[F]`;
  this issue does not re-derive silicon identity from a payload `[U]`.
- `db_type=MODEM` is the corpus column; no modem function is claimed for these
  files `[I]`/`[U]`.
- No ELF parse, hash-segment decode, signature check, ISA measurement or
  disassembly was performed in this issue `[N]`/`[U]`.
- No claim is made about on-device DSP capability or why the same six bytes are
  shipped across 25–26 device identities `[U]`.
- No bytes were fetched or committed.

## 7. Status

`adsp` on Xperia_10_IV is **present as 6 rows / 8,873,216 B / 6 md5**, the
six-file `bm2n06/08/12/13/14/15` platform fleet. They are byte-identical to two
Sony siblings and a 25–26-device cross-vendor fleet, all six match local payloads
in the `larry` tree, and the vendor manifest lists them within a 25-file ADSP
directory. Container structure is credited from prior byte-level work; no new
byte claims are made.
