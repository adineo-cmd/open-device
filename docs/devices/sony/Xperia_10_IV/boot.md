# sony Xperia_10_IV (pdx225) — `boot` family (3 rows / 125,837,312 B: 96 MiB boot + 24 MiB dtbo + 8 KiB vbmeta)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1907](https://github.com/adineo-cmd/open-device/issues/1907).

Gate −1: extends device work; `research/fleet/boot-dtb.md` (`dtb.img`/`dtbo.img`
are the same 32-byte `dt_table`, AVB0/AVBf layers), `Xperia_5_V/boot.md` (#1970,
Sony's four boot shapes and the 3-device `{boot,dtbo,vbmeta}` cohort),
`Xperia_5_II/boot.md` (#1952, 4-name signature and Sony 32 rows / 0 shared
md5s), `Xperia_10/boot.md` (#1898) and `Xperia_10_IV/adsp.md` (#1906) are cited
and reused, not rebuilt. Gate 0: comment 7257813130 — 5 exact GitHub code-search
queries, decision **PARTIAL**; one zero count, no public payload-level source.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; local payloads under `data-fetch/` searched by md5.
Stdlib Python 3 with `python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`,
`[S, via prior]`. No payload bytes were read.

## 1. The 3 rows `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `boot.img` | 100,663,296 | `bcc880771ee95ddb9afbbad65bc7114b` | `BOOT` | `sony/pdx225/radio` | **1** (this device) |
| `dtbo.img` | 25,165,824 | `a769104a14bca14375919b0bd8d9f385` | `DTB` | `sony/pdx225/radio` | **1** (this device) |
| `vbmeta.img` | 8,192 | `c7e4d8be15238c7711b6854e0953ae6f` | `AVB` | `sony/pdx225/radio` | **1** (this device) |

Rows / bytes / distinct md5: **3 / 125,837,312 / 3** — all at one path, no
duplicates `[F]`. The byte total verifies as 100,663,296 + 25,165,824 + 8,192 =
**125,837,312** `[F]`. All are `priority=P3`, `interface_documented=n`, blank
`isa_identified`, `blob_subfamily` and `sha256_if_listed` `[F]`.

The sizes are the familiar 96 MiB / 24 MiB / 8 KiB trio: `boot.img` at
100,663,296 B and `dtbo.img` at 25,165,824 B are each shared by many devices
fleet-wide, while 8,192 B is the dominant `vbmeta.img` size (94 devices per
`Xperia_5_V/boot.md`) `[F]`/`[S, via prior]`. But **all three md5s are
corpus-unique** to this device `[F]` — identical geometry, different content.

## 2. Exact-shape cohort `[F]`/`[I]`

Exactly three devices carry this exact `{boot.img, dtbo.img, vbmeta.img}` shape
and nothing else in the family: this one, `Xperia_10_V` (pdx235) and
`Xperia_5_III` (pdx214) `[F]` — the same three Sony devices noted in
`Xperia_5_V/boot.md` §5 `[S, via prior]`. Their sizes match name-for-name but
**all nine cross-device (filename, md5) comparisons are distinct** `[F]`:

| device | `boot.img` | `dtbo.img` | `vbmeta.img` |
|---|---|---|---|
| `Xperia_10_IV` | `bcc88077` | `a769104a` | `c7e4d8be` |
| `Xperia_10_V` | `579d4f10` | `00ea77d2` | `a4ae2495` |
| `Xperia_5_III` | `dc22de70` | `b0337c9f` | `06b5e5c2` |

This is the smallest instance of the Sony rule already established in #1952:
Sony contributes **32 boot rows over 12 devices with 0 shared boot md5s**,
because each boot chain carries its own kernel, DTB and AVB chain `[S, via
prior]`/`[I]`. `Xperia_10` and its four single-row siblings (35,610,624–
35,954,688 B boot images) are a shallower extract shape, not a different
conclusion `[F, via prior]`.

## 3. Sharp contrast with this device's ADSP rows `[F]`/`[I]`

The same device carries six `bm2n` ADSP rows (#1906) that are byte-identical to
`Xperia_10_V`, `Xperia_5_III` and a 25–26-device cross-vendor fleet `[F, via
prior]`. Its boot rows share **zero** md5s even with those two Sony siblings
`[F]`. So the device-level heuristic "shared firmware means sibling builds"
is false at family granularity: a platform-level DSP payload can be universal
while the boot chain remains device-unique `[I]`. #1970 made the same point for
the `Xperia_5_V`/`Xperia_1_V` twin pair (45/45 ADSP shared, 0/5 boot shared)
`[S, via prior]`; this device is an independent, three-device instance `[I]`.

## 4. Container and honest negatives `[N]`/`[U]`

- `db_type=DTB` on `dtbo.img` and `db_type=AVB` on `vbmeta.img` are corpus
  columns, not header reads here `[N]`. `boot-dtb.md` established that the
  `dt_table` container is a 32-byte big-endian header with magic `0xd7b7ab1e`,
  and that AVB0/AVBf layers can be verified against real bytes `[S, via prior]`;
  neither is re-derived here `[N]`.
- `db_type=BOOT` on `boot.img` says nothing about Android boot header version,
  kernel, ramdisk, slot or signature `[U]`.
- **0/3** rows have byte-identical local payloads by md5 in `data-fetch/` (only
  `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- `soc=Qualcomm SM6375 Snapdragon 695`, `soc_source=builds.csv`,
  `in_builds_csv=y` in `device-inventory.csv` `[F]`; no silicon claim is derived
  from a boot image `[U]`.
- No bytes were fetched or committed.

## 5. Status

`boot` on Xperia_10_IV is **present as 3 rows / 125,837,312 B / 3 md5** in the
96 MiB / 24 MiB / 8 KiB shape shared exactly with `Xperia_10_V` and
`Xperia_5_III` — yet with zero shared md5s across all nine comparisons, and all
three md5s corpus-unique. Against the device's 6/6 platform-shared ADSP rows,
this is another clean family-granularity counterexample. No container-level
claim is made.
