# xiaomi Redmi_K60_Pro — `other` family (324 rows / 197,642,527 B, residual catch-all)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1876](https://github.com/adineo-cmd/open-device/issues/1876).

Gate −1: extends device work; `research/laptop/fragmentation-half.md` and
`fragmentation-summary.json` (21-device `oem_*_null.txt` empty-file cluster),
`research/drivers/unknown.md` (48 zero-byte rows, empty-file md5),
`docs/devices/xiaomi/Mi_13/other.md` and `Mi_12T_Pro/other.md` (same `oem_*`
group), `research/fleet/other-touch.md`, `research/drivers/audio.md`, #1849
(`Redmi_10S/other.md`), #1870 (`adsp.md`) and #1875 (`modem.md`) are cited and
reused, not rebuilt. Gate 0: comment 7254506787 — 5 exact GitHub code-search
queries, decision **PARTIAL**; one zero count, no external decomposition.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. Verdict and decomposition `[F]`

`other` is the residual catch-all of this device's 630-row census: **324 rows /
197,642,527 B / 259 distinct md5** across 10 `db_path` values `[F]`.
`db_type`: `UNKNOWN` 246 · `ELF64` 61 · `FINGERPRINT` 9 · `AUDIOAMP` 4 ·
`TOUCHSCREEN` 2 · `NFC` 1 · `CERT` 1 `[F]`. A single verified pass partitions
the rows by `blob_subfamily` with disjoint sums `[F]`:

| subfamily | rows | bytes | md5 | `db_type` mix |
|---|---:|---:|---:|---|
| `misc` | 292 | 145,203,252 | 233 | UNKNOWN 231 · ELF64 60 · CERT 1 |
| `camera` | 16 | 37,736,922 | 13 | UNKNOWN 13 · TOUCHSCREEN 2 · ELF64 1 |
| `fingerprint` | 9 | 14,019,761 | 8 | FINGERPRINT 9 |
| `touch` | 2 | 447,488 | 1 | UNKNOWN 2 |
| `nfc` | 1 | 219,688 | 1 | NFC 1 |
| `audio` | 4 | 15,416 | 4 | AUDIOAMP 4 |

Path concentration: `modem/image` 240 rows (231 `misc` + 9 `fingerprint`),
`bluetooth/image` 54 `misc`, `odm/etc/camera` 12, `odm/firmware` 8,
`vendor/firmware` 3, `odm/etc/camera/mi_tuning` 2, `modem/image/kiwi` 2, and
one each at `radio`, `odm/etc/audio`, `vendor/gpu/kbc` `[F]`.

## 2. Named groups `[F]`/`[I, via prior]`

- **`fingerprint`** (9 rows, 14,019,761 B): a Qualcomm PIL split image
  `fingerpr.b00`–`b08` at `modem/image`, with distinct md5 on `b01`,
  `b03`, `b04`, `b06`, `b07` reusing a segment md5 and tiny `b00/b02/b05/b08`
  `[F]`. Largest segment `fingerpr.b01` (8,814,764 B) `[F]`. Byte-level decode
  is `[U]`.
- **`camera`** (16 rows, 37,736,922 B): `CAMERA_ICP.mdt` (5,484 B, `ELF64`),
  four 8,128-B `CFR_para_UW_V01*.bin` variants, an `altekldc` tuning set whose
  `segmodel.bin` dominates at 25,783,952 B, two `anc_*.bin` files tagged
  `TOUCHSCREEN`, and `mage_yuv_hdr_opencl.bin` (260,780 B) `[F]`. The
  `unified_ksqs.bin` companion sits at `vendor/gpu/kbc` `[F]`. Container/ISA of
  each is `[U]`.
- **`audio`** (4 rows, 15,416 B): the Cirrus Logic `cs35l41` amplifier pair
  `B-/T-cs35l41-dsp1-spk-cali.bin` (2,112 B each) and `-prot.bin` (5,596 B
  each) `[F]`. `research/drivers/audio.md` documents the `AUDIOAMP` fleet
  `[S, via prior]`; no bytes were read here.
- **`touch`** (2 rows, 447,488 B): `goodix_firmware_m11.bin` and
  `goodix_firmware_m11_new.bin`, both 223,744 B and one shared md5 `[F]`.
  `research/fleet/other-touch.md` documents the Goodix container fleet
  `[S, via prior]`; whether these two are the same build under two names is
  `[F]` by md5 identity.
- **`nfc`** (1 row): `st54j_fw.bin` (219,688 B, `NFC`) at `vendor/firmware` `[F]`.
- **`misc`** (292 rows, 145,203,252 B): dominated by 231 rows at
  `modem/image` and 54 at `bluetooth/image`, mostly `UNKNOWN`/`ELF64` split
  images and firmware blobs. Two rows are the zero-byte `oem_hw_null.txt` and
  `oem_sw_null.txt` (empty-file md5 `d41d8cd98f00b204e9800998ecf8427e`) `[F]`.
  Prior research established that this md5 is fleet-shared with 34 devices as
  a platform placeholder, not firmware content `[S, via prior]`/`[F, via prior]`.

## 3. Local payload negatives `[N]`/`[U]`

- A recursive md5 scan of `data-fetch/` found only the **empty-file md5**:
  the 2 zero-byte `oem_*_null.txt` rows match empty files across the local
  trees, which is a degenerate identity, not a payload `[F]`/`[I]`.
- **0/322** non-empty rows have a local md5 match `[F]`.
- No container, ELF, ISA, checksum or signature bytes were inspected in this
  issue `[N]`/`[U]`. No claim is made about any on-device hardware or why
  these rows were not classified into named families `[U]`.

## 4. Status

`other` on Redmi_K60_Pro is **present as 324 rows / 197,642,527 B**, a
residual bucket dominated by `misc`, with identifiable fingerprint, camera,
audio, touch and NFC groups, a fleet-wide placeholder md5 pair, and 0/322 real
local-payload matches. Structure and fleet facts are credited from prior
studies; no bytes were fetched or committed.
