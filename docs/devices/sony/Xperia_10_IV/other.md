# sony Xperia_10_IV (pdx225) — `other` family (7 rows / 1,138,811 B: three device-unique, two Sony-sibling, two fleet payloads)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1912](https://github.com/adineo-cmd/open-device/issues/1912).

Gate −1: extends device work; `Xperia_10_IV/cdsp.md` (#1909, the three `.mdt`
guards), `bt.md` (#1908), `adsp.md` (#1906), `Xperia_10/other.md` (#1904),
`research/fleet/other-touch.md`, `research/fleet/qualcomm-modem-mdt-hash-attestation.md`
and `research/fleet/second-device-larry.md` are cited and reused, not rebuilt.
Gate 0: comment 7259072476 — 5 exact GitHub code-search queries, decision
**PARTIAL**; one zero count plus a public vendor-manifest fetch `[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. The 7 rows `[F]`

| filename | bytes | md5 | `db_type` | devices with this md5 |
|---|---:|---|---|---:|
| `aw8622x_haptic.bin` | 870 | `abe70db3ee45f4422a610ddcc092dd78` | `UNKNOWN` | **1** |
| `aw8622x_osc_rtp_12K_10s.bin` | 120,000 | `69eb943fa4b1467ac6c1b079c4028567` | `UNKNOWN` | 8 |
| `aw882xx_acf.bin` | 1,048 | `8d381894caa0f14a78a4ff865631b76b` | `CODEC` | **1** |
| `evass.mdt` | 8,068 | `2475ccea0aad83d9cd92aaeee3432d7a` | `ELF64` | 13 |
| `focaltech_ts_fw_.bin` | 54,416 | `4552c8d82dc55c3d9a0c1eee611687e0` | `UNKNOWN` | 2 |
| `s6sy761_p213.bin` | 158,052 | `faf3c1a3a988a7f2ccaf58eb7cfcc1e9` | `TOUCHSCREEN5` | 2 |
| `unified_ksqs.bin` | 796,357 | `dae8b801cf355844ec0f0d6d36569deb` | `FIRMWARE6` | 25 |

Rows / bytes / distinct md5: **7 / 1,138,811 / 7** `[F]`. The byte total verifies
as 870 + 120,000 + 1,048 + 8,068 + 54,416 + 158,052 + 796,357 = **1,138,811**
`[F]`. Six rows sit at `sony/pdx225/vendor/firmware`; `unified_ksqs.bin` is at
`sony/pdx225/vendor/gpu/kbc` `[F]`. `db_type` values are corpus columns, not
header reads here `[I]`/`[N]`.

## 2. Three sharing regimes in one family `[F]`/`[I]`

- **Device-unique (2/7):** the two Awinic audio rows `aw8622x_haptic.bin` (870 B)
  and `aw882xx_acf.bin` (1,048 B) have md5s found on no other device `[F]`.
- **Sony-sibling pair (2/7):** `focaltech_ts_fw_.bin` (54,416 B) and
  `s6sy761_p213.bin` (158,052 B) are each shared only with `Xperia_10_V` `[F]`.
  The touchscreen pair is therefore a sibling-level payload, while the smaller
  Awinic haptic/codec rows are device-unique `[I]`.
- **Cross-vendor fleet (3/7):** `aw8622x_osc_rtp_12K_10s.bin` (8 devices:
  `Edge_30`, `Edge_30_Neo`, `FP5`, `FP6`, `Phone_1`, `Phone_2`, `Pro_1X`,
  `Xperia_10_IV`), `evass.mdt` (13 devices) and `unified_ksqs.bin` (25 devices
  across Edge, Fairphone, Moto, Nord, Phone, Realme and Sony) `[F]`.

This is the same family-granularity picture found for `adsp` (#1906) and the
`Xperia_10_IV` boot chain (#1907): one device can hold wholly unique,
sibling-only and fleet-wide payloads simultaneously `[I]`.

## 3. The `.mdt` guard and the vendor-manifest bound `[S, via prior]`/`[S, external]`

`evass.mdt` (8,068 B, `ELF64`) is one of the three `.mdt` false-positive guards
documented in `cdsp.md` (#1909) — it is an EVA (DSP trustlet) header, not CDSP
or a cellular modem `[S, via prior]`/`[I]`. The public vendor manifest
(`XperiaLabs/vendor_sony_pdx225` `pdx225-vendor.mk` @ `main`, 270,175 B) lists
**44** `evass`/`evass-lt` split files (22 each, `.b00`–`.b15` + `.mdt`/`.mbn`
patterns), so the single corpus row is 1 of at least 23 files per split image
`[S, external]`/`[I]` — the same header-only capture shape recorded for
`ipa_fws.mdt` (#1911).

The manifest also lists **3** `aw8622x` files (haptic, RTP, and a third
`aw8622x_rtp.bin`), **2** `aw882xx` (`aw882xx_cali_32` binary plus
`aw882xx_acf.bin`), **1** `s6sy761_p213.bin` and **1** `unified_ksqs.bin` at the
same `vendor/gpu/kbc` path `[S, external]`. It lists **zero** `focaltech` or
`ts_fw` entries despite the corpus's `focaltech_ts_fw_.bin` row `[S, external]`.
So six of the seven stems are independently corroborated by the vendor drop,
while the touchscreen firmware is corpus-only `[I]`.

## 4. Local payload matches `[F]`/`[S, via prior]`

**3/7** rows have byte-identical local payloads by md5 in `data-fetch/` `[F]`:

- `aw8622x_osc_rtp_12K_10s.bin` ≡
  `second-device/instantnoodle/tree-odm/firmware/aw8697_rtp.bin` `[F]` — a
  filename alias across two Awinic haptic families `[I]`;
- `evass.mdt` ≡ `second-device/larry/tree-vendor/firmware/evass.mdt` `[F]`;
- `unified_ksqs.bin` ≡ `second-device/larry/tree-vendor/gpu/kbc/unified_ksqs.bin`
  `[F]`.

`research/fleet/second-device-larry.md` already credited the latter two as
exact local matches `[S, via prior]`; no payload bytes were re-read for this
issue `[N]`. The four unmatched rows are the two unique Awinic files, the
Focaltech firmware and the `s6sy761` touchscreen image `[F]`.

## 5. Honest negatives `[N]`/`[U]`

- No container parse, hash-segment decode, signature check, ISA measurement or
  disassembly was performed for any of the seven rows `[N]`/`[U]`.
- `db_type` values `UNKNOWN`/`CODEC`/`ELF64`/`TOUCHSCREEN5`/`FIRMWARE6` are
  corpus labels, not verified functional roles `[I]`/`[U]`.
- The mainline device tree for `pdx225` contains an `s6sy761` node label in
  search results `[F, from Gate 0 counts]`, but no kernel source was read and
  no on-device touchscreen claim is made `[U]`.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`) `[F]` is not
  used to infer haptic/audio/touch hardware capability `[U]`.
- No bytes were fetched or committed.

## 6. Status

`other` on Xperia_10_IV is **present as 7 rows / 1,138,811 B / 7 md5**: three
families (Awinic audio, EVA trustlet header, touchscreen) plus two
cross-vendor fleet payloads. Sharing spans device-unique, Sony-sibling and
25-device regimes in one family; 3/7 rows have local payload matches and six of
seven stems appear in the public vendor manifest. Deliverable is the
filing-level census; all byte-level and hardware claims remain `[U]`.
