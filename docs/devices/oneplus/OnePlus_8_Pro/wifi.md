# OnePlus_8_Pro — `wifi` family (32 rows, exact OnePlus_8 twins)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1527](https://github.com/adineo-cmd/open-device/issues/1527).

Gate −1: extends the device-stub pattern; #1509 (OnePlus_8 `wifi`: 28 QCA6390
`bdwlan.*` ELF32/ARM boards at 57,932 B) and `research/fleet/wifi-wpss.md`
are cited and reused, not rebuilt. Gate 0: comment 7246252299, decision
**PARTIAL** — 5 exact GitHub code-search queries returned manifests and
wikis; no source proves the twin relationship.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and twin proof `[F]`

| property | OnePlus_8 | OnePlus_8_Pro |
|---|---:|---:|
| rows | 32 | 32 |
| distinct filenames / md5 | 30 / 30 | 30 / 30 |
| total bytes | 10,900,712 | 10,900,712 |

The two devices' `(filename, size, md5)` triple sets are **identical** — 0
triples unique to either device `[F]`. All 32 Pro rows have byte-identical
local payloads under `modem-fat-lfn/image_qca6390_` (32/32 md5 + size
matched, 0 unmatched) `[F]`. No payload was fetched and no bytes are committed.

## 2. Transferred structure `[I]`

The bytes are the same ones parsed in #1509, so the following transfer
without re-derivation `[I]`: 28 `bdwlan.*` board files (`e01..e19`, `e0a..e0f`,
`e1a`, `e25`, `elf`) are ELF32 LE `ET_DYN`, `e_machine=40` (ARM), exactly
57,932 B with distinct md5s; `amss20.bin` (4,372,624 B) is ELF32 ARM `ET_DYN`
and `m3.bin` (266,684 B) is ELF32 ARM `ET_REL`; the latter two are duplicated
across `modem/image` and `modem/image/qca6390` paths, giving 32 rows / 30
payloads `[F, via #1509]`.

## 3. Honest negatives `[N]` / `[U]`

- No Pro-specific WiFi filename, md5 or size exists in the corpus `[F]`.
- No `wpss.mdt`/`bNN`/`wlanpdr.jsn` in this family `[F, via #1509]`; TLV
  decoding of the board images is `[U]`.
- `db_type=WIFI` vs `WIFI_BLUETOOTH` is a database tag `[I]`.

## 4. Status

`wifi` on OnePlus_8_Pro is **present** and byte-identical to OnePlus_8: 32
rows, 32 local identities. The deliverable is the twin proof; the board-image
analysis stays credited to #1509.
