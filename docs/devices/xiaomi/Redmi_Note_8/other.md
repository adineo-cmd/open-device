# xiaomi Redmi_Note_8 — `other` family (6 rows / 613,468 B, touch-panel and fingerprint)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1894](https://github.com/adineo-cmd/open-device/issues/1894).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_Note_8/gpu.md` (#1892,
the `goodixfp`/`fpctzappfingerprint` same-size-different-md5 guard), `adsp.md`
(#1888), `research/fleet/other-touch.md` (touch-panel/fingerprint study),
`research/fleet/other-fingerprint.md` and `Redmi_10S/other.md` (#1849) are cited
and reused, not rebuilt. Gate 0: comment 7255589917 — 5 exact GitHub code-search
queries, decision **PARTIAL**; hits are porting docs/MIUI noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. The 6 rows `[F]`

| filename | bytes | md5 | `db_type` | `blob_subfamily` |
|---|---:|---|---|---|
| `focaltech_ts_fw_huaxing.bin` | 131,072 | `f6926848ecc401df85af02eaeceaa269` | `UNKNOWN` | `misc` |
| `goodixfp.mdt` | 7,260 | `c51463519dd55aabe42afa8f084807f8` | `ELF64` | `touch` |
| `novatek_ts_ebbg_fw.bin` | 118,784 | `403424dd1bb6f0dd5c1e88c63739ce7d` | `UNKNOWN` | `misc` |
| `novatek_ts_ebbg_mp.bin` | 118,784 | `9ea56421e12d1e5be3e580923215d3db` | `UNKNOWN` | `misc` |
| `novatek_ts_tianma_fw.bin` | 118,784 | `1765167d7c99a19f531e4ec5f43b02da` | `UNKNOWN` | `misc` |
| `novatek_ts_tianma_mp.bin` | 118,784 | `0844d23c906181bef0fe391c0872a17f` | `UNKNOWN` | `misc` |

Rows / bytes / distinct md5: **6 / 613,468 / 6** — all at
`xiaomi/ginkgo/vendor/firmware` `[F]`. A single verified pass partitions them:

| group | rows | bytes | basis |
|---|---:|---:|---|
| Novatek touch (`ebbg` and `tianma` panels, `_fw`/`_mp` pairs) | 4 | 475,136 | four 118,784-B files, 4 md5 |
| FocalTech touch (`huaxing` panel) | 1 | 131,072 | `focaltech_ts_fw_huaxing.bin` |
| Goodix fingerprint MDT | 1 | 7,260 | `goodixfp.mdt`, `ELF64`, subfamily `touch` |

Sums: 475,136 + 131,072 + 7,260 = 613,468 B `[F]`.

## 2. Structural reading, credited `[S, via prior]`/`[I]`

- `research/fleet/other-touch.md` documents the 880-row `other`/`touch`
  subfamily, including Novatek and FocalTech panel firmware and the
  `goodixfp.*` fingerprint group `[S, via prior]`. The four Novatek files are
  two panel suppliers × two image roles (`fw` and `mp`) at one size `[F]`/`[I]`;
  no claim is made about the MP/FW distinction's semantics beyond the names `[U]`.
- `goodixfp.mdt` is a Goodix fingerprint Trusted Application MDT, not a
  monolithic fingerprint blob `[S, via prior]`. `Redmi_Note_8/gpu.md` (#1892)
  established that it is **7,260 B with a different md5** from the
  `fpctzappfingerprint.mdt` filed under `gpu` — the same size, two vendors, two
  families, one "size ⇒ identity" trap `[F, via prior]`/`[I]`.
- The `misc` vs `touch` subfamily split is a corpus annotation; the filename
  semantics are credited, not re-derived `[I]`. No container, checksum or ISA
  bytes were inspected `[N]`/`[U]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/6 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- No claim is made about on-device touch controllers, panel suppliers'
  identity beyond filenames, or why only these six residual rows were captured
  `[U]`.
- No bytes were fetched or committed.

## 4. Status

`other` on Redmi_Note_8 is **present as 6 rows / 613,468 B**: four Novatek
panel images, one FocalTech panel image and one Goodix fingerprint MDT, with
six distinct md5s and zero local matches. Vendor/structure facts are credited
from prior studies; no byte claims were made here.
