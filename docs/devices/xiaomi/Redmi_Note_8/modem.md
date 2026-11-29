# xiaomi Redmi_Note_8 — `modem` family (1 row / 7,020 B, IPA firmware MDT header only)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1893](https://github.com/adineo-cmd/open-device/issues/1893).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_Note_8/gpu.md` (#1892,
this device's 28-row slice), `adsp.md` (#1888), `Redmi_Note_7_Pro/modem.md`
(#1884, the single-header sibling) and
`research/fleet/qualcomm-modem-mdt-hash-attestation.md` are cited and reused,
not rebuilt. Gate 0: comment 7255519721 — 5 exact GitHub code-search queries,
decision **PARTIAL**; one zero count, vendor lists/dumps otherwise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. The single row `[F]`

| property | value |
|---|---|
| filename | `ipa_fws.mdt` |
| bytes / md5 | **7,020** / `2c3a1a7938cfd9ec28a4b03b5e0c823c` |
| `db_type` / `db_path` | `ELF64` / `xiaomi/ginkgo/vendor/firmware` |
| `blob_subfamily`, `sha256_if_listed`, `isa_identified` | blank |
| `interface_documented` / `priority` | `n` / `P3` |

This is the entire `modem` family: **1 row / 7,020 B / 1 md5** out of the
device's 28 rows / 143,544,144 B `[F]`. No `modem.bNN` ladder, `modem.mdt`,
`modem_dtb.*`, `modem.img`, `md1img` or `mbn` row is present `[F]`.

## 2. The sibling pair `[F]`/`[I]`

The sibling `Redmi_Note_7_Pro (violet)` has the **same filename and size** —
`ipa_fws.mdt` at 7,020 B — but a **different md5**
(`d66f514f30418b6fcdd6a9542f7de60a`) `[F]`, #1884. Equal size with distinct
content is a corpus fact; no claim is made about why the two IPA builds differ
`[I]`/`[U]`. Both devices have blank `soc` in the inventory `[F]`.

`ipa_fws.mdt` is the header of an IPA (IP Accelerator) firmware split image, not
a cellular modem image: `research/fleet/qualcomm-modem-mdt-hash-attestation.md`
surveys its MDT class, and `Redmi_K60_Pro/modem.md` (#1875) records a 6-file
`ipa_fws` split image (`b00`–`b04` + `mdt`) `[S, via prior]`. Here only the MDT
header was extracted `[F]`; vendor `ginkgo-vendor.mk` makefiles list the full
payload `[S, external]`, so this is a **coverage gap**, not a hardware absence
`[I]`. No ELF header, hash table, signature or checksum was read `[N]`/`[U]`; no
modem generation, ISA or on-device role claim is made `[U]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/1 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- No claim is made about cellular modem hardware presence or why only the MDT
  header was captured `[N]`/`[U]`.
- No bytes were fetched or committed.

## 4. Status

`modem` on Redmi_Note_8 is **present as a single IPA firmware MDT header**
(7,020 B, `ELF64`, `vendor/firmware`), with a distinct md5 from the same-size
`violet` sibling and no split-image segments. Structure is credited from prior
studies; the verdict is a partial-capture census fact, not a hardware claim.
