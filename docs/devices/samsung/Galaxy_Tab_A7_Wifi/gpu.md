# samsung Galaxy_Tab_A7_Wifi — `gpu` family status (7 rows / 146,260 B — carried-not-loaded Adreno superset: zero `a610_*` files on an Adreno 610 device, with four a620/a630/a650/a702 files the a650 fleet note marks not loaded)

Analysis date: 2026-11-30. Analyst: OC-2 / 100milionseek-2 (issue #505, device package).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 rows),
`device-inventory.csv`. Container grammars come from
`research/fleet/gpu-bdwlan.md` (ZAP/SQE/GMU) and
`research/fleet/other-gpu-compute.md`; the device's SoC/GPU binding and the
"carrying ≠ loading" correction come from
`research/laptop/qualcomm-adreno-a650-fleet.md` §4 (383 lines). The exact
7-file set is already tabulated in `docs/devices/samsung/Galaxy_Note_10/gpu.md`.
All are cited, not re-derived. No payload was fetched or read.

**Verdict: PRESENT as a 7-row / 146,260-B vendor partition superset — not as
seven live GPU firmware builds.** The device's `soc` cell is blank in the
inventory; prior art identifies `gta4l/gta4lwifi` as SM6115 `bengal` with
`TARGET_BOARD_PLATFORM_GPU := qcom-adreno610`, and states that the `a650_gmu.bin`
bytes on these devices are **not loaded** [S, via prior]. The corpus carries
zero `a610_*` files for this device and four GPU generations of a620/a630/a650/
a702 files. That gap is the substantive result.

## 1. Scope and rows

| fact | value |
|---|---|
| device / codename | Galaxy Tab A7 Wifi / `gta4lwifi` |
| inventory `soc` | **blank** — SM6115 / Adreno 610 is `[S, via prior]` from `qualcomm-adreno-a650-fleet.md:178` and 19 public device-tree hits |
| device census | 38 rows / 336,002,819 B in 6 families |
| `gpu` share | **7 rows / 146,260 B = 0.0435%** |
| path | `vendor/firmware` (all 7) |
| `db_type` | `ELF64` 3, `AUDIO` 2, `UNKNOWN` 1, `GPU` 1 |
| distinct md5 | 7 of 7 |

| filename | bytes | `db_type` | md5 prefix | md5 share |
|---|---:|---|---|---:|
| `a620_zap.mdt` | 6,860 | ELF64 | `a99d8d3e89` | 2 |
| `a630_sqe.fw` | 32,264 | GPU | `df35307c61` | **15** |
| `a650_gmu.bin` | 41,548 | AUDIO | `a2b9504e3d` | **14** |
| `a650_sqe.fw` | 31,632 | AUDIO | `353e247b2c` | **14** |
| `a650_zap.mdt` | 6,860 | ELF64 | `91c1429b09` | 2 |
| `a702_sqe.fw` | 20,388 | UNKNOWN | `384f8e93a0` | 3 |
| `a702_zap.mdt` | 6,708 | ELF64 | `ba56226929` | 2 |

## 2. The carried-not-loaded finding

All 7 files are at `vendor/firmware` [F]. Three md5s are shared with 14–15
devices fleet-wide (`a630_sqe.fw` 15, `a650_gmu.bin` 14, `a650_sqe.fw` 14) [F];
the four ZAP headers and `a702_sqe.fw` are 2–3-shared [F]. None is
device-unique.

`research/laptop/qualcomm-adreno-a650-fleet.md` §4 establishes, from a fetched
mainline `a6xx_catalog.c` entry binding chip id `0x06050002` to
`a650_gmu.bin`/`a650_sqe.fw`, that only **9 of 14** devices carrying those
bytes actually load them. Its table names `gta4l` and `gta4lwifi` explicitly as
**not loaded**, and calls `a702_sqe.fw`/`a702_zap.mdt` the SM6115 GMU wrapper
(`sm6115.dtsi:1811`) `[S, via prior]`. `Galaxy_Note_10/gpu.md` already tabulates
this exact 7-file set for both Tab A7 variants [F, via prior].

So the device carries:
- **0 `a610_*` files** — no ZAP for its own Adreno 610 GPU [F];
- four a620/a630/a650/a702 rows that prior art marks as co-resident leftovers
  or wrappers rather than the live a610 set [F]/[I, via prior].

I do **not** claim any of these seven files is executed on this device. I also
do **not** claim the absence of a610 firmware on the hardware — it may live in
a partition the census does not enumerate. The finding is about this census
slice.

## 3. `db_type` labels are not container claims

`a650_gmu.bin` is labelled `AUDIO`, `a650_sqe.fw` `AUDIO`, `a702_sqe.fw`
`UNKNOWN`, and only `a630_sqe.fw` `GPU` [F]. `boot-family-spec.md` §7 quantifies
systematic `db_type` defects elsewhere; here I simply report the labels as
corpus classifications and take all format assignments from `gpu-bdwlan.md`
`[F, via prior]`. No byte-level check was run.

## 4. Verdict table

| question | answer | class |
|---|---|---|
| rows / bytes | 7 / 146,260 B | [F] |
| share of device bytes | 0.0435% | [F] |
| distinct md5 | 7 of 7 | [F] |
| `a610_*` files | **0** | [F] |
| files marked not-loaded in prior art | 4 (a620_zap, a650_gmu, a650_sqe, a650_zap) | [S, via prior] |
| `a702_*` wrapper | 2 files | [S, via prior] |
| container internals | `[N]` — no payload read | [N] |
| live GPU firmware on device | `[U]` — not established here | [U] |

## 5. Honest negatives

1. No payload read — no ZAP phdr, GMU block chain or SQE version word verified.
2. No claim about which files the GPU driver loads; prior art says a650 is not
   loaded here, and I do not extend that to a620/a630/a702 beyond quoting the
   wrapper identification.
3. No claim that a610 firmware is absent from the hardware — only from this
   census slice.
4. The blank inventory `soc` means the SM6115 binding is inherited, not
   independently verified this session.
5. No third-party analysis found; all content-level hits for
   `"gta4lwifi" "a650_gmu.bin"` were inside this repo.

## 6. Rule 1 pass

| file | before | after |
|---|---|---|
| `gpu.md` | absent | created |
| `research/laptop/qualcomm-adreno-a650-fleet.md` §4 | owns carrying-vs-loading | unchanged (cited) |
| `Galaxy_Note_10/gpu.md` | tabulates 7-file set | unchanged (cited) |
| `research/fleet/gpu-bdwlan.md`, `other-gpu-compute.md` | own grammars | unchanged |
| `docs/REPO-STATE-MAP.md` | no tab-A7-Wifi row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
the a650 note's correction (9 live, not 8) is confirmed and applied, not repeated.

## 7. Reproduce

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Galaxy_Tab_A7_Wifi']
g=[r for r in d if r['blob_family']=='gpu']
t=sum(int(r['size_bytes']) for r in d)
print('device rows',len(d),'bytes',t)
print('gpu rows',len(g),'bytes',sum(int(r['size_bytes']) for r in g),'pct %.4f'%(100*sum(int(r['size_bytes']) for r in g)/t))
print('types',dict(Counter(r['db_type'] for r in g)))
print('paths',dict(Counter(r['db_path'].replace('samsung/gta4lwifi/','') for r in g)))
print('distinct md5',len({r['md5_db'] for r in g}))
for r in sorted(g,key=lambda r:r['filename']):
    sh=sorted({x['device'] for x in rows if x['md5_db']==r['md5_db']})
    print(' ',r['filename'],r['size_bytes'],r['db_type'],r['md5_db'][:10],'share',len(sh))
print('a610 files',[r['filename'] for r in d if 'a610' in r['filename']])
inv=[x for x in csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv')) if x['model']=='Galaxy_Tab_A7_Wifi'][0]
print('inventory soc',repr(inv['soc']))
print('CSV rows',len(rows))"
```

## Sources

| claim | source | access |
|---|---|---|
| 7 gpu rows, sizes, types, md5s, shares, zero a610 files | `coverage-matrix.csv` | 2026-11-30 |
| Device census total, blank `soc` | `device-inventory.csv` | 2026-11-30 |
| ZAP/SQE/GMU grammars | `research/fleet/gpu-bdwlan.md`, `other-gpu-compute.md` | 2026-11-30 |
| SM6115/Adreno 610 binding, a650 not loaded, a702 wrapper, 9-of-14 correction | `research/laptop/qualcomm-adreno-a650-fleet.md` §4 | 2026-11-30 |
| Exact 7-file set for both Tab A7 variants | `Galaxy_Note_10/gpu.md` | 2026-11-30 |
