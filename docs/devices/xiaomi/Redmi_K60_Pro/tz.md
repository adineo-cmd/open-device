# xiaomi Redmi_K60_Pro — `tz` family (100 rows / 9,271,566 B, QSEE split apps + radio TEE images)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1877](https://github.com/adineo-cmd/open-device/issues/1877).

Gate −1: extends device work; `docs/devices/fairphone/FP6/tz.md` (the exact
10-row `mdt + b00..b08` QSEE-app grammar, 4-row `cpusys_vm`, six radio TEE
images and their AArch64 ELF structural findings), `docs/devices/oneplus/OnePlus_8/tz.md`
(ELF32/ELF64 split-app ISA histogram), `research/qualcomm/docs/trustzone-census.md`,
#1849/#1850 (MTK secure-world naming), #1870 (`adsp.md`) are cited and reused,
not rebuilt. Gate 0: comment 7254597024 — 5 exact GitHub code-search queries,
decision **PARTIAL**; two zero counts, no external decomposition.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. Verdict and shape `[F]`

`tz` is **present** as **100 rows / 9,271,566 B / 91 distinct md5** `[F]`.
`db_path`: `xiaomi/socrates/modem/image` 94 · `xiaomi/socrates/radio` 6 `[F]`.
A single verified pass partitions all 100 rows into disjoint groups `[F]`:

| group | rows | bytes | `db_type` mix |
|---|---:|---:|---|
| nine 10-row split apps (`featenabler`, `loadalgota64`, `winsecap`, `hdcp1`, `hdcp2p2`, `hdcpsrm`, `smplap64`, `sp_license`, `soter64`) | 90 | 2,557,581 | DRM 27 · UNKNOWN 24 · ELF64 11 · FINGERPRINT 10 · SECURITY 9 · CERT 9 |
| `cpusys_vm` 4-row split (`mdt` + `b00`–`b03`) | 4 | 537,217 | SECURITY 4 |
| six radio `.img` files (`tz`, `hyp`, `keymaster`, `devcfg`, `featenabler`, `uefisecapp`) | 6 | 6,176,768 | BOOT 1 · SECUREBOOT 1 · SECURITY 1 · UNKNOWN 3 |

Sum check: 90 + 4 + 6 = 100 rows; 2,557,581 + 537,217 + 6,176,768 = 9,271,566 B `[F]`. The nine split apps each consist of
`mdt` + `b00`–`b08` (nine segments), matching the **10-row generational grammar**
prior research established on FP6 `[F]`/`[S, via prior]`. `cpusys_vm` is the
4-row third shape `[F]`/`[S, via prior]`.

The six radio images are `tz.img` (3,973,120 B, `BOOT`), `hyp.img`
(1,458,176 B, `SECUREBOOT`), `keymaster.img` (409,600 B, `SECURITY`),
`devcfg.img` (57,344 B), `featenabler.img` (98,304 B) and `uefisecapp.img`
(180,224 B) `[F]`.

## 2. Structural reading, credited `[S, via prior]`/`[I]`

`FP6/tz.md` established that the 10-row `mdt + b00..b08` split apps are QSEE-
class Trusted Applications (fingerprint, HDCP set, OTA loader, Soter attestation,
SMPLAP, secure-processor licensing, Windows security), that `cpusys_vm` is a
CPU-subsystem VM image with a 4-row split, and that the six radio `.img` files
are monolithic AArch64 ELF partition images (QTEE, QHEE/hypervisor, KeyMaster,
devcfg, and the QSEE TAs uefisecapp/featenabler) `[S, via prior]`.
`OnePlus_8/tz.md` divides these split apps by ISA — `featenabler`, `loadalgota64`,
`smplap64`, `soter64`, `winsecap` are ELF64/AArch64; `hdcp1`, `hdcp2p2`,
`hdcpsrm`, `hdcptest`, `smplap32` are ELF32/ARM `[S, via prior]`. This device's
nine split apps include `sp_license` instead of `OnePlus_8`'s `hdcptest`/
`smplap32` `[F]`; their individual ISA is `[U]` — no bytes were read here.

`isa_identified` is blank on all 100 rows `[F]`; the structural facts above are
inherited, not re-derived `[I]`. Unlike the MTK devices (`Redmi_10S`,
`Poco_12C`), whose secure world is filed as `tee.img`/`gz.img` under `other`
(#1850/#1778), this device carries a full, named `tz` family `[F, via prior]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/100 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- No ELF program headers, hashes, signatures or magic bytes were inspected in
  this issue `[N]`/`[U]`.
- No claim is made about which exact build or secure-world generation these
  files come from `[U]`.

## 4. Status

`tz` on Redmi_K60_Pro is **present as 100 rows / 9,271,566 B**: nine 10-row QSEE
split apps, a 4-row `cpusys_vm` split and six radio TEE partition images.
Structure and ISA context are credited from prior studies; no bytes were fetched
or committed.
