# samsung Galaxy_Tab_A7_Wifi — `boot` family status (6 rows / 332,935,664 B — 99.0872% of the device census; five distinct md5 in six rows because `recovery.img` is recorded at two paths)

Analysis date: 2026-11-30. Analyst: OC-2 / 100milionseek-2 (issue #505, device package).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 rows),
`device-inventory.csv`. Container grammars come from
`research/fleet/boot-family-spec.md` (#829, 612 lines),
`research/fleet/boot-dtb.md`, and the AOSP `mkbootimg`/AVB specs those notes cite.
No payload was fetched or read; every number is command output.

**Verdict: PRESENT — 6 rows / 332,935,664 B, 99.0872% of the 38-row /
336,002,819-B device census.** It is a compact Samsung wifi-variant boot set:
`boot.img`, `dtbo.img`, `recovery.img` (twice, at two paths), a 4,592-B
`unsparse_super_empty.img` sparse stub and `vbmeta.img`. No container claim is
made here: the owning fleet note classifies each basename.

## 1. Scope and rows

| fact | value |
|---|---|
| device / codename | Galaxy Tab A7 Wifi / `gta4lwifi` |
| inventory `soc` | **blank** — SM6115 identification is `[S, via prior]` from `adsp.md` (#1114) and `research/laptop/qualcomm-adreno-a650-fleet.md:178` |
| device census | 38 rows / 336,002,819 B in 6 families |
| `boot` share | **6 rows / 332,935,664 B = 99.0872%** |
| paths | `radio` 5, `vendor/etc` 1 |
| `db_type` | `BOOT` 4, `DTB` 1, `AVB` 1 |
| distinct md5 | **5 of 6** — one duplicate pair |
| inventory status | `extract_status_22.2=fails`, `count_csv_total=33` (see §4) |

| filename | bytes | `db_type` | md5 prefix | md5 share | path |
|---|---:|---|---|---:|---|
| `boot.img` | 100,663,296 | BOOT | `2e52713274` | 1 | `radio` |
| `dtbo.img` | 25,165,824 | DTB | `3861407636` | 1 | `radio` |
| `recovery.img` | 103,546,880 | BOOT | `cf243f574d` | 1 | `radio` |
| `recovery.img` | 103,546,880 | BOOT | `cf243f574d` | 1 | `vendor/etc` |
| `unsparse_super_empty.img` | 4,592 | BOOT | `0a6b9ac607` | 1 | `radio` |
| `vbmeta.img` | 8,192 | AVB | `21fed087ae` | 1 | `radio` |

## 2. The duplicate-path pair [F]

`recovery.img` appears **twice** — 103,546,880 B and md5 prefix `cf243f574d`
at both `samsung/gta4lwifi/radio` and `samsung/gta4lwifi/vendor/etc` [F]. The
two rows are distinct `(filename, path)` entries but the **same bytes**: 6 rows
contain only 5 distinct md5s and 5 distinct filenames [F]. I count both rows in
all totals because that is how the matrix is built, and I do **not** deduplicate
the byte total. This is a recording-location duplicate, not two builds.

## 3. Applying the owning grammar

`boot-family-spec.md` §2 classifies `boot.img`/`recovery.img` as Android boot
images, §3 classifies `dtbo.img` as `dt_table`, and §4 classifies `vbmeta.img`
as AVB `AVB0` — all `[F, via prior]`. §7 quantifies a `db_type` defect, but
none of this device's four `BOOT` rows is the sparse-stub false positive:

- `unsparse_super_empty.img` is **4,592 B**, inside the fleet's 4,592–4,772-B
  range and below one 4 KiB boot page plus a kernel — the fleet note calls it a
  **sparse stub, not a boot image** `[I, via prior]`. Its `BOOT` label is a
  corpus classification, not my container claim [F].
- The two `recovery.img` and one `boot.img` rows are all ≥ 100,663,296 B, far
  above the fleet's smallest genuine boot image (8,388,608 B) [F].

No payload was read, so none of these class assignments is verified on this
device's bytes. They are applications of prior art, labelled accordingly.

## 4. Counts reported, not reconciled

`device-inventory.csv` records 38 matrix rows but `count_csv_total=33` — a
delta of **5** [F]. The single duplicate pair explains at most one row, so the
remaining four are not accounted for. I report this as `[U]` rather than
inventing a reconciliation. `in_sizes_csv=n`, so no size-table cross-check is
available [F]. `extract_status_22.2=fails` is likewise recorded, not explained.

## 5. Verdict table

| question | answer | class |
|---|---|---|
| rows / bytes | 6 / 332,935,664 B | [F] |
| share of device bytes | 99.0872% | [F] |
| distinct md5 | 5 of 6 | [F] |
| duplicate pair | `recovery.img`, two paths, same md5 | [F] |
| sparse stub | 1 (`unsparse_super_empty.img`, 4,592 B) | [F]/[I, via prior] |
| container internals | `[N]` — no payload read | [N] |
| 38 vs 33 count | unresolved, delta 5 | [F]/[U] |

## 6. Honest negatives

1. No payload read — no `ANDROID!` header, AVB descriptor or `dt_table` field
   is verified for this device.
2. The SM6115 SoC is blank in this device's inventory row; I cite the prior
   note's device-tree fetch rather than assert it from the inventory.
3. The 38-vs-33 delta and `extract_status=fails` are unexplained `[U]`.
4. The duplicate `recovery.img` is not counted twice as unique firmware.

## 7. Rule 1 pass

| file | before | after |
|---|---|---|
| `boot.md` | absent | created |
| `adsp.md` (#1114), `other.md` (#1120) | present | unchanged (cited) |
| `research/fleet/boot-family-spec.md` (#829) | owns grammars | unchanged |
| `docs/REPO-STATE-MAP.md` | no tab-A7-Wifi row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row.

## 8. Reproduce

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Galaxy_Tab_A7_Wifi']
b=[r for r in d if r['blob_family']=='boot']
t=sum(int(r['size_bytes']) for r in d)
print('device rows',len(d),'bytes',t)
print('boot rows',len(b),'bytes',sum(int(r['size_bytes']) for r in b),'pct %.4f'%(100*sum(int(r['size_bytes']) for r in b)/t))
print('paths',dict(Counter(r['db_path'].replace('samsung/gta4lwifi/','') for r in b)))
print('types',dict(Counter(r['db_type'] for r in b)))
print('distinct md5',len({r['md5_db'] for r in b}))
print('unique filenames',len({r['filename'] for r in b}))
for r in sorted(b,key=lambda r:(r['filename'],r['db_path'])):
    print(' ',r['filename'],r['size_bytes'],r['db_type'],r['md5_db'][:10],r['db_path'].replace('samsung/gta4lwifi/',''))
inv=[x for x in csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv')) if x['model']=='Galaxy_Tab_A7_Wifi'][0]
print('inventory',inv['build_codename'],repr(inv['soc']),inv['extract_status_22.2'],inv['count_csv_total'])
print('CSV rows',len(rows))"
```

## Sources

| claim | source | access |
|---|---|---|
| 6 boot rows, sizes, md5s, paths, types, device totals, inventory fields | `coverage-matrix.csv`, `device-inventory.csv` | 2026-11-30 |
| Boot/AVB/dt_table grammars, sparse-stub rule, `db_type` defect | `research/fleet/boot-family-spec.md` (#829), `boot-dtb.md` | 2026-11-30 |
| Device identity SM6115 / Adreno 610 | `adsp.md` (#1114), `research/laptop/qualcomm-adreno-a650-fleet.md:178` | 2026-11-30 |
