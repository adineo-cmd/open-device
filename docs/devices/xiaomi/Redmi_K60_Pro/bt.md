# xiaomi Redmi_K60_Pro — `bt` family (1 row / 1,257,472 B, `bluetooth.img`)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1872](https://github.com/adineo-cmd/open-device/issues/1872).

Gate −1: extends device work; `research/laptop/qualcomm-qca-bt-fleet.md`
(QCA `crbtfwXX.tlv`/`crnvXX.bin` patch+NVRAM fleet),
`research/laptop/qualcomm-qca-bt-fleet-content.md`, #1870 (`adsp.md`) and #1871
(`boot.md`) are cited and reused, not rebuilt. Gate 0: comment 7254272023 —
5 exact GitHub code-search queries, decision **PARTIAL**; hits are own docs and
substring noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. The single row `[F]`

| file | bytes | md5 | `db_path` | `db_type` |
|---|---:|---|---|---|
| `bluetooth.img` | **1,257,472** | `c7a233d4142587591c101a0227ea9720` | `xiaomi/socrates/radio` | `BLUETOOTH` |

This is the device's entire `bt` family: **1 row / 1,257,472 B** within a
630-row, 9-family slice (`other` 324 · `tz` 100 · `adsp` 64 · `wifi` 57 ·
`modem` 43 · `cdsp` 21 · `boot` 15 · `gpu` 5 · `bt` 1) `[F]`. `priority` is
`P3`, `interface_documented=n`, and `soc`, `sha256_if_listed`, `isa_identified`
and `blob_subfamily` are all blank `[F]`.

Unlike the Qualcomm QCA BT fleet documented in prior work — `crbtfwXX.tlv`
patches and `crnvXX.bin`/`apnvXX.bin` NVRAM files at `vendor/firmware` on
OnePlus_7T_Pro, OnePlus_9, Realme_9_Pro and Realme_10_Pro — this device carries
a single radio-partition `bluetooth.img` and **no** TLV/NVRAM companion rows
`[F]`/`[I, via prior]`. The name suggests a monolithic Bluetooth firmware
partition, but no bytes were read here, so its container, ISA and load protocol
are `[U]`.

## 2. Local payload absence and honest negatives `[N]`/`[U]`

- 0/1 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- No magic bytes, headers, checksums or signatures were inspected `[N]`.
- The size and md5 are database facts, not an independently fetched identity
  `[F]`. No claim is made about the on-device Bluetooth controller or whether
  this image is executable firmware, a calibration blob or a container `[U]`.

## 3. Status

`bt` on Redmi_K60_Pro is **present as 1 row / 1,257,472 B**: a single
`bluetooth.img` at the radio path, distinct from the QCA TLV/NVRAM fleet. The
deliverable is the census row with an honest 0/1 local-payload negative; no
bytes were fetched or committed.
