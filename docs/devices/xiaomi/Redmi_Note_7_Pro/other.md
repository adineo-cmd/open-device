# xiaomi Redmi_Note_7_Pro — `other` family (1 row / 28,871 B, TAS2563 amplifier blob)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1885](https://github.com/adineo-cmd/open-device/issues/1885).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_Note_7_Pro/tz.md` (#1886,
this device's 10-row / 4-family slice), `boot.md` (#1880, which records the same
28,871-B row), `adsp.md` (#1879) and `cdsp.md` (#1882, the `uCDSP` false-positive
guards), `research/laptop/sharing-clusters.csv` (corpus-unique singleton) and
`research/drivers/audio.md` are cited and reused, not rebuilt. Gate 0: comment
7255132443 — 5 exact GitHub code-search queries, decision **PARTIAL**; one zero
count, the rest kernel/vendor/MIUI noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. The single row `[F]`

| property | value |
|---|---|
| filename | `tas2563_uCDSP.bin` |
| bytes / md5 | **28,871** / `77a0d0d997c6d2bdc1976317ea64d305` |
| `db_type` / `blob_subfamily` | `UNKNOWN` / `misc` |
| `db_path` | `xiaomi/violet/vendor/firmware` |
| `sha256_if_listed` / `isa_identified` | blank |
| `interface_documented` / `priority` | `n` / `P3` |

This is the entire `other` family: **1 row / 28,871 B / 1 md5** out of the
device's 10 rows / 142,697,259 B `[F]`. The md5 is **corpus-unique** — 1 row on
1 device across all 33,917 matrix rows `[F]`, matching the singleton entry in
`research/laptop/sharing-clusters.csv` line 4714 `[S, via prior]`/`[F]`.

## 2. Naming and the `uCDSP` false positive `[I]`

`tas2563` is the Cirrus Logic TAS2563 smart amplifier; external `violet` kernel
defconfigs and audio DTS files wire the TAS2563 driver to this device
`[S, external]`. The `uCDSP` substring denotes an **uDSP coefficient blob for
the amplifier**, not a Compute DSP or Audio DSP firmware image `[I]` — the
same guard was necessary in `adsp.md` (#1879) and `cdsp.md` (#1882), where no
ADSP/CDSP row exists `[F, via prior]`. `research/drivers/audio.md` documents the
amplifier-firmware class; no byte-level decode was attempted here
`[S, via prior]`/`[N]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/1 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- No ELF header, checksum, signature or ISA claim is made for this row `[N]`/`[U]`.
- No claim is made about on-device amplifier presence or why only this single
  coefficient blob was extracted `[U]`.
- No bytes were fetched or committed.

## 4. Status

`other` on Redmi_Note_7_Pro is **present as one corpus-unique row**,
`tas2563_uCDSP.bin` (28,871 B, `UNKNOWN`, `vendor/firmware`) — a TAS2563 uDSP
coefficient blob by naming convention, explicitly *not* ADSP/CDSP firmware.
No byte claims were made.
