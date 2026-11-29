# xiaomi Redmi_K60_Pro — `modem` family (43 rows / 520,701,752 B, PIL split image + monolithic image)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1875](https://github.com/adineo-cmd/open-device/issues/1875).

Gate −1: extends device work; `research/fleet/qualcomm-modem-mdt-hash-attestation.md`
(MDT ECDSA-P384 hash-segment study), `research/laptop/qualcomm-pil-manifest-family.md`
(PDR `.jsn`, including `battmgr.jsn` and `modemr.jsn`), `research/fleet/pil-metadata-sweep.md`,
#1870 (`adsp.md`) and #1873 (`cdsp.md`) are cited and reused, not rebuilt.
Gate 0: comment 7254418640 — 5 exact GitHub code-search queries, decision
**PARTIAL**; hits are own docs and ROM/vendor noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read
from the matched file beyond md5 computation.

## 1. The 43 rows `[F]`

| property | value |
|---|---|
| rows / bytes / distinct md5 | **43 / 520,701,752 / 43** |
| `db_type` | `CELL` 34 · `UNKNOWN` 4 · `ELF64` 4 · `CELL_WIFI_GPS_BLUETOOTH` 1 |
| `db_path` | `xiaomi/socrates/modem/image` (42) · `xiaomi/socrates/radio` (1) |
| shape | 29 `modem.bNN`, `modem.mdt`, 4 `modem_dtb.*`, 6 `ipa_fws.*`, 1 `modem.img`, 2 PDR `.jsn` |

The monolithic `modem.img` is **371,535,872 B** (md5
`df70ab9b4d0a…`), tagged `CELL_WIFI_GPS_BLUETOOTH` at the radio path — the
single largest row and **71.36 %** of this family's bytes `[F]`.

The PIL split image has 29 `modem.bNN` segments (`b00`–`b31`, with **b14, b21,
b30 absent**) and `modem.mdt` (6,364 B, md5 `c95024effb72…`) `[F]`. Largest
segments: `modem.b23` (42,393,664 B), `modem.b24` (42,896,512 B),
`modem.b18` (16,916,808 B), `modem.b19` (15,491,335 B), `modem.b11`
(4,479,696 B) `[F]`. The DTB quartet is `modem_dtb.b00` (148 B), `b01` (512 B),
`b02` (3,896 B) and `mdt` (4,044 B) `[F]`.

The `ipa_fws` split image has `b00`–`b04` (212 / 18,456 / 128 / 1,000 / 3,992 B)
and `ipa_fws.mdt` (4,204 B) `[F]`. The two PDR manifests are `battmgr.jsn`
(516 B, `0d755b18c243…`) and `modemr.jsn` (710 B, `72b46949d078…`) `[F]`; both
md5s are prior-art byte-verified fleet members — `battmgr.jsn` maps to
`msm/adsp/charger_pd` (instance 74) and `modemr.jsn` to `msm/modem/root_pd`
(instance 180), the latter on 15 devices `[S, via prior]`/`[F, md5 match]`.

## 2. Structural reading, credited `[S, via prior]`/`[I]`

- Qualcomm `.mdt` files carry an ECDSA-P384-signed SHA-384 hash-segment table
  with a three-class tail fingerprint across 59 corpus devices
  `[S, via prior]`. Whether `modem.mdt` here follows that exact variant is
  `[U]` — no bytes were read here.
- The `battmgr.jsn` row is filed under `modem` but declares an **ADSP** charger
  protection domain; prior research explicitly notes this family/path mismatch
  `[S, via prior]`. The manifest is a userspace `pd-mapper` PDR registry, not a
  split-image descriptor `[S, via prior]`.
- The `CELL`/`CELL_WIFI_GPS_BLUETOOTH` tags are coarse corpus annotations; the
  co-location of modem, IPA firmware and ADSP-domain manifests at the modem
  image path is a capture fact `[I]`.

## 3. Local payload match `[F]`/`[I]`

A recursive md5 scan of `data-fetch/` found **1/43** corpus md5s present locally:
`ipa_fws.b02` (128 B, `f012db03ebbd…`) matches copies at
`data-fetch/second-device/larry/tree-vendor/firmware/ipa_fws.b03`,
`data-fetch/second-device/instantnoodle/tree-vendor/firmware/ipa_fws.b03` and
`data-fetch/enchilada/tree_firmware/ipa_fws.b03` `[F]`. The filename differs
(`b02` in the corpus, `b03` locally); md5 identity is sufficient to call it the
same 128-B content, but no structural claim is made about it `[I]`.

## 4. Honest negatives `[N]`/`[U]`

- 42/43 rows have no local md5 match `[F]`.
- No ELF headers, hash table, signature, checksum or magic bytes were
  inspected in this issue `[N]`/`[U]`.
- No claim is made about the on-device modem generation, ISA or why this
  device carries both a monolithic image and a PIL split image `[U]`.

## 5. Status

`modem` on Redmi_K60_Pro is **present as 43 rows / 520,701,752 B**: a dominant
371,535,872-B radio `modem.img`, a 29-segment Qualcomm PIL split image with DTB
quartet, a 6-file `ipa_fws` image and two fleet-verified PDR manifests, with one
128-B local md5 match. Structure is credited from prior studies; no new byte
claims were made and no bytes were committed.
