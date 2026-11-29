# Realme_10_Pro — `cdsp` family (12 rows, metadata-only twin proof)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1828](https://github.com/adineo-cmd/open-device/issues/1828).

Gate −1: extends the device-stub pattern; #1837 (`Realme_9_Pro/cdsp.md`:
12-row split-PIL stem, exact twin, 0/12 locals), #1504 (OnePlus_8 CDSP QDSP6
PIL) and #1522 (8_Pro twin proof) are cited and reused, not rebuilt. Gate 0:
comment 7252078904 with Rule 1 correction (phrase "local fleet identities"
voided), decision **PARTIAL** — 5 exact GitHub code-search queries; the only
hit is this repo's generated `site/out/families/cdsp.html`, so no external
source classifies these rows.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local trees
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| property | value |
|---|---|
| rows | 12 |
| distinct filenames / md5 | 12 / 12 |
| total bytes | 3,061,891 |
| `db_type` | COMPUTE 11 / UNKNOWN 1 (`cdspr.jsn`) |
| `db_path` | all `realme/luigi/modem/image` |

Rows: `cdsp.mdt` (7,508 B), `cdsp.b00` (468), `b01` (7,040), `b02` (235,928),
`b03` (106,620), `b04` (1,100), `b05` (2,174,524), `b06` (23,164), `b08`
(447,492), `b09` (2,712), `b11` (54,932), `cdspr.jsn` (403) `[F]`.

The filename pattern matches #1837's CDSP stem: `b07`, `b10` and `b12` are
absent from the matrix `[F]`. In #1504 those gaps were proven to be
zero-`p_filesz` (BSS-only) program headers on the OnePlus_8 bytes `[F, via
#1504]`. For Realme_10_Pro no bytes are available, so the same explanation is
an inference from the identical filename gap, **not** a measured fact `[I]`/`[U]`.

## 2. Twin proof `[F]`

Realme_9_Pro has 12 CDSP rows at `realme/oscar/modem/image` with the same
12 `(filename, size, md5)` triples — 0 triples unique to either device `[F]`.
Only the path prefix differs (`luigi`→`oscar`) `[F]`. This is the same
fleet-wide CDSP identity pattern documented for the OnePlus 8 twins, but the
md5s differ from the OnePlus payloads, so no cross-family byte identity is
claimed `[I]`.

## 3. Local payload absence `[N]`

0/12 rows have a matching local payload by md5 in any `data-fetch/` tree `[F]`.
The `larry/` tree contains only `tree-vendor/bin/cdsprpcd` (an executable, not
a firmware segment) `[F, via #1837]`, and the CDSP segments themselves are in
the modem image, outside that extraction's scope `[F, via
second-device-larry.md]`. No payload was fetched and no bytes are committed.

## 4. Honest negatives `[U]`

- No ELF class, ISA, program-header count, digest table or signature claim is
  made: none of these files was read `[N]`/`[U]`.
- The zero-filesz explanation for missing `b07`/`b10`/`b12` is `[I]`, not `[F]`.
- `db_type` values are database tags, not container observations `[I]`.
- Whether the Realme CDSP payloads exist in an unindexed firmware build is
  `[U]`.

## 5. Status

`cdsp` on Realme_10_Pro is **present in the corpus**: 12 rows / 12 md5 /
3,061,891 B, byte-identical to Realme_9_Pro after a path rename. The
deliverable is the twin proof plus an honest 0/12 local-payload negative;
all structural explanation stays credited to #1504/#1837 as inference only.
