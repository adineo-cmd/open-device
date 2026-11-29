# sony Xperia_10_IV (pdx225) — `wifi` family (3 rows / 72,004 B: two equal-md5 board-data aliases + one sibling-shared regdb)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1914](https://github.com/adineo-cmd/open-device/issues/1914).

Gate −1: extends device work; `research/fleet/wifi-family-spec.md` (`bdwlan`
container/IE tags, `regdb.bin` is a separate wireless-regdb container),
`research/fleet/bdwlan-format.md`, `research/fleet/wifi-wpss.md`,
`Xperia_10/wifi.md` (#1905, the sibling's 13-row CPP + board-data mix) and
`Xperia_10_IV/bt.md` (#1908, the `WIFI_BLUETOOTH` tag defect) are cited and
reused, not rebuilt. Gate 0: comment 7259308678 — 5 exact GitHub code-search
queries, decision **PARTIAL**; one zero count plus a public vendor-manifest
fetch `[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. The 3 rows `[F]`

| filename | bytes | md5 | `db_type` | subfamily | devices with this md5 |
|---|---:|---|---|---|---:|
| `bdwlan.bin` | 26,328 | `878fda5b7406847609c45a122b0be142` | `WIFI` | `wpss` | **1** (this device) |
| `bdwlanu.bin` | 26,328 | `878fda5b7406847609c45a122b0be142` | `WIFI` | `wpss` | **1** (this device) |
| `regdb.bin` | 19,348 | `8c85d4869e2d6ca638efb91a64bd7a42` | `WIFI_BLUETOOTH` | (blank) | **2** (this device + `Xperia_10_V`) |

Rows / bytes / distinct md5: **3 / 72,004 / 2** — the two board files are
byte-identical under different names `[F]`. The byte total verifies as
26,328 + 26,328 + 19,348 = **72,004** `[F]`. All three sit at
`sony/pdx225/vendor/etc/wifi` `[F]`.

The `bdwlan.bin`/`bdwlanu.bin` pair is a filename alias: same 26,328 B, same
md5, two names in one directory `[F]`/`[I]`. Fleet-wide, the `bdwlan*` family
has 5,120 rows, 370 basenames, 73 devices and 32 distinct sizes
`[S, via prior]`; 26,328 B is one of its common sizes `[F]`.

`regdb.bin` is the device's **sole** `WIFI_BLUETOOTH` row — the false-positive
guard documented in `bt.md` (#1908): it is a wireless regulatory database, not
Bluetooth firmware `[F]`/`[S, via prior]`. Its 19,348-B size and md5 are shared
with `Xperia_10_V` `[F]`. Fleet-wide `regdb.bin` has 92 rows, 61 devices, 32
md5s and two dominant sizes (24,278 B / 63 rows, 19,348 B / 29 rows) `[F]`;
this device belongs to the smaller 19,348-B cohort `[I]`.

## 2. Contrast with the sibling `Xperia_10` `[F]`/`[S, via prior]`

`Xperia_10` (kirin) has a 13-row `wifi` family dominated by 11 nine-device
CPP camera-firmware rows, plus two device-unique 19,152-B `bdwlan` board files
(#1905) `[S, via prior]`. This device has **no** CPP rows and instead one
26,328-B board alias plus `regdb.bin` `[F]`. Both devices therefore have a
small board-data component, but the sibling's much larger Wi-Fi slice comes
from a different camera-firmware payload class `[I]`. The two devices share
**no** `wifi` md5 `[F]` — consistent with the boot-chain separateness (#1907)
and unlike the ADSP, `ipa_fws` and touchscreen sharing (#1906, #1911, #1912).

## 3. Vendor-manifest corroboration `[S, external]`/`[I]`

`XperiaLabs/vendor_sony_pdx225` `pdx225-vendor.mk` @ `main` (270,175 B, 2,027
lines) lists exactly **3** Wi-Fi payload files under `vendor/etc/wifi` — all
three corpus rows — plus 19 other Wi-Fi-named entries (HAL/service binaries,
`.rc`/`.policy` files, and upstream board-data files `aoa_cldb_falcon.bin` and
`aoa_cldb_swl14.bin`) `[S, external]`. So the corpus's 3 rows are a deliberate
complete capture of this device's downstream `wifi/` payload directory, not a
truncated sample of a larger set `[I]`. The `wpss` subfamily label on the two
board files is a corpus classification, not a file path token (the manifest has
0 `wpss` lines) `[F]`/`[I]`.

## 4. Local payload check and honest negatives `[F]`/`[N]`/`[U]`

- **0/3** rows have byte-identical local payloads by md5 in `data-fetch/`;
  unlike the device's 6/6 ADSP matches (#1906), no `pdx225` Wi-Fi file is in
  the local dumps `[F]`.
- No `bdwlan` container parse, IE-tag decode, `regdb` country-table read,
  signature check or ISA measurement was performed `[N]`/`[U]`;
  `research/fleet/wifi-family-spec.md` and `bdwlan-format.md` are credited but
  not re-derived `[S, via prior]`.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`) `[F]` is not
  used to infer on-device Wi-Fi hardware or band capability `[U]`.
- No bytes were fetched or committed.

## 5. Status

`wifi` on Xperia_10_IV is **present as 3 rows / 72,004 B / 2 md5**: a
26,328-B `bdwlan.bin`/`bdwlanu.bin` alias unique to this device and a 19,348-B
`regdb.bin` shared only with `Xperia_10_V`. The vendor manifest lists exactly
these three downstream Wi-Fi payloads plus 19 support/upstream files. No
container or hardware claims are made.
