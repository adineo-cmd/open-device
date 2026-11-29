# xiaomi Redmi_Note_7_Pro — `modem` family (1 row / 7,020 B, an IPA firmware MDT header only)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1884](https://github.com/adineo-cmd/open-device/issues/1884).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_Note_7_Pro/tz.md` (#1886,
this device's 10-row / 4-family slice), `boot.md` (#1880), `adsp.md` (#1879),
`bt.md` (#1881), `research/fleet/qualcomm-modem-mdt-hash-attestation.md` (MDT
ECDSA-P384 hash-segment study) and `Redmi_K60_Pro/modem.md` (#1875) are cited and
reused, not rebuilt. Gate 0: comment 7255067511 — 5 exact GitHub code-search
queries, decision **PARTIAL**; one zero count, vendor lists/dumps otherwise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. The single row `[F]`

| property | value |
|---|---|
| filename | `ipa_fws.mdt` |
| bytes / md5 | **7,020** / `d66f514f30418b6fcdd6a9542f7de60a` |
| `db_type` / `db_path` | `ELF64` / `xiaomi/violet/vendor/firmware` |
| `blob_subfamily`, `sha256_if_listed`, `isa_identified` | blank |
| `interface_documented` / `priority` | `n` / `P3` |

This is the entire `modem` family: **1 row / 7,020 B / 1 md5** out of the
device's 10 rows / 142,697,259 B `[F]`. The rest is `boot` 5 · `gpu` 3 · `other`
1 `[F]`, #1886. No `modem.bNN` ladder, `modem.mdt`, `modem_dtb.*`, `modem.img`,
`md1img` or `mbn` row is present `[F]`.

## 2. What the row is, and what it is not `[S, via prior]`/`[I]`

`ipa_fws.mdt` is the **header of an IPA (IP Accelerator) firmware split image**,
not a cellular modem image: the fleet study
`research/fleet/qualcomm-modem-mdt-hash-attestation.md` places `ipa_fws.mdt`
alongside the modem MDTs in its ECDSA-P384 hash-segment survey, and
`Redmi_K60_Pro/modem.md` (#1875) records a 6-file `ipa_fws` split image
(`b00`–`b04` + `mdt`) at the modem-image path `[S, via prior]`. Here only the
MDT header was extracted — no segment files `[F]`/`[I]`.

External `violet-vendor.mk` makefiles list the full IPA/modem payload on the
real device `[S, external]`, but this corpus slice does not contain those rows:
it is a **coverage gap**, not a hardware absence `[I]`. The `db_type=ELF64` tag
is a corpus annotation; no ELF header, hash table, signature or checksum was
read in this issue `[N]`/`[U]`. No modem generation, ISA or on-device role claim
is made `[U]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/1 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- No claim is made about cellular modem hardware presence or why only the MDT
  header was captured `[N]`/`[U]`.
- No bytes were fetched or committed.

## 4. Status

`modem` on Redmi_Note_7_Pro is **present as a single IPA firmware MDT header**
(7,020 B, `ELF64`, `vendor/firmware`), with no split-image segments and no
monolithic modem image. Structure is credited from prior studies; the verdict
is a partial-capture census fact, not a hardware claim.
