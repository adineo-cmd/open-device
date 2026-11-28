# OnePlus_8 — `bt` family (3 rows, all payloads verified)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1503](https://github.com/adineo-cmd/open-device/issues/1503).

Gate −1: extends the device-stub pattern; `research/fleet/wifi-wpss.md` and
`research/fleet/bdwlan-format.md` are credited for the path/FAT methods,
neither is rebuilt. Gate 0: comment 7245727360, decision **PARTIAL** — 5 exact
GitHub code-search queries returned kernel `btqca.c` drivers, device wikis and
porting plans; no source classifies this device's 3-row `bt` family.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| filename | size (B) | md5 prefix | `db_type` | `db_path` |
|---|---:|---|---|---|
| `bluetooth.img` | 454,656 | `795b22dd1f4b…` | BLUETOOTH | `oneplus/instantnoodle/radio` |
| `htnv10.bin` | 3,569 | `32a41273cf5d…` | BLUETOOTH | `oneplus/instantnoodle/bluetooth/image` |
| `htnv20.bin` | 5,815 | `0ef258eae9e2…` | BLUETOOTH | `oneplus/instantnoodle/bluetooth/image` |

3 rows / 3 filenames / 3 md5 / 464,040 B total. All 3 rows have a
byte-identical local payload (md5 + size matched): `bluetooth.img` at the tree
root, the two `htnv*.bin` files under both `bt-fat-lfn/` (long names) and
`bt-fat/` (short 8.3 names) `[F]`.

## 2. FAT16 partition image `[F]`

`bluetooth.img` carries a FAT16 boot sector: OEM `MSDOS5.0`, bytes/sector 4096,
sectors/cluster 4, 1 reserved sector, 2 FAT copies, 512 root entries, 3
sectors/FAT, signature `0x55aa` `[F]`. Its size, 454,656 B, is an exact multiple
of the 4,096 B sector size (111 sectors) `[I]`. It is a filesystem container,
not an ELF or TLV payload `[F]`.

The two `htnv*.bin` files are FAT-resident files extracted from this image:
their long names map to 8.3 short names `PCAFUI~2_GZOYAZ~2.BIN` and
`PCAFUI~2_LSB5SP~2.BIN` `[F]`. First-16-byte samples: `htnv10.bin`
`02ed0d00020006000000000000000000`, `htnv20.bin`
`02b31600020006000000000000000000` `[F]`.

## 3. Related payloads outside this family `[F]`

The Bluetooth firmware TLVs `htbtfw10.tlv` (129,964 B, md5 `31268dce0c6b…`),
`htbtfw20.tlv` (205,836 B, md5 `2112a11856e5…`) and `htbtfw20.ver` (36 B) are
indexed under `blob_family=other`, not `bt`, at the same
`bluetooth/image` path `[F]`. This is a database-bucketing artifact: the `bt`
family covers the partition and its NV calibration files, while the TLVs are
residual `[I]`. Their TLV format is not decoded here `[U]`.

## 4. Honest negatives `[U]`

- No claim about the internal structure of `htnv*.bin` beyond the hex samples
  above; no public decoder was found `[N]`/`[U]`.
- The FAT image's directory structure was not fully enumerated here; only the
  two matrix-indexed files and their short-name mapping are reported `[F]`.
- `db_type=BLUETOOTH` is a database tag, not a container observation `[I]`.

## 5. Status

The `bt` family on OnePlus_8 is **present**: 3 rows / 3 payloads, all matched
locally. The substantive facts are the FAT16 partition geometry, the two
FAT-resident NV files, and the correct placement of the `htbtfw*.tlv` firmware
in the `other` bucket. Deep decoding remains `[U]`.
