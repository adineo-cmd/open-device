# Realme_9_Pro — WiFi firmware family (106 rows, exact Realme_10_Pro twin)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1842](https://github.com/adineo-cmd/open-device/issues/1842).

Gate −1: extends the device-stub pattern; `Realme_10_Pro/wifi.md` (#1833),
`research/fleet/wifi-wpss.md` (board-id grammar) and `research/fleet/other-touch.md`
(ILI7807S controller) are cited and reused, not rebuilt. Gate 0: comment
7251680883, decision **PARTIAL** — 5 exact GitHub code-search queries returned
generated site pages, a device tracker and vendor `oscar-vendor.mk` makefiles;
no source decomposes this device's rows.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/larry/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and twin proof `[F]`

| property | value |
|---|---|
| rows | 106 |
| distinct filenames / md5 | 87 / 88 |
| total bytes | 11,866,683 |
| `db_type` | WIFI_BLUETOOTH 103 / WIFI 2 / UNKNOWN 1 |

The 106 `(filename, size, md5)` triples are **identical** to Realme_10_Pro's:
0 triples unique to either device; every `db_path` uses `realme/oscar/` here
instead of `realme/luigi/` `[F]`.

## 2. Transferred decomposition `[F, via #1833]`

Because every triple is byte-identical, #1833's per-row decomposition transfers
without re-derivation `[I]`:

| component | rows | bytes | distinct md5 |
|---|---:|---:|---:|
| `bdwlan*` board data | 78 | 2,053,584 | 74 |
| `FW_NF_ILI7807S_*` (Ilitek **touch**, misfiled under wifi) | 26 | 9,793,346 | 12 |
| `wlanpdr.jsn` (405 B PDR registry) | 1 | 405 | 1 |
| `regdb.bin` (19,348 B regulatory domain) | 1 | 19,348 | 1 |
| **total** | **106** | **11,866,683** | **88** |

All 78 `bdwlan` bodies are 26,328 B; 17 use the three-hex `%03x` form, 58 the
two-hex `bdwlan.b%02x` form, one `bdwlanu.b65` infix and two `bdwlan.bin`
wildcards with distinct md5s `[F, via #1833]`. The `wpss` subfamily contains 79
rows (78 `bdwlan*` + `wlanpdr.jsn`) `[F, via #1833]`. The 26 Ilitek rows are
touch-controller firmware, not WiFi, per `other-touch.md` `[I]`.

## 3. Local payload coverage `[F]` / `[N]`

27/106 rows have byte-identical local payloads under `larry/`: all 26
`FW_NF_ILI7807S_*` Ilitek images (12 distinct md5, 14 duplicate rows) plus
`regdb.bin` `[F]`. The remaining 79 rows have no local payload: 78 `bdwlan`
bodies and `wlanpdr.jsn` `[N]`. No payload was fetched and no bytes are
committed `[F]`.

The `FW_NF_ILI7807S_*` matches live under `tree-odm/firmware/tp/<panel>/`
for panels `21341`, `2162B`, `216EA`, `21707`, `22045` and `22601` `[F]`.
The `bdwlan` bodies are absent from the `larry/` extraction because LineageOS
flashes OS partitions only — no modem partition — as documented in
`research/fleet/second-device-larry.md` `[I]`.

## 4. Honest negatives `[U]`

- No WiFi firmware image or ISA is evidenced in this family; the real WLAN
  image is filed under `blob_family=modem`, outside this issue's wall `[N]`.
- `interface_documented=n` and `isa_identified` empty on 106/106 rows
  `[F, via #1833]`.
- The 79 no-local rows are database facts only; no ELF/container claim from
  bytes `[N]`/`[U]`.
- `db_type` values are corpus tags, not interface or ISA determinations `[I]`.

## 5. Status

`wifi` on Realme_9_Pro is **present** and byte-identical to Realme_10_Pro
after `oscar`→`luigi` path normalization: 106 rows / 88 md5 / 27 local
identities. The deliverable is the twin proof, the transferred #1833
decomposition and the verified local-coverage census; no WiFi firmware image
is present in this family `[F]`/`[N]`.
