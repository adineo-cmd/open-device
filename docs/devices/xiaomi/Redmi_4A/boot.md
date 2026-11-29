# xiaomi Redmi_4A — `boot` family (3 rows / 54,030,948 B, all three non-boot images distinct)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1853](https://github.com/adineo-cmd/open-device/issues/1853).

Gate −1: extends the device-stub pattern; `research/fleet/boot-family-spec.md`
(the 7-row non-MiB cohort), `sharing-clusters.csv` (all three md5 cluster sizes)
and #1844 (`Redmi_10S/boot.md`) are cited and reused, not rebuilt. Gate 0:
comment 7253208646, decision **PARTIAL** — 5 exact GitHub code-search queries;
no source decomposes these three rows.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. The three rows `[F]`

| filename | bytes | MiB | md5 | fleet cluster |
|---|---:|---:|---|---|
| `boot.img` | 21,241,856 | 20.2578 | `58c56b60f6830154dbbf4920769560c8` | 1 device (Redmi_4A only) |
| `recovery.img` | 32,784,384 | 31.2656 | `194e45dd98d8b518361d9b3a0d7d9e7c` | 1 device (Redmi_4A only) |
| `unsparse_super_empty.img` | 4,708 | 0.0045 | `b22634e2d68f6d3ccf27ac2227e0ce1e` | 2 devices (Mi8917, Mi8937) |

Total **54,030,948 B**, three distinct md5s, all `db_type=BOOT`, blank
`blob_subfamily`, at `xiaomi/Mi8917/radio` `[F]`. The fleet-cluster counts are
from `sharing-clusters.csv` `[F]`. Two rows are device-unique; only the tiny
`unsparse_super_empty.img` is shared, with the sibling Redmi device's codename
Mi8937 `[F]`.

## 2. The non-MiB cohort `[F, via boot-family-spec.md]`

`research/fleet/boot-family-spec.md` found that 118 of 125 `boot.img` rows in the
corpus are exact MiB multiples (96 MiB ×53, 64 MiB ×25, 192 MiB ×21) and
concluded those sizes are likely **partition capacities**, while the 7
non-aligned rows likely record **real image lengths** `[F/I, via prior]`.
`Redmi_4A`'s `boot.img` at 21,241,856 B = 20.2578 MiB is one of those 7, along
with `Poco_3S` (21,788,672 B) and five Sony Xperias `[F, via prior]`. The
`recovery.img` (31.2656 MiB) is likewise not MiB-aligned `[F]`.

No Android boot header (magic `ANDROID!`), page size, kernel offset or ramdisk
claim is made here — no bytes were read in this issue `[N]`/`[U]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/3 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- `unsparse_super_empty.img` is not a boot image despite its `BOOT` tag; its
  4,708 B and `unsparse_super_empty` name indicate an empty sparse super
  partition image `[I]`; its exact format is `[U]`.
- The inventory's empty SoC cell gives no hardware identification `[F]`/`[U]`.
- Whether the MiB/non-MiB split reflects capacity vs image length is inherited
  from prior research `[I]`, not re-derived here.

## 4. Status

`boot` on Redmi_4A is **present** as three distinct rows / 54,030,948 B: a
fleet-unique `boot.img` and `recovery.img`, plus the 4,708 B
`unsparse_super_empty.img` shared only with Mi8937. The non-MiB real-image-length
finding is credited from the family study; no bytes were fetched or committed.
