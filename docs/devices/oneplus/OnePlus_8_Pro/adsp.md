# OnePlus_8_Pro — `adsp` family (22 rows, exact OnePlus_8 twins)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1519](https://github.com/adineo-cmd/open-device/issues/1519).

Gate −1: extends the device-stub pattern;
`research/laptop/qualcomm-adsp-mdt-hash-attestation.md` (PIL hash slots) and
the OnePlus_8 ADSP/CDSP analyses (#1504) are cited and reused, not rebuilt.
Gate 0: comment 7246044814, decision **PARTIAL** — 5 exact GitHub code-search
queries returned firmware maps, porting plans and TODO lists; no source proves
the twin relationship.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and twin proof `[F]`

| property | OnePlus_8 | OnePlus_8_Pro |
|---|---:|---:|
| rows | 22 | 22 |
| distinct filenames / md5 | 22 / 22 | 22 / 22 |
| total bytes | 15,996,414 | 15,996,414 |

The two devices' `(filename, size, md5)` triple sets are **identical** — 0
triples unique to either device `[F]`. The stem is `adsp.mdt` plus `adsp.b00`
through `adsp.b18` (19 segment files), plus `adspr.jsn` and `adspua.jsn`
service-registry manifests — 22 files total `[F]`.

All 22 Pro rows have byte-identical local payloads under
`data-fetch/second-device/instantnoodle/modem-fat-lfn/` (22/22 md5 + size
matched, 0 unmatched) `[F]`. No payload was fetched and no bytes are committed.

## 2. Transferred structure `[I]`

Because the bytes are the same ones covered by the ADSP hash-slot work, the
known law transfers without re-derivation `[I]`: `adsp.mdt` is an ELF32
Qualcomm-DSP PIL header; each `bNN` is hashed in slot `NN` of a 48-byte-stride
SHA-384 table with the hash segment's slot all-zero `[F, via prior work]`.
No new structural claim is made here.

## 3. Honest negatives `[N]` / `[U]`

- No Pro-specific ADSP filename, md5 or size exists in the corpus `[F]`.
- Signature validity and key material remain `[U]`.
- Hash-header word semantics beyond the digest table are `[U]`.

## 4. Status

`adsp` on OnePlus_8_Pro is **present** and byte-identical to OnePlus_8: 22
rows, 22 local identities. The deliverable is the twin proof; the structural
analysis stays credited to prior work.
