# OnePlus_8_Pro — `bt` family (3 rows, exact OnePlus_8 twins)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1521](https://github.com/adineo-cmd/open-device/issues/1521).

Gate −1: extends the device-stub pattern; #1503 (OnePlus_8 `bt`: FAT16 image
plus two FAT-resident NV files) is cited and reused, not rebuilt. Gate 0:
comment 7246162441, decision **PARTIAL** — 5 exact GitHub code-search queries
returned blogs, vendor manifests and device property files; no source proves
the twin relationship.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and twin proof `[F]`

| property | OnePlus_8 | OnePlus_8_Pro |
|---|---:|---:|
| rows | 3 | 3 |
| distinct filenames / md5 | 3 / 3 | 3 / 3 |
| total bytes | 464,040 | 464,040 |

The two devices' `(filename, size, md5)` triple sets are **identical** — 0
triples unique to either device `[F]`: `bluetooth.img` (454,656 B),
`htnv10.bin` (3,569 B), `htnv20.bin` (5,815 B) `[F]`.

All 3 Pro rows have byte-identical local payloads (3/3 md5 + size matched, 0
unmatched) `[F]`. No payload was fetched and no bytes are committed.

## 2. Transferred structure `[I]`

The bytes are the same ones parsed in #1503, so the following transfer
without re-derivation `[I]`: `bluetooth.img` is FAT16 (OEM MSDOS5.0, 4,096
B/sector, 4 sectors/cluster, 512 root entries, sig `0x55aa`) and the two
`htnv*.bin` files are FAT-resident with 8.3 short names
`PCAFUI~2_GZOYAZ~2.BIN` / `PCAFUI~2_LSB5SP~2.BIN` `[F, via #1503]`.

## 3. Honest negatives `[N]` / `[U]`

- No Pro-specific BT filename, md5 or size exists in the corpus `[F]`.
- TLV decoding of the related `htbtfw*.tlv` files (indexed under `other`) is
  `[U]`; no decoder claimed.
- `db_type=BLUETOOTH` is a database tag `[I]`.

## 4. Status

`bt` on OnePlus_8_Pro is **present** and byte-identical to OnePlus_8: 3 rows,
3 local identities. The deliverable is the twin proof; the structural
analysis stays credited to #1503.
