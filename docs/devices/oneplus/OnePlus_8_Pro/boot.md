# OnePlus_8_Pro — `boot` family (10 rows, 4 twins + 6 device-specific)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1520](https://github.com/adineo-cmd/open-device/issues/1520).

Gate −1: extends the device-stub pattern; #1502 (OnePlus_8 `boot`: five ELF
identities plus five no-local negatives) is cited and reused, not rebuilt.
Gate 0: comment 7251437432, decision **PARTIAL** — 5 exact GitHub code-search
queries returned flashing docs, manifests and wikis; no source enumerates the
six divergent triples.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and overlap `[F]`

| property | OnePlus_8 | OnePlus_8_Pro |
|---|---:|---:|
| rows | 10 | 10 |
| distinct filenames / md5 | 10 / 10 | 10 / 10 |
| total bytes | 231,133,372 | 231,157,948 |

The two devices share only **4/10** `(filename, size, md5)` triples: `aop.img`
(204,800 B), `qupfw.img` (57,344 B), `xbl_cfg.elf` (65,724 B) and `abl.img`
(225,280 B) `[F]`. The other 6 filenames have device-specific md5s on each
side: `boot.img`, `dtbo.img`, `recovery.img`, `vbmeta.img`, `xbl.img`,
`xbl_config.img` `[F]`.

## 2. Divergences `[F]`

| file | OnePlus_8 size / md5 | OnePlus_8_Pro size / md5 |
|---|---|---|
| `boot.img` | 100,663,296 / `09b68a0f…` | 100,663,296 / `69d273e3…` |
| `dtbo.img` | 25,165,824 / `c410519a…` | 25,165,824 / `e99861b4…` |
| `recovery.img` | 100,663,296 / `d6de6a70…` | 100,663,296 / `18531dba…` |
| `vbmeta.img` | 8,192 / `ec2811a9…` | 8,192 / `c1a03ab6…` |
| `xbl.img` | 3,985,408 / `58529e4d…` | **4,009,984** / `53e63378…` |
| `xbl_config.img` | 94,208 / `f251c2e3…` | 94,208 / `4d274d5b…` |

Five of the six divergent files keep the same size and change only the md5;
`xbl.img` is the sole size change (24,576 B larger on the Pro) `[F]`.

## 3. Local payload coverage `[F]` / `[N]`

3/10 Pro rows have byte-identical local payloads: the four shared triples
exclude `abl.img`, which has no local payload on either device `[F]`. The
7 no-local rows are `abl.img`, `boot.img`, `dtbo.img`, `recovery.img`,
`vbmeta.img`, `xbl.img` and `xbl_config.img` `[N]`. No payload was fetched and
no bytes are committed `[F]`.

## 4. Transferred structure `[I]`

For the 3 verified shared ELF payloads the #1502 identities transfer without
re-derivation `[I]`: `aop.img` ELF32/ARM `ET_EXEC`, `qupfw.img` ELF32/QDSP6
`ET_EXEC` despite its `ELF64` tag, and `xbl_cfg.elf` ELF32/ARM `ET_EXEC`
FAT-resident under `modem-fat-lfn/` `[F, via #1502]`.

## 5. Honest negatives `[U]`

- The 7 no-local rows are database facts only (filename, size, md5, `db_type`);
  no container, hash or signature claim is made for them `[N]`/`[U]`.
- The device-specific md5s prove the rows are not byte-identical; they do
  **not** prove what changed inside each image `[I]`/`[U]`.
- Signature validity is `[U]`.

## 6. Status

`boot` on OnePlus_8_Pro is **present in the corpus** (10 rows) with 3/10
byte-identical local payloads, 4 exact twins and 6 device-specific rows. The
deliverable is the overlap/divergence proof with seven honest negatives; all
ELF structure stays credited to #1502.
