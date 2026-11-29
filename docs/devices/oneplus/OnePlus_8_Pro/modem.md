# OnePlus_8_Pro — `modem` family (9 rows, 8 twins + 1 divergent image)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1524](https://github.com/adineo-cmd/open-device/issues/1524).

Gate −1: extends the device-stub pattern; #1506 (OnePlus_8 `modem`: FAT16
image, duplicated FAT files, ELF32/QDSP6 `ipa_fws.mdt`) is cited and reused,
not rebuilt. Gate 0: comment 7251401238, decision **PARTIAL** — 5 exact
GitHub code-search queries returned flashing docs, manifests and inventories;
no source identifies the exact one-file divergence.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| filename | rows | size (B) | md5 prefix | `db_type` |
|---|---:|---:|---|---|
| `efs1.bin` | 2 | 512 | `e5650d720a59…` | UNKNOWN |
| `efs2.bin` | 2 | 512 | `b00cc0ff1d62…` | UNKNOWN |
| `efs3.bin` | 2 | 512 | `b20a57134dc4…` | UNKNOWN |
| `modemr.jsn` | 2 | 562 | `17b878530e83…` | UNKNOWN |
| `ipa_fws.mdt` | 1 | 7,020 | `ae1cb9162beb…` | ELF64 |
| `modem.img` | 1 | 192,704,512 | `c402fcb3ba4c…` | CELL_WIFI_GPS_BLUETOOTH |

9 rows / 6 filenames / 6 md5 / 192,715,166 B. All `db_path` values are
`oneplus/instantnoodlep/…` rather than OnePlus_8's `oneplus/instantnoodle/…`
`[F]`.

## 2. Twin proof and divergence `[F]`

8 of 9 rows are exact `(filename, size, md5)` twins of OnePlus_8 once the
`instantnoodle`→`instantnoodlep` path prefix is normalized: the three
`efs*.bin` files, `modemr.jsn` and `ipa_fws.mdt` `[F]`. 8/9 rows match
byte-identical local payloads; the sole unmatched row is `modem.img` `[F]`.

The single divergence is `modem.img`: OnePlus_8 ships 192,278,528 B with md5
`4247dd4ee3e6…`, while OnePlus_8_Pro lists 192,704,512 B (416,000 B larger)
with md5 `c402fcb3ba4c…` `[F]`. No local payload matches the Pro image, so no
container or content claim is made for it `[N]`/`[U]`.

## 3. Transferred structure `[I]`

The 8 twin rows are the same bytes parsed in #1506, so those findings transfer
without re-derivation `[I]`: the four FAT-resident files appear at both
`modem/image` and `modem/image/sdx55m` paths, `modemr.jsn` is a UTF-8
service-registry JSON (`mdm`/`modem`/`root_pd`, QMI 165), and `ipa_fws.mdt`
is ELF32 LE `ET_EXEC`, `e_machine=164` (`EM_QDSP6`), `e_shoff=0`, contradicting
its `ELF64` tag `[F, via #1506]`.

## 4. Honest negatives `[U]`

- The Pro `modem.img` is a database row only (size/md5/tag); no bytes were
  available and none were fetched `[N]`/`[U]`.
- No claim about the Pro image's FAT geometry or contents is made `[U]`.
- `db_type` values are database tags, not parsed facts `[I]`.

## 5. Status

The `modem` family on OnePlus_8_Pro is **present**: 9 rows, 6 payloads, 8/9
byte-identical local identities. The deliverable is the near-twin proof plus
the single honest negative `modem.img`; all other structure is credited to
#1506.
