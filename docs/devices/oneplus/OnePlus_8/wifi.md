# OnePlus_8 — `wifi` family (32 rows, 30 payloads, all verified)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1509](https://github.com/adineo-cmd/open-device/issues/1509).

Gate −1: extends the device-stub pattern; `research/fleet/wifi-wpss.md` is
cited (it proves `wpss` is a path prefix splitting into board data, PIL
metadata and JSON), not rebuilt. `research/fleet/bdwlan-format.md` resolves a
TLV format for WCN3990/OnePlus_6 (19,152 B), a different chip and size class;
its TLV claims are **not** extended to the QCA6390 files here. Gate 0: comment 7245521141, decision
**PARTIAL** — 7 exact GitHub code-search queries returned manifests, wiki
pages and generic inventories. Rule 1: comment 7245527227 corrects my own
wrong Gate 0 DELTA count of "29 board files" (verified: 28).

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/modem-fat-lfn/`.
Stdlib Python 3 with `python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| property | value |
|---|---|
| rows | 32 |
| distinct filenames | 30 |
| distinct md5 | 30 |
| distinct sizes | 3 |
| total bytes | 10,900,712 |
| `db_type=WIFI` | 20 |
| `db_type=WIFI_BLUETOOTH` | 12 |
| `db_path=.../modem/image` | 30 |
| `db_path=.../modem/image/qca6390` | 2 |

The two path buckets hold the same two payloads: `amss20.bin` (4,372,624 B,
md5 `6cf546221183…`) and `m3.bin` (266,684 B, md5 `f729ca7ac4df…`) each
appear once under `modem/image` and once under `modem/image/qca6390`, so 32
rows represent **30 distinct payloads** `[F]`.

## 2. Board data `[F]`

The remaining 28 rows are `bdwlan.*` board-data files, all exactly **57,932 B**
with distinct md5s. Names: `bdwlan.e01`–`e19`, `bdwlan.e0a`–`e0f`,
`bdwlan.e1a`, `bdwlan.e25` and `bdwlan.elf` `[F]`.

Every one of the 28 is a genuine ELF32 little-endian `ET_DYN` (`e_type=2`)
image with `e_machine=40` (ARM) and size 57,932 B, verified by opening the
local payloads (28/28 identical classification) `[F]`. The `.eNN` suffixes are
board/revision labels; the file bodies are ELF images, not raw NVM blobs `[F]`.

`amss20.bin` is ELF32 ARM `ET_DYN` (4,372,624 B) and `m3.bin` is ELF32 ARM
`ET_REL` (`e_type=3`, 266,684 B) `[F]`.

## 3. Local payload match `[F]`

All 32 rows have a byte-identical local payload under
`modem-fat-lfn/image_qca6390_<filename>` (32/32 md5 + size matched, 0
unmatched). No payload was fetched for this issue and no proprietary bytes are
committed `[F]`.

## 4. Relation to `wpss` `[F]` / `[N]`

This family contains no `wpss.mdt`, no `bNN` split segments and no
`wlanpdr.jsn`. It is the `bdwlan*` board-data branch of the fleet-level
`wpss` path prefix described in `research/fleet/wifi-wpss.md`; the 57,932 B
ELF32 images are board calibration, not the PIL-split `wpss.mdt`+`b00..b12`
image `[F]`. The 73-device headline in `wifi-wpss.md` is a `bdwlan` figure;
this device is one of those 73 `[F]`.

## 5. Honest negatives `[U]`

- No claim is made about the contents or signature state of the 28 board
  images beyond ELF header fields; payload decoding is `[U]`.
- The `.eNN` revision-label semantics are not documented publicly `[U]`.
- `db_type=WIFI` vs `WIFI_BLUETOOTH` is a database tag, not a hardware or
  container distinction `[I]`; the two path-duplicated payloads carry
  `WIFI_BLUETOOTH`, the 28 board files carry `WIFI` `[F]`.

## 6. Status

The `wifi` family on OnePlus_8 is **present**: 32 rows / 30 payloads, all
matched locally. The structural facts are the exact board-image cohort (28
ELF32/ARM `ET_DYN` files at one size) and the two path-duplicated
`WIFI_BLUETOOTH` payloads. Deep decoding remains `[U]`.
