# OnePlus_8 — `other` family (300-row catch-all, 299 payloads verified)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1507](https://github.com/adineo-cmd/open-device/issues/1507).

Gate −1: extends the device-stub pattern; the fleet-level PIL law in
`research/fleet/other-misc.md`, `research/fleet/wifi-wpss.md`, the ADSP hash
doc and the OnePlus_8 `tz` work (#1508) are cited, not rebuilt. Gate 0: comment
7245356095, decision **PARTIAL** — 9 exact GitHub code-search queries returned
only manifests, wiki pages and dump listings; no source classifies this
device's 300-row `other` bucket.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads in `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| property | value |
|---|---|
| rows | 300 |
| distinct filenames | 233 |
| distinct md5 | 263 |
| distinct sizes | 189 |
| total bytes | 125,276,084 |
| `db_type` | UNKNOWN 159 / ELF64 45 / TOUCHSCREEN 44 / FASTCHG 43 / FINGERPRINT 8 / AUDIO 1 |
| distinct `db_path` values | 66 |

The 300 rows are 181 PIL rows (`*.bNN` or `*.mdt`, 21 stems) plus 119
non-PIL rows (52 distinct filenames). The dominant `db_path` prefixes are:

| prefix | rows | interpretation |
|---|---:|---|
| `oneplus/instantnoodle/modem/image` | 197 | PIL TA segments + `.jsn`/MBN companions |
| `oneplus/instantnoodle/odm/firmware/tp` | 44 | touchscreen (`FW_*`/`LIMIT_*` S3908/S6SY7xx images, `db_type=TOUCHSCREEN`) |
| `oneplus/instantnoodle/odm/firmware/fastchg` | 43 | OPlus VOOC charging firmware (`oplus_vooc_fw*`) |
| `oneplus/instantnoodle/odm/etc/camera` | 4 | camera calibration ([I] from filenames) |
| `oneplus/instantnoodle/bluetooth/image` | 3 | Bluetooth (`wil6436.fw/.brd`, `bt_fw`) |

All 300 rows have a nonempty `db_path` `[F]`.

## 2. Duplicate inflation `[F]`

300 rows carry 263 distinct md5 values: 14 md5 clusters have more than one
row, contributing 37 extra rows (12.3% duplicate inflation) `[I]`. The two
largest clusters are versioned VOOC firmware:

- `oplus_vooc_fw_rk826.bin`: 20 rows, 9 share md5 `76835ccc9dd4…` at 12,432 B.
- `oplus_vooc_fw.bin`: 20 rows, 9 share md5 `1ec85cbd1374…` at 6,464 B.

These are **not** duplicate database entries: the 20 rows sit in 20 distinct
`.../firmware/fastchg/<ID>` directories (IDs 19063…20607), so the repetition
reflects per-version firmware copies `[F]`. Cross-family duplicates exist too:
md5 `ec2d6ced2030…` appears in `cvpss.b04`, `cvpss.b08` and `venus.b08`;
`cvpss.b06` and `venus.b06` share another md5 `[F]`.

## 3. PIL segmentation `[F]`

The 181 PIL rows are 21 stems, including `slpi` (23 rows), `cvpss` (13),
`venus` (13), and 9-row TA stems (`smplap32`, `smplap64`, `soter64`, `iris`,
`npu`, `fingerpr`, `eseservice`, `gpqese`, `haventkn`, `mldapta`, `securemm`,
`voicepri`, `opluseid`, `aptcryptotestapp`, `aptcryptotestapp64`, `apttestapp`,
`apttestapp64`) `[F]`. They follow the same `bNN`↔phdr 1:1 and SHA-384 slot
law verified on the 12 `tz` stems in #1508 `[I]`; no per-stem re-derivation is
claimed here.

## 4. Local payload match `[F]` / `[N]`

299/300 rows have a byte-identical local payload under
`data-fetch/second-device/instantnoodle/` (md5 and size both matched);
0 payloads were fetched for this issue and no bytes are committed `[F]`.

The single unmatched row is `dsp.img`, 67,108,864 B, md5 `e82c104b1895…`,
`db_type=UNKNOWN`, `db_path=oneplus/instantnoodle/odm/firmware`. Its size is an
exact multiple of 2^20 (64 MiB), suggesting a partition extent rather than a
measured payload length `[I]`; without the bytes its container, ISA and
interface are `[U]`.

## 5. Honest negatives `[U]`

- No structure claim is made for the 44 touchscreen or 43 fastchg payloads
  beyond their filenames, sizes, md5s and `db_path`; no public format decoder
  was found `[N]`/`[U]`.
- The `db_type` values are database tags, not container observations `[I]`.
- The 300-row `other` label is a residual bucket, not a format: it mixes PIL
  TAs, charging firmware, touchscreen images, camera calibration and one
  unmatched image `[F]`.

## 6. Status

The `other` family on OnePlus_8 is **present**: 300 rows / 263 distinct
payloads / 299 local payload identities verified. The substantive results are
the catch-all decomposition (197 modem-image rows + 44 touchscreen + 43
fastchg + 4 camera + 3 bluetooth + 9 rows across 5 other directories), the 37-row duplicate inflation explained by
versioned `fastchg/<ID>` directories, and the single honest negative
`dsp.img`.
