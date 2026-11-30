# sony Xperia_1_V (pdx234) — `boot` family (5 rows / 239,087,616 B: a rare 5-name form including `init_boot.img`, with fleet-standard sizes and five device-unique md5s)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1943](https://github.com/adineo-cmd/open-device/issues/1943).

Gate −1: extends device work; `OnePlus_7T_Pro/boot.md` (#1466, the
fixed-capacity-window reading), `Xperia_1_II/boot.md` (#1934, standard sizes
with unique content), `Xperia_10_V/boot.md` (#1925), `Xperia_5_V/boot.md`,
`research/fleet/boot-family-spec.md` and `Xperia_1_V/adsp.md` (#1942, this
device's 69-row identity) are cited and reused, not rebuilt. Gate 0: comment
7273838979 — 3 exact GitHub code-search queries, **PARTIAL**: 0 / 1 / 1 hits,
device/wiki/manifest pages only; no boot/VBMT/AVB decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; `python3 -I` stdlib only. Evidence classes `[F]`, `[I]`,
`[N]`, `[U]`, `[S, via prior]`. No payload bytes were read or committed.

## 1. The 5 rows `[F]`

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---:|
| `boot.img` | 100,663,296 (96 MiB) | `18926fef0b63b38553fef2768ebf3e1c` | `BOOT` | `sony/pdx234/radio` |
| `recovery.img` | 104,857,600 (100 MiB) | `542eca2ebaa2f693b4c87311ff0da698` | `BOOT` | `sony/pdx234/radio` |
| `init_boot.img` | 8,388,608 (8 MiB) | `e353020339533522309b117fd69d430a` | `BOOT` | `sony/pdx234/radio` |
| `dtbo.img` | 25,165,824 (24 MiB) | `069420ec43ad5ba306df5621441af9ea` | `DTB` | `sony/pdx234/radio` |
| `vbmeta.img` | 12,288 (12 KiB) | `21f7ba187a1c09876f40551c9231ce7f` | `AVB` | `sony/pdx234/radio` |

Rows / bytes / distinct md5: **5 / 239,087,616 / 5** `[F]`; the family is
50.8067 % of the device's 470,583,271-B slice `[F]`. The first four rows are
exact MiB multiples; `vbmeta.img` is 12 KiB (not the more common 8 KiB) `[F]`.
`interface_documented=n`, `isa_identified` and `sha256_if_listed` blank on all
five `[F]`; no payload was fetched, so no boot header, kernel/ramdisk, AVB or
slot claim is made `[N]`/`[U]`.

## 2. Fleet-standard capacities, five corpus-unique contents `[F]`/`[I]`

Each md5 occurs on **exactly one device** fleet-wide while the sizes are busy:

| filename | size | devices at this size | devices with this md5 |
|---|---:|---:|---:|
| `boot.img` | 96 MiB | **53** | **1** |
| `recovery.img` | 100 MiB | **28** | **1** |
| `init_boot.img` | 8 MiB | **29** | **1** |
| `dtbo.img` | 24 MiB | **72** | **1** |
| `vbmeta.img` | 12 KiB | **11** | **1** |

This is #1466's fixed-capacity-window reading, now on the 100-MiB recovery and
8-MiB `init_boot` rows too `[I]`. The `boot.img`/`recovery.img` pair has
**different** sizes here (96 vs 100 MiB), unlike the equal-size pairs in
#1934/#1925 `[F]`.

## 3. A rare five-name form, shared shape but zero content with every control `[F]`/`[I]`

Across 123 boot-bearing devices there are **23** distinct boot-name forms;
this device's form `{boot, recovery, init_boot, dtbo, vbmeta}.img` occurs on
**3 devices**: this device, `Xperia_5_V` and `OnePlus_12R` `[F]`. #1934's
4-name form (no `init_boot.img`) is carried by five devices `[S, via prior]`.

Against four controls, every shared filename has a **different** md5:

| control | shared names | md5-identical |
|---|---:|---:|
| `Xperia_5_V` (sibling) | 5 | **0** |
| `Xperia_10_V` | 3 | **0** |
| `Xperia_10_IV` | 3 | **0** |
| `Xperia_1_II` | 4 | **0** |

The `Xperia_5_V` control is the sharpest: same five filenames and same five
sizes, sibling codename (pdx234 vs pdx235), yet 0/5 shared bytes `[F]`. Yet
the two devices' ADSP families are **45/45 byte-identical** (#1942) `[F, via
prior]`. So within one Sony pair the DSP payloads are wholly shared while the
boot chain is wholly distinct — the family-selective sharing law from
#1925/#1934 holds on this deepest extract too `[I]`. I make no claim about why
(signing, build vintage and device-specific AVB keys all fit) `[U]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/5** rows have a byte-identical local payload under workspace `data-fetch/`
  trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
- No boot-header parse, kernel/ramdisk extraction, AVB/VBMT verification or
  slot/signing claim was performed `[N]`/`[U]`. `BOOT`/`DTB`/`AVB` are corpus
  columns `[I]`.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer boot-chain hardware `[U]`.
- No bytes were fetched or committed.

## 5. Status

`boot` on Xperia_1_V is **present as 5 rows / 239,087,616 B / 5 md5**, a rare
5-name form with `init_boot.img` alongside the four standard partitions. Every
size is a fleet-standard capacity while every md5 is corpus-unique; all five
contents differ from the sibling `Xperia_5_V`, even though their 45 ADSP rows
are identical. Deliverable is the filing-level census; byte-level and hardware
claims remain `[U]`.
