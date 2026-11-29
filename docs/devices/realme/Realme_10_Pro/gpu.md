# Realme_10_Pro — `gpu` family (7 rows, exact Realme_9_Pro twin)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1829](https://github.com/adineo-cmd/open-device/issues/1829).

Gate −1: extends the device-stub pattern; #1838 (`Realme_9_Pro/gpu.md`: sole
identical sibling pair among 6 same-set devices, mainline Adreno-619 binding),
`gpu-bdwlan.md` and `qsee-crossgen.md` are cited and reused, not rebuilt.
Gate 0: corrected comment 7251863908 (earlier 7251823834 voided by Rule 1
correction 7251855988), decision **PARTIAL** — 5 exact code-search queries
returned kernel/adreno sources, vendor makefiles and this repo's research.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/larry/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and twin proof `[F]`

| property | value |
|---|---|
| rows | 7 |
| distinct filenames / md5 | 7 / 7 |
| total bytes | 180,096 |
| paths | `vendor/firmware` 6 / `vendor/gpu/kbc` 1 |

All 7 `(filename, size, md5)` triples are identical to Realme_9_Pro's: 0
triples unique to either device; only `luigi`→`oscar` differs in `db_path` `[F]`.
This is the third family after `boot` (8/8) and `tz` (60/60) in which the two
Realme siblings are the sole identical pair in a same-set cohort `[F, via
#1838]`.

## 2. Rows and local coverage `[F]`

| filename | bytes | md5 prefix | `db_type` | local payload |
|---|---:|---|---|---|
| `a615_zap.mdt` | 6,708 | `3b0d5b02eb1a…` | ELF64 | none |
| `a660_zap.mdt` | 6,708 | `3d2df33dd531…` | ELF64 | none |
| `a619_gmu.bin` | 32,768 | `9e23c52057bb…` | GPU | `tree-vendor/firmware/a619_gmu.bin` |
| `a630_sqe.fw` | 32,456 | `21693ef6f2d6…` | GPU | `tree-vendor/firmware/a630_sqe.fw` |
| `a660_gmu.bin` | 55,256 | `179caf2e3b7d…` | AUDIO | `tree-vendor/firmware/a660_gmu.bin` |
| `a660_sqe.fw` | 40,496 | `08b7662ccd68…` | AUDIO | `tree-vendor/firmware/a660_sqe.fw` |
| `sequence_manifest.bin` | 5,704 | `252630742d89…` | UNKNOWN | `tree-vendor/gpu/kbc/sequence_manifest.bin` |

5/7 rows have byte-identical local payloads; the two ZAP `.mdt` files have no
local payload `[N]`. No payload was fetched and no bytes are committed `[F]`.

## 3. Transferred structure `[I]`

The verified local bodies are fleet members already parsed in prior lab work,
so those findings transfer without re-derivation `[I]`: `a619_gmu.bin` is a raw
legacy-format GMU image, not a block chain (`qsee-crossgen.md`), a 24-device
fleet identity with one md5 (`#1838`/`gpu-bdwlan.md`) `[F, via prior research]`.
The mainline Adreno-619 binding `a615_zap.mdt` + `a619_gmu.bin` + `a630_sqe.fw`
is present in both siblings; the a660 trio and `sequence_manifest.bin` are the
vendor extras `[F, via #1838]`. For the two ZAP MDTs no bytes were read here, so
no internal-structure claim is made `[U]`. `db_type` GPU/AUDIO/UNKNOWN/ELF64
are corpus tags — `AUDIO` on the a660 GPU files is a known mislabel `[I]`.

## 4. Honest negatives `[U]`

- No block-chain, ELF or ISA claim is made from bytes in this session; all
  structure is credited to prior research `[I]`.
- The two ZAP MDT rows are database facts only; their internal structure is
  `[U]`.
- No Adreno version is asserted from the filename beyond the cited mainline
  binding `[I]`.

## 5. Status

`gpu` on Realme_10_Pro is **present**: 7 rows / 180,096 B, byte-identical to
Realme_9_Pro after `luigi`→`oscar` path normalization, with 5/7 local byte
identities and two honest ZAP-MDT negatives. Deep decode stays credited to
prior research, not re-derived here.
