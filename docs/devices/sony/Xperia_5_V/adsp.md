# Sony Xperia_5_V — ADSP family (metadata-only census)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1969](https://github.com/adineo-cmd/open-device/issues/1969).

Gate −1: extends the device stub pattern used in `docs/devices/sony/Xperia_5_II/leverage-families.md`
and the family-level ADSP work in `research/laptop/qualcomm-adsp-bm2n-container-header.md`,
`-fleet-content.md`, `-variant-matrix.md`, `qualcomm-adsp-mdt-hash-attestation.md`.
Gate 0: comment 7244914267, decision **PARTIAL** — 14 exact GitHub code-search
queries and 3 web searches found only payload manifests; no format decoder or
interface documentation exists. Rule 1: comment 7244921547 corrects my own
wrong "21-file" cluster count in the Gate 0 DELTA (verified count: 16).

Input: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 rows).
No payload on disk, no payload fetched, no proprietary bytes. Stdlib Python 3
with `python3 -I`, `csv`/`collections` only. Evidence classes: `[F]` fact
(command-verified), `[I]` inference, `[N]` negative, `[U]` unknown.

## 1. Census `[F]`

| property | value |
|---|---|
| rows | 45 |
| devices | 1 (`Xperia_5_V`) |
| vendor | `sony` on 45/45 |
| `db_type` | `MODEM` on 45/45 |
| distinct filenames | 45 |
| distinct md5 | 30 |
| distinct sizes | 30 |
| size ↔ md5 pairs | 30 (bijection) |
| rows with no md5 | 0 |
| total bytes | 230,950,456 |

The 45 filenames use two prefix families:

| prefix | rows | bytes | md5 | sizes |
|---|---:|---:|---:|---:|
| `bm3a68v08s11n*` | 14 | 180,228,960 | 14 | 14 |
| `bm3a73v08s11n*` | 31 | 50,721,496 | 16 | 16 |

The name stem follows `bm3a<generation>v08s11n<index>.bin`. Index numbers span
`n02`–`n53` with gaps; the numbering is not contiguous `[F]`. Size↔md5 is a
bijection (30 sizes, 30 md5, 30 pairs), so each distinct payload has exactly one
size on this device `[F]`. This does **not** imply the size identifies the
payload fleet-wide — see §3.

## 2. The 16-file byte-identical cluster `[F]`

Sixteen of the 45 filenames share one md5 and one size:

- md5 `76063352ea0be968726175c5f7e99723`
- size 941,472 B
- names: `bm3a73v08s11n07.bin` and `bm3a73v08s11n13.bin` through
  `bm3a73v08s11n27.bin` (15 consecutive indices n13–n27).

The intervening names `n08`–`n12` have different md5s, so the range is **not**
simply n07–n27. Because all 16 filenames map to one payload, the 45 filenames
represent 30 distinct payloads — a 15-row duplicate inflation (33.3% of rows)
`[I]`.

## 3. Cross-device sharing `[F]`

The cluster md5 `76063352…` appears on 7 other devices: `Edge_40_Pro`, `Mi_13`,
`Mi_13_Pro`, `OnePlus_11_5G`, `OnePlus_12R`, `Poco_F6_PRo`, `Xperia_1_V`.
The `bm3a68` leaf `788337f733e4…` (`bm3a68v08s11n29.bin`, 18,229,016 B)
is shared with `Xperia_1_V`. Thus the `bm3a*` payloads are shared across Sony
and non-Sony devices, and the filenames are not device-unique `[F]`. `Xperia_1_V`
has the identical 45-row ADSP census as `Xperia_5_V` (same families and counts)
— a second generation carrying the same payload set `[I]`.

## 4. Honest negatives `[N]` / `[U]`

- **No payload on disk** for any of the 45 rows. No `bm3a68*`/`bm3a73*` file
  exists in the local trees; no fetch was attempted. Container layout, ELF/ISA
  proof, segment tables, signature rules and load interfaces are `[U]` and are
  **not** asserted.
- `db_type=MODEM` on all 45 rows is a database classification; it does not
  prove the files are modem images rather than ADSP-region codec blobs. The
  family-level `bm2n` work notes the same classification for ADSP-region files
  on other devices; applying that inference here is `[I]`, not `[F]`.
- Code search for `"bm3a73v08s11n07"`, `"bm3a73" "adsp"`, and `"bm3a73" repo:torvalds/linux`
  returns manifests and zero kernel references; no public decoder exists `[N]`.
- No SHA-256 column is populated for these rows; all hashes are md5 `[F]`.
- The `path` column is empty on all 45 rows, so on-device location cannot be
  determined from the matrix `[N]`.

## 5. Status

The ADSP family is **present** on Xperia_5_V (45 rows, 30 distinct payloads),
not absent. The deliverable is complete at the census level only; deep-RE
(container layout, ISA proof, interface facts) remains gated on obtaining a
payload and is explicitly `[U]`.
