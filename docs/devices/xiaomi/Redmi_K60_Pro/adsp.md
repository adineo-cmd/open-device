# xiaomi Redmi_K60_Pro — `adsp` family (64 rows / 39,244,274 B, Qualcomm PIL split image)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1870](https://github.com/adineo-cmd/open-device/issues/1870).

Gate −1: extends device work; `research/laptop/qualcomm-pil-manifest-family.md`
(PDR `.jsn` semantics, socrates in the 17-device set), `implementations/pil-manifests/`
(parser and 41 tests), `research/fleet/qualcomm-modem-mdt-hash-attestation.md`
(MDT hash segment), `research/cdsp-fleet/census.md` (sibling CDSP grammar),
`research/laptop/qualcomm-adsp-bm2n-fleet.md` and #1874 (`gpu.md`: 630-row device
shape) are cited and reused, not rebuilt. Gate 0: comment 7254118547 — 5 exact
GitHub code-search queries, decision **PARTIAL**; hits are this repo's own work.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]` for public-source facts
read in prior work. No payload bytes were read here.

## 1. The 64 rows `[F]`

| property | value |
|---|---|
| rows / bytes / distinct md5 | **64 / 39,244,274 B / 64** |
| `db_type` | `MODEM` on all 64 rows |
| `db_path` | `xiaomi/socrates/modem/image` on all 64 rows |
| shape | 56 `adsp.bNN` segments, 1 `adsp.mdt`, 4 `adsp_dtb.*`, 3 `.jsn` PDR manifests |
| segment indices | `b00`–`b58` with **b32, b37, b57 missing** (56 present) |

Largest segments: `adsp.b43` (11,590,128 B), `adsp.b02` (6,453,380 B),
`adsp.b19` (3,505,988 B), `adsp.b25` (2,904,068 B), `adsp.b24` (2,683,864 B),
`adsp.b08` (2,610,360 B) `[F]`. Smallest: `adsp.b17` (82 B), `adsp.b15` (108 B),
`adsp.b06` (236 B), `adsp.b21` (272 B), `adsp.b35` (304 B) `[F]`.

The metadata file is `adsp.mdt` (8,524 B, md5 `3abd9c940d9d4650d376c7294af39180`),
and the device-tree split image is `adsp_dtb` with `b00` (148 B), `b01` (8,376 B),
`b02` (3,896 B) and `mdt` (4,044 B) `[F]`. The three manifests are
`adspr.jsn` (513 B, `5d262bb7661402a8d7ca9724bbb45d46`), `adsps.jsn` (515 B,
`cddb328503f04c634cc3251b89dad765`) and `adspua.jsn` (703 B,
`a43d66d0549e33cf421e25be06260ce0`) `[F]`. Those md5s are exact members of
the prior-art `.jsn` fleet table, which byte-verified them from public sources:
`adspr.jsn` → PDR domain `msm/adsp/root_pd` (instance 74), `adsps.jsn` →
`msm/adsp/sensor_pd` (74), `adspua.jsn` → `msm/adsp/audio_pd` (74)
`[S, via prior]`/`[F, md5 match]`.

## 2. Structural reading, credited `[S, via prior]`/`[I]`

- The `adsp.bNN` + `adsp.mdt` naming is the Qualcomm PIL split-image grammar:
  the `.mdt` is the ELF metadata/header segment and the `bNN` files are its
  numbered loadable segments `[I]`. `research/cdsp-fleet/census.md` documents
  the same grammar for the sibling CDSP subsystem (22 canonical files on 64
  devices, with `b16` absent), including a separate `cdsp_dtb.*` quartet
  `[F, via prior]`. This device's ADSP set matches that shape with a different
  gap pattern (`b32/b37/b57`) `[F]`/`[I]`.
- `research/fleet/qualcomm-modem-mdt-hash-attestation.md` established that
  Qualcomm `.mdt` files carry an ECDSA-P384-signed SHA-384 hash-segment table
  and a three-class tail fingerprint across 59 corpus devices `[S, via prior]`.
  Whether `adsp.mdt` specifically follows that variant is `[U]` — no bytes were
  read here.
- The three `.jsn` files are **not** split-image manifests: prior research
  identified them as JSON PDR service-registry manifests consumed by userspace
  `pd-mapper`, found by directory adjacency to the remoteproc firmware path;
  mainline's `qcom_pd_mapper.c` ships the same table compiled in as C
  `[S, via prior]`. The `r`/`s`/`ua` suffixes name protection domains
  (root/sensor/audio), not security variants `[S, via prior]`.
- `db_type=MODEM` on all 64 rows is a coarse corpus tag, not a claim that these
  files belong to the cellular modem `[I]`; the path is the modem *partition*,
  which co-hosts ADSP firmware `[I]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/64 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- No segment's ELF program headers, hash table, signature or byte content were
  inspected in this issue `[N]`/`[U]`.
- The 64 distinct md5s and 39,244,274-byte total are database facts, not
  independently fetched identities `[F]`.

## 4. Status

`adsp` on Redmi_K60_Pro is **present as 64 rows / 39,244,274 B**, a canonical
Qualcomm PIL split image with a 56-segment `bNN` ladder, `adsp.mdt`, a
`adsp_dtb.*` quartet and three md5-verified PDR manifests. Structure and
semantics are credited from prior studies; no bytes were fetched or committed.
