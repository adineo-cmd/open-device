# OnePlus_8_Pro — `gpu` family (3 rows, exact OnePlus_8 twins)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1523](https://github.com/adineo-cmd/open-device/issues/1523).

Gate −1: extends the device-stub pattern; #1505 (OnePlus_8 `gpu`: ELF32
QDSP6 `a650_zap.mdt` contradicting its `ELF64` tag) is cited and reused, not
rebuilt. Gate 0: comment 7246205357, decision **PARTIAL** — 5 exact GitHub
code-search queries returned firmware maps, wikis and manifests; no source
proves the twin relationship.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and twin proof `[F]`

| property | OnePlus_8 | OnePlus_8_Pro |
|---|---:|---:|
| rows | 3 | 3 |
| distinct filenames / md5 | 3 / 3 | 3 / 3 |
| total bytes | 80,040 | 80,040 |

The two devices' `(filename, size, md5)` triple sets are **identical** — 0
triples unique to either device `[F]`: `a650_zap.mdt` (6,860 B),
`a650_gmu.bin` (41,548 B), `a650_sqe.fw` (31,632 B) `[F]`.

All 3 Pro rows have byte-identical local payloads under
`tree-vendor/firmware/` (3/3 md5 + size matched, 0 unmatched) `[F]`. No
payload was fetched and no bytes are committed.

## 2. Transferred structure `[I]`

The bytes are the same ones parsed in #1505, so the following transfer
without re-derivation `[I]`: `a650_zap.mdt` is ELF32 LE `ET_EXEC`,
`e_machine=164` (gABI `EM_QDSP6`), `e_shoff=0`, contradicting its `ELF64`
database tag; `a650_gmu.bin` and `a650_sqe.fw` are non-ELF microcode with
`AUDIO` tags `[F, via #1505]`.

## 3. Honest negatives `[N]` / `[U]`

- No Pro-specific GPU filename, md5 or size exists in the corpus `[F]`.
- No `a650_zap.bNN` rows exist anywhere in the corpus `[F, via #1505]`;
  despite the `.mdt` suffix no PIL slot law can be verified `[N]`/`[U]`.
- Signature and microcode decoding remain `[U]`.

## 4. Status

`gpu` on OnePlus_8_Pro is **present** and byte-identical to OnePlus_8: 3 rows,
3 local identities. The deliverable is the twin proof; the ELF/tag analysis
stays credited to #1505.
