# sony Xperia_10_V (pdx235) — `other` family (5 rows / 1,018,397 B: one device-unique codec, two Sony-sibling touch rows, two fleet payloads)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1930](https://github.com/adineo-cmd/open-device/issues/1930).

Gate −1: extends device work; `Xperia_10_IV/other.md` (#1912, the 7-row twin
with the same three sharing regimes), `Xperia_10_V/cdsp.md` (#1927, the
`evass.mdt` guard), `Xperia_10_V/adsp.md` (#1924, fleet sharing contrast),
`research/fleet/other-touch.md`, `research/fleet/qualcomm-modem-mdt-hash-attestation.md`
and `research/fleet/second-device-larry.md` are cited and reused, not rebuilt.
Gate 0: comment 7269885701 — 5 exact GitHub code-search queries, **PARTIAL**:
0 / 0 / 1 / 2 / 4 hits, all vendor manifests or kernel defconfig; no public
decoder for these payloads.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; public `pdx235-vendor.mk`; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 5 rows `[F]`

| filename | bytes | md5 | `db_type` | devices with this md5 |
|---|---:|---|---|---:|
| `focaltech_ts_fw_.bin` | 54,416 | `4552c8d82dc55c3d9a0c1eee611687e0` | `UNKNOWN` | **2** (`Xperia_10_IV`, this device) |
| `unified_ksqs.bin` | 796,357 | `dae8b801cf355844ec0f0d6d36569deb` | `FIRMWARE6` | **25** |
| `aw882xx_acf.bin` | 1,504 | `ecebed96eb598a745ba416001a54fbfb` | `CODEC` | **1** (this device) |
| `evass.mdt` | 8,068 | `2475ccea0aad83d9cd92aaeee3432d7a` | `ELF64` | **13** |
| `s6sy761_p213.bin` | 158,052 | `faf3c1a3a988a7f2ccaf58eb7cfcc1e9` | `TOUCHSCREEN5` | **2** (`Xperia_10_IV`, this device) |

Rows / bytes / distinct md5: **5 / 1,018,397 / 5** `[F]`. Verify
54,416 + 796,357 + 1,504 + 8,068 + 158,052 = **1,018,397 B** `[F]`. Four rows
are at `sony/pdx235/vendor/firmware`; `unified_ksqs.bin` is at
`sony/pdx235/vendor/gpu/kbc` `[F]`. `db_type` values are corpus columns, not
header reads `[I]`/`[N]`.

## 2. Three sharing regimes in one family `[F]`/`[I]`

- **Device-unique (1/5):** `aw882xx_acf.bin` (1,504 B) has an md5 found on no
  other device `[F]`. #1912 recorded the pdx225 twin's `aw882xx_acf.bin` at a
  different size (1,048 B) and a different device-unique md5, so the two Sony
  twins ship different Awinic codec payloads `[F, via prior]`.
- **Sony-sibling pair (2/5):** `focaltech_ts_fw_.bin` (54,416 B) and
  `s6sy761_p213.bin` (158,052 B) are each shared only with `Xperia_10_IV`
  `[F]`. Both md5s are byte-identical to the twin `[F]`; their filenames and
  sizes match too `[F, via prior]`.
- **Cross-vendor fleet (2/5):** `unified_ksqs.bin` (25 devices, Edge/Fairphone/
  Moto/Nord/Phone/Realme/Sony) and `evass.mdt` (13 devices) `[F]`/`[S, via
  prior]`.

So this family holds a device-unique payload, sibling-only touch payloads and
25-/13-device fleet payloads simultaneously — the same family-granularity
picture documented for the twin's `other` (#1912), `adsp` (#1924) and `boot`
(#1925) `[I]`. The twin has 7 rows because it additionally carries two Awinic
audio rows absent here (`aw8622x_haptic.bin`, `aw8622x_osc_rtp_12K_10s.bin`)
`[F, via prior]`; all five of this device's stems occur on the twin, and
**4 of the 5 are byte-identical**, the sole difference being
`aw882xx_acf.bin` (1,504 B here vs 1,048 B on the twin) `[F]`.

## 3. The `.mdt` guard and vendor-manifest bound `[S, via prior]`/`[S, external]`

`evass.mdt` (8,068 B, `ELF64`) is one of the three `.mdt` false-positive guards
documented in `Xperia_10_V/cdsp.md` (#1927) — an EVA/audio trustlet header, not
CDSP or a cellular modem `[S, via prior]`/`[I]`. The public
`blackshibe/android_vendor_sony_pdx235` `pdx235-vendor.mk` @ HEAD (122,629 B)
lists **44** `evass`/`evass-lt` split files, so the single corpus row is a
header-only capture of a much larger split image `[S, external]`/`[I]` — the
same shape as `ipa_fws.mdt` (#1929).

The manifest also lists **1** `s6sy761_p213.bin` and **1**
`unified_ksqs.bin` at the same `vendor/gpu/kbc` path as the corpus `[S,
external]`. It lists **zero** `aw882xx`, `aw86*`, `focaltech` or `ts_fw`
entries `[S, external]`. So three of the five stems are independently
corroborated and two are corpus-only `[I]`; the Gate 0 `focaltech` hits are
kernel defconfig/device.mk references, not a captured firmware payload `[U]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/5** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  #1912 recorded 3/7 local matches for the twin (EVA and KBC among them); none
  is asserted here `[F, via prior]`.
- No container parse, hash-segment decode, signature check, ISA measurement or
  disassembly was performed for any of the five rows `[N]`/`[U]`.
- `db_type` values `UNKNOWN`/`CODEC`/`ELF64`/`TOUCHSCREEN5`/`FIRMWARE6` are
  corpus labels, not verified functional roles `[I]`/`[U]`.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer haptic/audio/touch hardware
  capability `[U]`.
- No bytes were fetched or committed.

## 5. Status

`other` on Xperia_10_V is **present as 5 rows / 1,018,397 B / 5 md5**: one
device-unique Awinic codec row, two Sony-sibling touch rows and two
cross-vendor fleet payloads. Three of five stems appear in a full public
pdx235 vendor manifest; the EVA row is a header-only capture. Deliverable is
the filing-level census; all byte-level and hardware claims remain `[U]`.
