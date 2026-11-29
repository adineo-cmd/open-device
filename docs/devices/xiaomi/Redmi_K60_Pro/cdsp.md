# xiaomi Redmi_K60_Pro — `cdsp` family (21 rows / 7,022,211 B, Qualcomm PIL split image)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1873](https://github.com/adineo-cmd/open-device/issues/1873).

Gate −1: extends device work; `research/cdsp-fleet/census.md` (canonical 23-file
CDSP grammar, `cdsp.mdt` reach, `cdspr.jsn` 2-value fleet split),
`research/laptop/qualcomm-pil-manifest-family.md` (PDR `.jsn` semantics),
`implementations/pil-manifests/` (parser/41 tests), #1870 (`adsp.md`) and #1871
(`boot.md`) are cited and reused, not rebuilt. Gate 0: comment 7254332154 —
5 exact GitHub code-search queries, decision **PARTIAL**; one zero count.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read
here.

## 1. The 21 rows `[F]`

| property | value |
|---|---|
| rows / bytes / distinct md5 | **21 / 7,022,211 / 21** |
| `db_type` | `COMPUTE` 20 · `UNKNOWN` 1 (`cdspr.jsn`) |
| `db_path` | `xiaomi/socrates/modem/image` on all 21 rows |
| shape | 15 `cdsp.bNN`, `cdsp.mdt`, 4 `cdsp_dtb.*`, `cdspr.jsn` |
| segment indices | `b00`–`b13` + `b15` (**b14 absent**) |

Largest segments: `cdsp.b08` (2,827,764 B), `cdsp.b04` (2,112,676 B),
`cdsp.b02` (1,663,741 B), `cdsp.b05` (118,792 B), `cdsp.b07` (99,604 B) `[F]`.
`cdsp.mdt` is 5,084 B (md5 `76a30acc28ef1d22ae646968a99caccf`), and the DTB
quartet is `cdsp_dtb.b00` (148 B), `b01` (512 B), `b02` (3,896 B) and `mdt`
(4,044 B) `[F]`.

`cdspr.jsn` is 513 B with md5 `49003ffcd10ec16dee11caad22b11b42` `[F]` — an
exact member of the prior-art 30-device, 513-B `cdspr.jsn` cluster that was
byte-verified from public sources and maps to PDR domain `msm/cdsp/root_pd`
(instance 76) `[S, via prior]`/`[F, md5 match]`.

## 2. Structural reading, credited `[S, via prior]`/`[I]`

`research/cdsp-fleet/census.md` established the canonical CDSP split-image
grammar across 64 devices: `cdsp.mdt` + a `bNN` ladder, a separate
`cdsp_dtb.*` quartet and `cdspr.jsn`, with 22 files tagged `COMPUTE` and the
manifest tagged `UNKNOWN` `[S, via prior]`. It also found that `cdsp.mdt` has no
large shared cluster (54 of 64 instances unique), while `cdspr.jsn` collapses
to **2 md5s** over 60 devices (30 + 30) `[S, via prior]`. This device's 21-row
slice matches that canonical shape with a shorter segment ladder (`b14` absent
vs the census's `b16` absent) `[F]`/`[I]`.

The `.jsn` file is a PDR service-registry manifest consumed by userspace
`pd-mapper`, *not* a split-image descriptor; `research/laptop/qualcomm-pil-manifest-family.md`
and `implementations/pil-manifests/` provide the parser, fixtures and 41 tests
`[S, via prior]`. The `COMPUTE`/`UNKNOWN` tags and the modem-image path are
corpus annotations; no claim is made here that the CDSP files are cellular
modem firmware `[I]`.

No ELF headers, hash table, signature or byte content were inspected in this
issue `[N]`/`[U]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/21 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- The md5s and byte sizes are database facts, not independently fetched
  identities `[F]`.
- No claim is made about the on-device CDSP hardware or why this device's
  ladder is shorter than the census's 64-device canonical set `[U]`.

## 4. Status

`cdsp` on Redmi_K60_Pro is **present as 21 rows / 7,022,211 B**: a canonical
Qualcomm CDSP PIL split image with a 15-segment `bNN` ladder, `cdsp.mdt`, a DTB
quartet and a fleet-verified 513-B `cdspr.jsn`. Structure and semantics are
credited from prior studies; no bytes were fetched or committed.
