# Realme_10_Pro — `other` family (200 rows, exact Realme_9_Pro twin)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1831](https://github.com/adineo-cmd/open-device/issues/1831).

Gate −1: extends the device-stub pattern; #1840 (`Realme_9_Pro/other.md`:
200-row twin, 149 md5, 136/200 local identities), #1507 (OnePlus_8 `other`
decomposition) and #1525 (8_Pro near-twin) are cited and reused, not rebuilt.
Gate 0: comment 7252275789, decision **PARTIAL** — 5 exact GitHub code-search
queries returned this repo's own research, a vendor makefile and unrelated
device guides; no source classifies this catch-all.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/larry/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| property | value |
|---|---|
| rows | 200 |
| distinct filenames | 125 |
| distinct md5 | 149 |
| distinct sizes | 91 |
| total bytes | 236,204,432 |
| `db_type` | UNKNOWN 82 / TOUCHSCREEN5 44 / TOUCHSCREEN3 23 / ELF64 17 / OLED 16 / TOUCHSCREEN 9 / FASTCHG 5 / TOUCHSCREEN4 2 / MSDOS 1 / FIRMWARE6 1 |

Path split (all prefixed `realme/luigi/`): `odm/firmware` 103 / `modem/image`
62 / `odm/etc` 22 / `radio` 6 / `vendor/firmware` 4 / `odm/vendor` 2 /
`vendor/gpu` 1 `[F]`.

## 2. Twin proof `[F]`

The full 200-row `(filename, size, md5, db_type)` multiset is identical to
Realme_9_Pro's: 0 rows unique to either device, identical `db_type` and path
distributions `[F]`. Only the path prefix differs (`luigi`→`oscar`).

## 3. Duplicate inflation `[F]`

149 distinct md5 across 200 rows means 51 duplicate-inflation rows (25.5%)
in 26 md5 clusters `[F]`. The largest clusters are repeated touchscreen
firmware images: `LIMIT_FT3518_SAMSUNG_AGING.img` (5 rows / md5
`1280226645b9…`), and four-row clusters for `FW_NF_NT36672C_DSJM.img`,
`FW_NF_NT36672C_DSJM_FAE.img`, `FW_NF_NT36672C_DSJM_TEST.bin`,
`FW_NF_NT36672C_TIANMA.img`, `FW_NF_NT36672C_TIANMA_FAE.img`,
`FW_NF_NT36672C_TIANMA_TEST.bin`, `LIMIT_NF_NT36672C_DSJM.img`,
`LIMIT_NF_NT36672C_TIANMA.img` and `LIMIT_NF_ILI7807S_TIANMA.img` `[F]`.

There are 79 filename stems. The largest are `venus` (13 rows) and four
9-row PIL TA stems (`eseservice`, `gpqese`, `mdcompress`, `opluseid`);
touchscreen `FW_*`/`LIMIT_*` families follow at 4–7 rows `[F]`.

## 4. Payload match `[F]` / `[N]`

136/200 rows have byte-identical local payloads under `larry/` (md5 + size
matched); 64 rows have no local payload `[F]`. The no-local rows concentrate
in `modem/image` (56), `radio` (6) and `odm/vendor` (2) `[F]`.

The six radio negatives are `core_nhlos.img` (153,731,072 B,
`db_type=MSDOS`), `dsp.img` (33,554,432 B), `engineering_cdt.img`
(1,048,576 B), `oplusstanvbk.img` (815,104 B), `splash.img` (9,191,424 B)
and `oplus_sec.img` (282,624 B, `db_type=ELF64`) `[F]`. The two
`odm/vendor` negatives are fingerprint-related `.mdt` files:
`goodixfp.mdt` and `sileadta.mdt` (7,108 B each, `db_type=ELF64`) `[F]`.
The 56 modem negatives are PIL segments of `eseservice` and other TA stems
`[F]`. No payload was fetched and no bytes are committed.

## 5. Honest negatives `[U]`

- No container, ISA or interface claim is made for the 64 no-local rows;
  sizes/md5s are database facts only `[F]`/`[U]`.
- `db_type` tags (TOUCHSCREEN5/3/4, OLED, FIRMWARE6, MSDOS) are database
  classifications, not parsed container facts `[I]`.
- The duplicate clusters are identical md5s, but whether they represent
  distinct physical files or repeated database rows is `[U]`.
- Touchscreen and charging-image internals are `[U]`.

## 6. Status

The `other` family on Realme_10_Pro is **present** and byte-identical to
Realme_9_Pro after `luigi`→`oscar` path normalization: 200 rows / 149 md5 /
136 local identities. The substantive results are the catch-all decomposition,
the 51-row duplicate inflation dominated by touchscreen images, and the 64
honest negatives. Deep decoding remains `[U]`.
