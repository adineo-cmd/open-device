# OnePlus_8_Pro — `cdsp` family (12 rows, exact OnePlus_8 twins)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1522](https://github.com/adineo-cmd/open-device/issues/1522).

Gate −1: extends the device-stub pattern; #1504 (OnePlus_8 CDSP: QDSP6 ELF32
13-phdr PIL stem, zero-filesz segment gaps, SHA-384 slots) is cited and
reused, not rebuilt. Gate 0: comment 7246097582, decision **PARTIAL** — 5
exact GitHub code-search queries returned firmware maps, APKBUILD manifests
and wiki pages; no source proves the twin relationship.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and twin proof `[F]`

| property | OnePlus_8 | OnePlus_8_Pro |
|---|---:|---:|
| rows | 12 | 12 |
| distinct filenames / md5 | 12 / 12 | 12 / 12 |
| total bytes | 4,137,481 | 4,137,481 |

The two devices' `(filename, size, md5)` triple sets are **identical** — 0
triples unique to either device `[F]`. The stem is `cdsp.mdt`, `cdsp.b00`
through `cdsp.b11` with gaps at `b07` and `b10`, and `cdspr.jsn` `[F]`.

All 12 Pro rows have byte-identical local payloads under
`data-fetch/second-device/instantnoodle/modem-fat-lfn/` (12/12 md5 + size
matched, 0 unmatched) `[F]`. No payload was fetched and no bytes are committed.

## 2. Transferred structure `[I]`

The bytes are the same ones parsed in #1504, so the following findings
transfer without re-derivation `[I]`: ELF32 LE `ET_EXEC`, `e_machine=164`
(gABI `EM_QDSP6`, Qualcomm DSP6), `e_phnum=13`, `e_shoff=0`; `b00` is the ELF
header prefix; ph1 is the hash segment (flags `0x0220000`); ph7/ph10/ph12 have
`p_filesz=0` (BSS-only), explaining the missing `b07`/`b10`/`b12`; and the
SHA-384 table at `0x27c` has 13 slots with 10 matching digest slots and
slots 1/7/10/12 all-zero `[F, via #1504]`.

`cdspr.jsn` is the same 403-B UTF-8 service-registry JSON (cdsp/root_pd, QMI
instance 76, provider tms/servreg) `[F, via #1504]`.

## 3. Honest negatives `[N]` / `[U]`

- No Pro-specific CDSP filename, md5 or size exists in the corpus `[F]`.
- Signature validity and key material remain `[U]`.
- Hash-header word semantics beyond the digest table are `[U]`.

## 4. Status

`cdsp` on OnePlus_8_Pro is **present** and byte-identical to OnePlus_8: 12
rows, 12 local identities. The deliverable is the twin proof; the structural
analysis stays credited to #1504.
