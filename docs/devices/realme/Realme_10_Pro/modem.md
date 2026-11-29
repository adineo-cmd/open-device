# Realme_10_Pro — `modem` family (41 rows, exact Realme_9_Pro twin)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1830](https://github.com/adineo-cmd/open-device/issues/1830).

Gate −1: extends the device-stub pattern; #1839 (`Realme_9_Pro/modem.md`: exact
twin, 34/1/3/2/1 decomposition, 0/41 locals), #1506 (OnePlus_8 FAT16 image,
ELF32/QDSP6 `ipa_fws.mdt`) and `modem-modem-config.md` are cited and reused, not
rebuilt. Gate 0: comment 7252230838, decision **PARTIAL** — 5 exact GitHub
code-search queries returned this repo's research and vendor makefiles; no
source classifies these 41 rows.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/larry/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and twin proof `[F]`

| property | value |
|---|---|
| rows | 41 |
| distinct filenames / md5 | 41 / 41 |
| total bytes | 276,852,253 |
| `db_type` | CELL 33 / UNKNOWN 5 / ELF64 2 / CELL_WIFI_GPS_BLUETOOTH 1 |
| paths | `modem/image` 39 / `radio` 1 / `vendor/firmware` 1 |

All 41 `(filename, size, md5)` triples are identical to Realme_9_Pro's: 0
triples unique to either device; only `luigi`→`oscar` differs in `db_path` `[F]`.

## 2. Decomposition `[F]`

| component | rows | bytes | notes |
|---|---:|---:|---|
| split-PIL `modem.mdt` + `modem.bNN` | 34 | 89,831,345 | `b00`–`b34`, with `b16`/`b24` absent |
| `modem.img` | 1 | 187,011,072 | `radio`; `CELL_WIFI_GPS_BLUETOOTH` |
| EFS `efs1/2/3.bin` | 3 | 1,536 | 512 B each |
| service registries | 2 | 1,432 | `modemr.jsn` 719 B, `modemuw.jsn` 713 B |
| `ipa_fws.mdt` | 1 | 6,868 | `vendor/firmware`, `ELF64` tag |
| **total** | **41** | **276,852,253** | — |

The PIL stem includes `modem.b22` at just 45 B and the largest segment
`modem.b26` at 38,658,112 B `[F]`. The `modem.img` is 67.55% of family bytes
`[I]`.

## 3. Transferred structure `[I]`

#1506's OnePlus_8 modem analysis found a FAT16 container with duplicated FAT
files and an ELF32/QDSP6 `ipa_fws.mdt` despite the corpus's `ELF64` tag `[F, via
#1506]`. The same filenames and tags recur here, but **no bytes were read for
this device**, so those structural claims transfer only as inference `[I]`:
FAT16 container, duplicated `modem/image` files, ELF32/QDSP6 IPA firmware and
the mislabeled `ELF64` tag are not measured for Realme_10_Pro `[U]`.

## 4. Local payload absence `[N]`

0/41 rows have a byte-identical local payload by md5 in `larry/` `[F]`. The
`larry/` LineageOS extraction carries no `radio` or `modem` partition — all
modem/dsp/tz images stay in stock firmware, a documented structural negative
for this tree `[F, via second-device-larry.md]`. No payload was fetched and no
bytes are committed `[F]`.

## 5. Honest negatives `[U]`

- Every row is database metadata only; no image container, ELF class, ISA or
  signature claim is made from bytes `[N]`/`[U]`.
- The absent `b16`/`b24` rows are matrix observations; any zero-filesz
  explanation is inference from other devices, not measurement `[I]`.
- `db_type` values are corpus tags, not container or ISA determinations `[I]`.

## 6. Status

`modem` on Realme_10_Pro is **present**: 41 rows / 276,852,253 B, byte-identical
to Realme_9_Pro after `luigi`→`oscar` path normalization. The deliverable is the
twin proof, the 34/1/3/2/1 decomposition, the transferred #1506 structure as
inference only, and an honest 0/41 local-payload negative. Deep decode remains
`[U]`.
