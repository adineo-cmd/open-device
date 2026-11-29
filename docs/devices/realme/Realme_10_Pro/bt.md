# Realme_10_Pro — `bt` family (12 rows, exact Realme_9_Pro twin)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1827](https://github.com/adineo-cmd/open-device/issues/1827).

Gate −1: extends the device-stub pattern; #1836 (`Realme_9_Pro/bt.md`: exact
twin, 12 rows, six QCA fleet md5s, 0/12 locals), `qualcomm-qca-bt-fleet.md`
(F-75) and `qualcomm-qca-bt-fleet-content.md` (F-76) are cited and reused, not
rebuilt. Gate 0: comment 7252182212, decision **PARTIAL** — 5 exact GitHub
code-search queries returned this lab's BT fleet research, kernel bring-up docs
and generated site pages; no source classifies this device's rows.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/larry/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census and twin proof `[F]`

| property | value |
|---|---|
| rows | 12 |
| distinct filenames | 11 (`apnv11.bin` appears twice with different md5) |
| distinct md5 | 12 |
| total bytes | 1,379,669 |
| `db_type` | BLUETOOTH 2 / UNKNOWN 10 |
| paths | `bluetooth/image` 10 / `radio` 1 / `odm/etc/bt` 1 |

All 12 `(filename, size, md5)` triples are identical to Realme_9_Pro's: 0
triples unique to either device; only `luigi`→`oscar` differs in `db_path` `[F]`.

## 2. The twelve rows `[F]`

| filename | bytes | md5 prefix | location |
|---|---:|---|---|
| `bluetooth.img` | 765,952 | `2ee27671d15b…` | `radio` |
| `crnv21.bin` | 4,726 | `d4719bb356e3…` | `bluetooth/image` |
| `apnv11.bin` | 4,903 | `a8c5a085bc57…` | `odm/etc/bt` |
| `apnv10.bin` | 1,243 | `4905d516ca6f…` | `bluetooth/image` |
| `apnv11.bin` | 4,903 | `15879cf430d2…` | `bluetooth/image` |
| `crnv11.bin` | 2,798 | `7c0db76f1a43…` | `bluetooth/image` |
| `crnv20.bin` | 3,936 | `bb6ca169095f…` | `bluetooth/image` |
| `apbtfw10.tlv` | 56,052 | `42a31bb8b2af…` | `bluetooth/image` |
| `apbtfw11.tlv` | 226,180 | `4d070fd9d709…` | `bluetooth/image` |
| `crbtfw11.tlv` | 29,368 | `eae2d0a1fa66…` | `bluetooth/image` |
| `crbtfw20.tlv` | 56,180 | `16077492405d…` | `bluetooth/image` |
| `crbtfw21.tlv` | 223,428 | `f67c7f875367…` | `bluetooth/image` |

The same-name `apnv11.bin` conflict (4,903 B, two different md5s at
`odm/etc/bt` and `bluetooth/image`) is a database fact `[F]`; which copy the
device loads is `[U]`.

## 3. Fleet structure `[I]`

Six rows carry the fleet md5s already classified in F-75/F-76:
`apnv10.bin`, `crnv11.bin`, `crnv20.bin`, `apbtfw10.tlv`, `crbtfw11.tlv` and
`crbtfw20.tlv` `[F, via #1836/qualcomm-qca-bt-fleet.md]`. The F-76 layout
distinguishes gen-1 (`crbtfw21.tlv` 177,060 B in the reference fleet) from
gen-2 by header fields, not filename alone; the Realme `crbtfw21.tlv` here is
223,428 B, so no generation claim is transferred `[I]`/`[U]`. The
`bluetooth.img` partition and the three `crnv21`/`apnv11`/`apbtfw11` rows are
device/cohort-specific database facts `[F]`; no container claim is made.

## 4. Local payload absence `[N]`

0/12 rows have a byte-identical local payload by md5 in `larry/` `[F]`. The
`larry/` LineageOS extraction carries no `bluetooth` partition (`bt` firmware is
in the modem image, not the OS payload) `[F, via second-device-larry.md]`.
No payload was fetched and no bytes are committed `[F]`.

## 5. Honest negatives `[U]`

- No TLV, ELF or container claim is made from bytes in this session; all
  fleet structure is credited to prior research `[I]`.
- `db_type` BLUETOOTH/UNKNOWN values are corpus tags, not container
  determinations `[I]`.
- The `apnv11.bin` name conflict and the `crbtfw21.tlv` generation are `[U]`.

## 6. Status

`bt` on Realme_10_Pro is **present**: 12 rows / 1,379,669 B, byte-identical to
Realme_9_Pro after `luigi`→`oscar` path normalization, with six fleet md5s
credited to prior research and an honest 0/12 local-payload negative. Deep
decode remains `[U]`.
