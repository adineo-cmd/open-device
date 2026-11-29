# xiaomi Redmi_Note_7_Pro — `gpu` family (3 rows / 42,068 B, Adreno a612/a630 microcode)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1883](https://github.com/adineo-cmd/open-device/issues/1883).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_Note_7_Pro/tz.md` (#1886,
the `a612_zap.mdt` ZAP-vs-TZ guard), `boot.md` (#1880), `Poco_3S/gpu.md` (#1784,
`db_type` tracks filename, `zap` is chip-scoped, a6xx ZAP sizes),
`Redmi_Note_8/gpu.md` (#1892, `a630_sqe.fw` naming law), the `a7xx_catalog.c`
`.zapfw` binding (#1874), `adsp.md` (#1879) and `cdsp.md` (#1882) are cited and
reused, not rebuilt. Gate 0: comment 7255000756 — 5 exact GitHub code-search
queries, decision **PARTIAL**; one zero count, the rest vendor lists/noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read
beyond md5 computation of the local match.

## 1. The 3 rows `[F]`

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `a612_rgmu.bin` | 3,072 | `3de389386384d65c6d2b5a8310cf9859` | `UNKNOWN` | `xiaomi/violet/vendor/firmware` |
| `a612_zap.mdt` | 6,860 | `142508a6f39a50154f36105c4c17376a` | `ELF64` | `xiaomi/violet/vendor/firmware` |
| `a630_sqe.fw` | 32,136 | `d172aac301b0ddff4a75a9100bc41dfa` | `GPU` | `xiaomi/violet/vendor/firmware` |

Rows / bytes / distinct md5: **3 / 42,068 / 3**, all at one path `[F]`.
`blob_subfamily`, `isa_identified` and `sha256_if_listed` are blank on 3/3 rows
`[F]`.

## 2. Structural reading, credited `[S, via prior]`/`[I]`

- `a612_zap.mdt` is a **GPU shader ZAP MDT**, not a TrustZone image: prior work
  bound this class through the `.zapfw` field in `a7xx_catalog.c` (#1874) and
  flagged the exact false positive in this device's `tz.md` (#1886). The
  6,860-B size is the constant a6xx ZAP size recorded on 14 md5s in
  `Poco_3S/gpu.md` (#1784) `[S, via prior]`/`[F, size match]`. Here the md5 is
  corpus-unique (1 device / 1 md5) `[F, via prior]`.
- `a630_sqe.fw` follows the GPU-typed `_sqe.fw` naming law established in
  `Redmi_Note_8/gpu.md` (#1892) and `Poco_F5/gpu.md`; `db_type=GPU` tracks the
  filename prefix `[S, via prior]`/`[I]`. No ELF/ISA inspection was done here
  `[N]`/`[U]`.
- `a612_rgmu.bin` carries `db_type=UNKNOWN`; `rgmu` names a GPU memory-unit
  component by naming convention, but its container and function are `[U]`.
- The a612 and a630 prefixes co-located in one 3-row slice are a capture-scope
  observation `[F]`; no claim is made about which Adreno generation actually
  drives this device `[U]`.

## 3. Local payload match `[F]`/`[I]`

A recursive md5 scan of `data-fetch/` found **1/3** corpus md5s locally:
`a630_sqe.fw` (32,136 B, md5 `d172aac301b0…`) is byte-identical to
`data-fetch/enchilada/tree_firmware/a630_sqe.fw` `[F]`. The other 2/3 rows have
no local match `[F]`. `adsp.md` (#1879) and `bt.md` (#1881) report the same
single local match across the device's 10-row slice.

## 4. Honest negatives `[N]`/`[U]`

- No ELF header, program header, ISA, checksum or signature bytes were
  inspected in this issue `[N]`/`[U]`.
- No claim is made about on-device GPU hardware or why only three GPU rows were
  extracted `[U]`.
- No payload bytes were fetched or committed.

## 5. Status

`gpu` on Redmi_Note_7_Pro is **present as 3 rows / 42,068 B**: an `a612_rgmu.bin`,
a corpus-unique 6,860-B `a612_zap.mdt` shader ZAP (not a TZ image) and an
`a630_sqe.fw` with one byte-identical local copy. Naming/function rules are
credited from prior studies; no byte claims were made here.
