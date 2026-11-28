# OnePlus_8_Pro — `tz` family (113 rows, exact OnePlus_8 twins)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1526](https://github.com/adineo-cmd/open-device/issues/1526).

Gate −1: extends the device-stub pattern; `research/fleet/tz-image-cross-device.md`
(#835) and the OnePlus_8 `tz` analysis (#1508) are cited and reused, not
rebuilt. Gate 0: comment 7245997295, decision **PARTIAL** — 5 exact GitHub
code-search queries returned scouting docs, firmware plans and DTS patches;
no source proves the byte-level twin relationship.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| property | OnePlus_8 | OnePlus_8_Pro |
|---|---:|---:|
| rows | 113 | 113 |
| distinct filenames | 113 | 113 |
| distinct md5 | 113 | 113 |
| total bytes | 10,580,161 | 10,580,161 |

The two devices' `(filename, size, md5)` triple sets are **identical** — 0
triples unique to either device `[F]`. Suffix split is the same on both: 92
`*.bNN`, 12 `*.mdt`, 9 `*.img` `[F]`.

## 2. Local payload identity `[F]`

All 113 `OnePlus_8_Pro` TZ rows have byte-identical local payloads in
`data-fetch/second-device/instantnoodle/` (113/113 md5 + size matched, 0
unmatched) `[F]`. No payload was fetched for this issue and no proprietary
bytes are committed `[F]`.

Because the bytes are the same ones parsed for OnePlus_8 in #1508, the
structural findings transfer without re-derivation `[I]`: 12 PIL stems (10
with `b00..b07` + `.mdt`, two — `cmnlib` and `cmnlib64` — with `b00..b05` +
`.mdt`), 6 ELF32/ARM and 6 ELF64/AArch64 `.mdt` files with `e_shoff=0`,
phdr↔`bNN` 1:1 by unique `p_filesz` (12/12), and SHA-384 slot tables with
slot 1 all-zero (12/12) `[F, via #1508]`.

## 3. Honest negatives `[N]` / `[U]`

- No Pro-specific TZ filename, md5 or size exists in the corpus `[F]`; the
  matrix's Pro TZ rows are exact copies of the OnePlus_8 rows `[I]`.
- The 9 standalone `.img` files are the same artifacts analyzed in #1508 and
  #835 (including `tz.img`, 3,194,880 B) `[I]`.
- Signature validity and key material remain `[U]`; no verification is
  claimed.

## 4. Status

`tz` on OnePlus_8_Pro is **present** and byte-identical to OnePlus_8: 113
rows, 113 local payload identities, and a fully transferred PIL structure.
The deliverable is the twin proof, not a duplicate structural analysis.
