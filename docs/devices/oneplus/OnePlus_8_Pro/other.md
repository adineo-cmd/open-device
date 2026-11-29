# OnePlus_8_Pro — `other` family (302 rows, near-twin catch-all)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1525](https://github.com/adineo-cmd/open-device/issues/1525).

Gate −1: extends the device-stub pattern; #1507 (OnePlus_8 `other` catch-all
decomposition) is cited and reused, not rebuilt. Gate 0: comment 7251474647,
decision **PARTIAL** — 5 exact GitHub code-search queries returned manifests
and wiki pages; no source classifies the Pro-specific group.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| property | OnePlus_8 | OnePlus_8_Pro |
|---|---:|---:|
| rows | 300 | 302 |
| distinct filenames | 233 | 235 |
| distinct md5 | 263 | 265 |
| distinct sizes | 189 | 189 |
| total bytes | 125,276,084 | 125,295,696 |

`db_type` on the Pro: UNKNOWN 161 / ELF64 45 / TOUCHSCREEN 44 / FASTCHG 43 /
FINGERPRINT 8 / AUDIO 1 — the same tag distribution as OnePlus_8 except two
extra UNKNOWN rows `[F]`.

## 2. Twin overlap `[F]`

At the `(filename, size, md5)` level the two devices share 248 triples;
OnePlus_8 has 19 unique triples and OnePlus_8_Pro has 21 `[F]`. The 21
Pro-specific triples (and the 19 OnePlus_8 counterparts) are concentrated in
three groups:

- **SLPI PIL segments**: `slpi.mdt` plus `b00`, `b01`, `b02`, `b03`, `b04`,
  `b14`, `b15`, `b16`, `b17`, `b19`, `b20`, `b21` — 13 files, each with a
  device-specific md5 and mostly device-specific sizes `[F]`.
- **Camera calibration**: `calibrationOutput_uw.bin` (2,048 B),
  `darksight_main.bin` and `darksight_ultrawide.bin` (~9.56 MB each),
  `distortion_result.bin` (256 B) `[F]`.
- **Fingerprint metadata**: `gfp9608.mdt` and `gfp9638.mdt` (7,464 B each)
  `[F]`.

All remaining catch-all rows (VOOC firmware, touchscreen images, the other
PIL TA stems, WLAN/BT companions) are byte-identical twins after the
`instantnoodle`→`instantnoodlep` path rename `[F]`.

## 3. Payload match `[F]` / `[N]`

281/302 Pro rows have byte-identical local payloads under
`data-fetch/second-device/instantnoodle/` (md5 + size matched); 21 rows have
no matching local payload `[F]`. The 21 unmatched rows are exactly the
Pro-specific group above: 13 SLPI files, 4 camera-calibration files
(`calibrationOutput_IR.bin`, `calibrationOutput_uw.bin`,
`calibrationOutput_wt.bin`, `distortion_result.bin`), 2 darksight files and 2
fingerprint `.mdt` files `[F]`. No payload was fetched and no bytes are
committed.

## 4. Relation to #1507 `[I]`

The catch-all decomposition from #1507 transfers to the 281 shared rows: PIL
TA segments, OPlus VOOC charging firmware, touchscreen images and
camera/BT companions under the same `db_path` categories `[I]`. The 21
device-specific rows are new coverage content, not duplicates; their
filenames and sizes are facts, but their internal formats are `[U]`.

## 5. Honest negatives `[N]` / `[U]`

- The 21 no-local rows are database facts only; no container, ISA or
  interface claim is made for them `[N]`/`[U]`.
- `db_type` tags are database classifications `[I]`.
- Whether the Pro-specific SLPI/camera/fingerprint payloads exist in an
  unindexed firmware build is `[U]`.

## 6. Status

`other` on OnePlus_8_Pro is **present** and largely a byte-identical twin of
OnePlus_8's catch-all: 302 rows, 248 shared triples, 281 local identities.
The substantive results are the 21-row device-specific group and the clean
separation of honest negatives. Deep decoding remains `[U]`.
