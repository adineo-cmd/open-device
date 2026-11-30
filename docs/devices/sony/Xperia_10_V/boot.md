# sony Xperia_10_V (pdx235) — `boot` family (3 rows / 125,837,312 B: 96 MiB boot + 24 MiB dtbo + 8 KiB vbmeta)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1925](https://github.com/adineo-cmd/open-device/issues/1925).

Gate −1: extends device work; `docs/devices/sony/Xperia_10_V/gpu.md` (#1928,
same-device family-selective twin diff), `Xperia_10_V/adsp.md` (#1924, 6/6
platform-shared ADSP rows), `research/fleet/boot-dtb.md` (byte-verified
`dt_table` container and AVB layers), `research/fleet/boot-family-spec.md`
(boot/DTB/AVB fleet laws), `Xperia_5_V/boot.md` (#1970, Sony boot shapes) and
`Xperia_10_IV/boot.md` (#1907, exact 3-row twin) are cited and reused, not
rebuilt. Gate 0: comment 7269527604 — 5 exact GitHub code-search queries,
**PARTIAL**: three zero counts for the exact md5s, three Sailfish docs for
`pdx235`/`vbmeta.img`, no payload-level source or decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; `python3 -I` stdlib only. Evidence classes `[F]`, `[I]`,
`[N]`, `[U]`, `[S, via prior]`. No payload bytes were read or committed.

## 1. The 3 rows `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `boot.img` | 100,663,296 | `579d4f108d2418bc99caa3453ceb7c7a` | `BOOT` | `sony/pdx235/radio` | **1** (this device) |
| `dtbo.img` | 25,165,824 | `00ea77d2629dd6eb99a85684c696f607` | `DTB` | `sony/pdx235/radio` | **1** (this device) |
| `vbmeta.img` | 8,192 | `a4ae24956341a61f939eb784af8fe334` | `AVB` | `sony/pdx235/radio` | **1** (this device) |

Rows / bytes / md5 / paths: **3 / 125,837,312 / 3 / 1**; verify
100,663,296 + 25,165,824 + 8,192 = **125,837,312 B** `[F]`. All are
`priority=P3`, `interface_documented=n`, with blank `isa_identified`,
`blob_subfamily` and `sha256_if_listed` `[F]`. The sizes are the familiar
96 MiB / 24 MiB / 8 KiB trio: fleet-wide the 96 MiB `boot.img` size occurs on
**53** rows, the 24 MiB `dtbo.img` size on **72** rows, and the 8 KiB
`vbmeta.img` size on **93** devices `[F]`. All three md5s are corpus-unique to
this device `[F]` — identical geometry, different content `[I]`.

## 2. Exact-shape cohort and the zero-md5 law `[F]`/`[I]`

Exactly `{boot.img, dtbo.img, vbmeta.img}` and no other boot filename occurs on
**6 devices**: `Edge_20`, `Edge_2021`, `Nord_200`, `Xperia_10_IV` (pdx225),
`Xperia_10_V` (this device) and `Xperia_5_III` (pdx214) `[F]`. The Sony
three-device subset and its all-distinct md5s were already documented in
`Xperia_10_IV/boot.md` §2 `[S, via prior]`; this issue re-verifies the full
six-device cohort `[F]`. Against the two Sony twins:

| device | `boot.img` | `dtbo.img` | `vbmeta.img` |
|---|---|---|---|
| `Xperia_10_IV` | `bcc88077` | `a769104a` | `c7e4d8be` |
| `Xperia_10_V` | `579d4f10` | `00ea77d2` | `a4ae2495` |
| `Xperia_5_III` | `dc22de70` | `b0337c9f` | `06b5e5c2` |

All **nine** cross-device (filename, md5) comparisons are distinct `[F]`. This
is an instance of the Sony rule in `Xperia_5_II/boot.md` and `Xperia_5_V/boot.md`:
Sony boot chains carry per-device kernel/DTB/AVB builds, so shared bytes are
not expected even at identical sizes `[S, via prior]`/`[I]`.

## 3. Family-granularity contrast with this device's ADSP rows `[F]`/`[I]`

`Xperia_10_V/adsp.md` (#1924) verified that this device's six `bm2n` ADSP rows
are byte-identical to `Xperia_10_IV` and `Xperia_5_III` and shared with a
25–26-device cross-vendor fleet `[F, via prior]`. This device's boot rows share
**zero** md5s even with those two Sony twins `[F]`. So "shared firmware means
sibling builds" is false at family granularity: platform-common DSP payloads
coexist with device-unique boot chains `[I]`. `Xperia_10_IV/boot.md` §3 made the
same argument from the twin side `[S, via prior]`; this is the symmetric
instance.

## 4. Container and honest negatives `[N]`/`[U]`

- `db_type=DTB` on `dtbo.img` and `db_type=AVB` on `vbmeta.img` are corpus
  columns, not header reads here `[N]`. `boot-dtb.md` established that
  `dtbo.img` is the AOSP `dt_table` container (32-byte big-endian header,
  magic `0xd7b7ab1e`) and that AVB0/AVBf layers can be verified against real
  bytes; `boot-family-spec.md` adds the 256-B AVB header/64-B footer laws
  `[S, via prior]`. Neither is re-derived here `[N]`.
- `db_type=BOOT` on `boot.img` says nothing about Android boot-header version,
  kernel, ramdisk, slot or signature `[U]`.
- `soc=Qualcomm SM6375 Snapdragon 695`, `soc_source=builds.csv`,
  `in_builds_csv=y` in `device-inventory.csv` `[F]`; no silicon claim is derived
  from a boot image `[U]`.
- **0/3** rows have a byte-identical local payload by md5 under the workspace
  `data-fetch/` trees; no data-fetch directory is present in this workspace
  now `[F]`/`[N]`. No bytes were fetched or committed.

## 5. Status

`boot` on Xperia_10_V is **present as 3 rows / 125,837,312 B / 3 md5** in the
96 MiB / 24 MiB / 8 KiB shape shared with five other devices and with two Sony
twins, yet with all three md5s corpus-unique and zero shared across the nine
twin comparisons. Against this device's 6/6 platform-shared ADSP rows this is a
clean family-granularity counterexample. No container-level claim is made.
