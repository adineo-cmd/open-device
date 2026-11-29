# Realme_9_Pro — `tz` family (60 rows, exact Realme_10_Pro twin)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1841](https://github.com/adineo-cmd/open-device/issues/1841).

Gate −1: extends the device-stub pattern; #1832 (`Realme_10_Pro/tz.md`: 60/60
sibling identity, 11-stem set on 4 devices, 16-row Nord divergence, no `b08`
row) is cited and reused, not rebuilt. Gate 0: comment 7252042809, decision
**PARTIAL** — 5 exact GitHub code-search queries returned this repo's research
index and a device tracker; no source classifies these 60 rows.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/larry/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and twin proof `[F]`

| property | value |
|---|---|
| rows | 60 |
| distinct filenames / md5 | 60 / 60 |
| total bytes | 8,386,604 |
| paths | `modem/image` 54 / `radio` 6 |

All 60 `(filename, size, md5)` triples are identical to Realme_10_Pro's: 0
triples unique to either device; only `oscar`→`luigi` differs in `db_path` `[F]`.
This is the fourth family after `boot` (8/8), `gpu` (7/7) and `other` (200/200)
in which the two Realme siblings are byte-identical `[F]`.

## 2. Transferred decomposition `[F, via #1832]` / `[I]`

#1832's decomposition transfers without re-derivation because every triple is
identical `[I]`:

| shape | stems | rows |
|---|---|---:|
| 9-segment `mdt + b00..b07` | `hdcpsrm`, `loadalgota64`, `smplap32`, `smplap64`, `soter64` | 45 |
| 10-file `mdt + b00..b07 + img` | `featenabler` | 10 |
| monolithic `.img` | `devcfg`, `hyp`, `keymaster`, `tz`, `uefisecapp` | 5 |
| **total** | **11 stems** | **60** |

No `.b08` row exists in this stem set, so the `b03`/`b07` alias discussed in
other TZ cohorts is structurally impossible here `[F, via #1832]`.

The 11-stem set exists on exactly four devices (`Nord_CE2`, `Nord_CE3`,
`Realme_9_Pro`, `Realme_10_Pro`). The Realme siblings are 60/60 identical,
while each differs from each Nord twin on exactly 16 files — the 5 `.mdt`
files, 5 `b01` segments and 6 monolithic images; the remaining 34 chain
segments are platform-common `[F, via #1832]`.

## 3. Local payload absence `[N]`

0/60 rows have a byte-identical local payload by md5 in `larry/` `[F]`. The
`larry/` LineageOS extraction carries no modem partition, so all TZ images are
outside its capture scope — a structural negative for this tree, not evidence
of absence on the device `[F/I, via second-device-larry.md]`. No payload was
fetched and no bytes are committed `[F]`.

## 4. Honest negatives `[U]`

- No ELF, segment or signature claim is made from bytes in this session; all
  structure is credited to #1832 `[I]`.
- `db_type` values are corpus tags, not container determinations `[I]`.
- The Nord divergence is a fact about corpus rows, not a claim about what
  changed inside the images `[I]`/`[U]`.

## 5. Status

`tz` on Realme_9_Pro is **present**: 60 rows / 8,386,604 B, byte-identical to
Realme_10_Pro after `oscar`→`luigi` path normalization. The deliverable is the
twin proof, the transferred #1832 decomposition and cohort results, and an
honest 0/60 local-payload negative. Deep decode stays credited to prior work.
