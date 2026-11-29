# Realme_10_Pro — `adsp` family (44 rows, twin with a 6/38 split)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1825](https://github.com/adineo-cmd/open-device/issues/1825).

Gate −1: extends the device-stub pattern; #1834 (`Realme_9_Pro/adsp.md`: exact
twin, 6-row bm2n fleet half 6/6 local, 38-row split-PIL half 0/38) and the bm2n
fleet/variant-matrix/container-header research are cited and reused, not
rebuilt. Gate 0: comment 7252129019, decision **PARTIAL** — 5 exact GitHub
code-search queries returned this repo's research index, fleet research and
generated adsp page; no source classifies these 44 rows.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/larry/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and twin proof `[F]`

| property | value |
|---|---|
| rows | 44 |
| distinct filenames / md5 | 44 / 44 |
| total bytes | 26,025,236 |
| `db_type` | MODEM 44 |
| paths | `modem/image` 38 / `vendor/lib/rfsa/adsp` 6 |

All 44 `(filename, size, md5)` triples are identical to Realme_9_Pro's: 0
triples unique to either device; every `db_path` uses `realme/luigi/` here
instead of `realme/oscar/` `[F]`.

## 2. The two halves `[F]`

| half | rows | bytes | local payloads |
|---|---:|---:|---:|
| bm2n fleet (`vendor/lib/rfsa/adsp`) | 6 | 8,873,216 | 6/6 |
| split-PIL ADSP (`modem/image`) | 38 | 17,152,020 | 0/38 |
| **total** | **44** | **26,025,236** | **6/44** |

The six bm2n identities are the canonical fleet set `bm2n06/08/12/13/14/15.bin`
(864,824 / 3,091,896 / 2,623,528 / 1,106,944 / 103,168 / 1,082,856 B) `[F]`.
All six have byte-identical local payloads under
`larry/tree-vendor/lib/rfsa/adsp/` `[F]`. Their container and content findings
transfer from the fleet research without re-derivation `[I]`: the little-endian
load header with segment table and 48/48 container-header invariants, and
serialized QNN/HTP neural-network graph payloads with `TENSOR_MAGIC
0x1337beef`, per-file build ids (bm2n06 `4bd22b0`, bm2n08 `32da3bd`, bm2n12
`2c855d1`, bm2n13 `5371806`, bm2n14 `2a8527c`, bm2n15 `5371806`) `[F, via
prior research]`. The `db_type=MODEM` tag is a corpus artifact — these are
FastRPC DSP userspace files, not modem code `[I]`.

The 38-row split-PIL half is `adsp.mdt` (9,348 B), `adsp.b00`–`b34` with `b11`
absent, and three service-registry JSON files (`adspr.jsn` 403 B, `adsps.jsn`
405 B, `adspua.jsn` 555 B) `[F]`. This half is a structural match to the
38-row ADSP image half documented for Moto_G_Stylus_5G (denver, SM4350/holi)
`[I]` — the same split naming, with `b11` absent from the matrix. No local
payload matches any of these 38 rows `[N]`: the `larry/` LineageOS extraction
flashes OS partitions only, with no modem image, so the absence is a
capture-scope gap, not evidence of structural absence on the device `[I]`.

## 3. Honest negatives `[U]`

- `interface_documented=n` and `isa_identified` empty on 44/44 rows `[F]`.
  No byte-level ISA claim is made for the split-PIL half.
- The 38 no-local rows are database facts only; no ELF class, program-header
  count or digest-table claim is made from bytes `[N]`/`[U]`.
- The missing `b11` row is a matrix observation only; the zero-filesz
  explanation used elsewhere in the fleet is inference, not measurement `[I]`.
- `db_type` values are corpus tags, not ISA or interface determinations `[I]`.

## 4. Status

`adsp` on Realme_10_Pro is **present** and byte-identical to Realme_9_Pro
after `luigi`→`oscar` path normalization: 44 rows / 44 md5 / 6 local
identities. The deliverable is the twin proof, the 6/38 decomposition, the
verified bm2n content transfer and the honest capture-scope negative for the
split-PIL half; no bytes are committed.
