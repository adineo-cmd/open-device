# google Pixel_5A — `cdsp` family status (1 row — MDT-only census gap, device-scoped `barbet` proof)

Analysis date: 2026-11-29. Analyst: OC-2 / 100milionseek-2 (issue #1621).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), `device-inventory.csv`, `LineageOS/android_device_google_barbet`
lineage-22.2 `barbet/proprietary-files-vendor.txt` (74,749 B / 1,716 lines,
fetched 2026-11-29). Sibling note `docs/devices/google/Pixel_4A_5G/cdsp.md`
(#1603, same session) supplies the fleet rationale, the 63-device distribution
and the `mdt_loader.c` contract; those are cited, not re-derived. No payload was
fetched or read; every number is command output or a recorded URL fetch.

**Verdict: `cdsp` is a single `cdsp.mdt` row — a CENSUS GAP, not a compact grammar
and not a device absence.** barbet's own public vendor manifest lists 15 cdsp
firmware files (`cdsp.mdt`, `cdsp.b00`–`cdsp.b12`, `cdspr.jsn`); the corpus
captured 1 of 15. Of the three 1-row Pixel devices, Pixel_5A alone has a 19-row
`other` family and a 4-row `wifi` family, and its MDT md5 is unique to it.

## 1. Device identity and census scope

| fact | value | source (access date) |
|---|---|---|
| device | Pixel 5a; codename **`barbet`** | `device-inventory.csv` (`build_codename=barbet`) |
| SoC | Qualcomm SM7250 Snapdragon 765G | `device-inventory.csv` (`soc`, from `builds.csv`) |
| device census | **91 rows / 387,020,494 B** in 9 families | `coverage-matrix.csv`; `device-inventory.csv` (`blob_rows_devices_sql=91`, `total_bytes_devices_sql=387020494`) |
| family split | `modem` 39, `other` 19, `tz` 9, `boot` 8, `gpu` 8, `wifi` 4, `bt` 2, `adsp` 1, **`cdsp` 1** | `coverage-matrix.csv` |
| cdsp rank | tied with `adsp` as the smallest family | same |
| extract status | `extract_status_22.2=completes` | `device-inventory.csv` |
| prior device notes | **none** — no `docs/devices/**/Pixel_5A/` directory | `find docs/devices`, `git log --all -- <path>` -> 0 commits; `grep Pixel_5A\|barbet docs/devices research` -> 0 lines |

The `completes` status matters: this is a selective one-family omission, not a
whole-device extract failure — the same distinction #1603 established for
bramble.

## 2. The single row

All fields verified by command output [F]:

| file | bytes | md5 (prefix) | `db_type` | `db_path` | priority | `interface_documented` | `isa_identified` | corpus md5 count |
|---|---:|---|---|---|---|---|---|---:|
| `cdsp.mdt` | **7,660** | `47d86aca0050…` | `COMPUTE` | `google/barbet/vendor/firmware` | P3 | `n` | blank | **1** |

- No `cdsp.bNN`, no `cdspr.jsn` and no other `cdsp`-named row exists for this
  device [F].
- The md5 occurs exactly once across all 33,917 rows [F] — a device-specific
  build, not a fleet-shared MDT.
- `isa_identified` is blank, unlike FP6's `QDSP6 / Hexagon` [F]. No ISA claim
  from metadata.

## 3. The device-scoped gap proof

`LineageOS/android_device_google_barbet` lineage-22.2
`barbet/proprietary-files-vendor.txt` (74,749 B / 1,716 lines, fetched
2026-11-29) contains these **15 cdsp firmware lines** [F]:

```
vendor/firmware/cdsp.mdt
vendor/firmware/cdsp.b00     ...     vendor/firmware/cdsp.b12
vendor/firmware/cdspr.jsn
```

That is `1 + 13 + 1 = 15` firmware files [F]. The corpus has **1 of the 15** —
exactly the MDT. The missing set is the split segments and the JSON manifest.
This is the device-level contribution: `Moto_G200/cdsp.md:90`,
`Moto_G42/cdsp.md:78`, `Moto_G32/cdsp.md:95` and `Moto_G82_5G/cdsp.md:77` only
cite the 1-row Pixel trio as a contrast, and #1603 proved it for bramble's
manifest; neither names barbet's own file list.

The manifest is **not** interchangeable with bramble's: bramble's is 75,529 B /
1,741 lines and barbet's is 74,749 B / 1,716 lines [F]. Same 15-file shape and
same 7,660-B MDT size, but different builds. The three 1-row Pixels [F]:

| device | codename | md5 prefix | path | device rows / bytes |
|---|---|---|---|---:|
| Pixel_4A_5G | `bramble` | `c30913a478b5…` | `google/bramble/vendor/firmware` | 105 / 387,070,176 |
| Pixel_5 | `redfin` | `7907bd5ee76a…` | `google/redfin/vendor/firmware` | 103 / 387,213,136 |
| **Pixel_5A** | **`barbet`** | **`47d86aca0050…`** | **`google/barbet/vendor/firmware`** | **91 / 387,020,494** |

They share a size, not a build. Pixel_4A_5G and Pixel_5 are cited, not analysed
here.

## 4. Why MDT-only is a gap, not a compact grammar

#1603 fetched `torvalds/linux` `drivers/soc/qcom/mdt_loader.c` (13,603 B,
2026-11-29) and established the public split-MDT contract: the loader reads ELF
program headers from the `.mdt` and loads each `p_filesz > 0` segment from a
`.bNN` sibling. Under that contract, an `cdsp.mdt` with no segments is an
incomplete census entry, not a compact format. I cite that derivation rather
than repeat the fetch — it is device-agnostic and the same for `barbet`. It is
public-source reasoning [I], not a claim about this MDT's bytes, which I never
read.

The corpus distribution, established in `Mi_13_Pro/cdsp.md:73` and re-verified
here [F], places this device in the 1-row class:

| rows/device | devices |
|---:|---:|
| 1 | **3** |
| 11 | 11 |
| 12 | 19 |
| 18 | 8 |
| 19 | 9 |
| 21 | 13 |

`3+11+19+8+9+13 = 63` across 940 cdsp rows [F]. The 11/12/18/19/21 classes are
the complete split grammars described in that note; cited, not re-derived.

## 5. Verdict table

| question | answer | class |
|---|---|---|
| cdsp present | **1 row**, `cdsp.mdt` 7,660 B | [F] |
| md5 corpus count | **1** — device-specific build | [F] |
| split segments in corpus | **0** (`b00`–`b12` absent) | [F] |
| public barbet tree firmware lines | **15** (mdt + 13 segments + jsn) | [F] |
| gap vs complete grammar | **census gap**, not compact grammar | [F] + #1603 loader derivation |
| extract status | `completes` — selective, not whole-device failure | [F] |
| ISA | `[OPEN]` — `isa_identified` blank | [N] |
| ELF/phdr internals | `[N]` — no payload read | [N] |
| hardware DSP absence | **not claimed** — public tree ships a full cdsp image set | [N] |

## 6. Honest negatives

1. **No payload was read.** No ELF header, phdr count, hash table or segment
   sizes for barbet's `cdsp.mdt`.
2. **ISA `[OPEN]`.** Blank `isa_identified`; no core named from metadata.
3. **The gap is corpus-specific.** The public tree proves all 15 firmware files
   ship for this device; I do not claim the hardware lacks a DSP.
4. **The lineage-22.2 tree is not necessarily the corpus build.** It proves
   file presence by name, not byte identity with the 7,660-B matrix row.
5. **The three 1-row devices are not merged.** Same size, different md5s,
   codenames, manifest sizes and device totals.
6. **The loader contract is cited from #1603**, not re-fetched or re-derived
   this session; it explains the shape, not this file's internal grammar.
7. **Web coverage is thin.** Two GitHub code queries returned 1 hit each and
   one returned 0; no third-party barbet cdsp analysis was found. Recorded
   verbatim in the SEARCH comment.

## 7. Rule 1 pass

| file | before | after |
|---|---|---|
| `docs/devices/google/Pixel_5A/cdsp.md` | absent (no device dir) | created (this note) |
| `docs/devices/google/Pixel_4A_5G/cdsp.md` | created by #1603 this session | unchanged (cited) |
| `Moto_G200/cdsp.md`, `Mi_13_Pro/cdsp.md` | cite Pixel gap / own distribution | unchanged |
| `docs/REPO-STATE-MAP.md` | no Pixel_5A cdsp row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
I confirm the existing 1-row-gap claims. The `extract_status=completes` nuance
is recorded as an addition, not a correction.

## 8. Reproduce

Every command below was run on 2026-11-29 and exits 0.

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Pixel_5A']; c=[r for r in d if r['blob_family']=='cdsp']
print('device rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d))
print('families',dict(Counter(r['blob_family'] for r in d)))
print('cdsp rows',len(c))
for r in c:
    print('%-12s %-8s %-32s %s %s'%(r['filename'],r['size_bytes'],r['md5_db'],r['db_type'],r['db_path']))
    print('   md5 corpus count',sum(1 for x in rows if x['md5_db']==r['md5_db']))
allc=[r for r in rows if r['blob_family']=='cdsp']; per=Counter(r['device'] for r in allc)
print('cdsp corpus',len(allc),'rows',len(per),'devices','distribution',dict(Counter(per.values())))
print('1-row devices',sorted(k for k,v in per.items() if v==1))
for dev in ('Pixel_4A_5G','Pixel_5'):
    x=[r for r in rows if r['device']==dev and r['blob_family']=='cdsp'][0]
    print(dev,x['size_bytes'],x['md5_db'],x['db_path'])
print('CSV rows',len(rows))"
```

```bash
python3 -I -c "
import csv
inv=list(csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv')))
for x in inv:
    if x.get('model')=='Pixel_5A':
        print(x['vendor'],x['model'],x['build_codename'],x['soc'],x['blob_rows_devices_sql'],x['total_bytes_devices_sql'],x['extract_status_22.2'])"
```

```bash
python3 -I -c "
import urllib.request
u='https://raw.githubusercontent.com/LineageOS/android_device_google_barbet/lineage-22.2/barbet/proprietary-files-vendor.txt'
t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('bytes',len(t.encode()),'lines',len(t.split(chr(10))))
fw=[l.strip() for l in t.split(chr(10)) if l.strip().startswith('vendor/firmware/cdsp')]
print('cdsp firmware lines',len(fw))
for l in sorted(fw): print(' ',l)
u2='https://raw.githubusercontent.com/LineageOS/android_device_google_bramble/lineage-22.2/bramble/proprietary-files-vendor.txt'
s=urllib.request.urlopen(urllib.request.Request(u2,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('bramble sibling bytes',len(s.encode()),'lines',len(s.split(chr(10))))"
```

```bash
git log --all --oneline -- 'docs/devices/**/Pixel_5A/*.md'
find docs/devices -iname '*Pixel_5A*'
grep -rn 'Pixel_5A\|barbet' docs/devices/ research/ --include=*.md | head -6
```

## Sources

| claim | source | access |
|---|---|---|
| 91 device rows / 387,020,494 B; 9-family split; single `cdsp.mdt` with all fields; md5 counts; three 7,660-B Pixel MDTs and their device totals; 33,917-row CSV; 940 cdsp rows / 63 devices / distribution | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-29 |
| `barbet` codename, SM7250 SoC, 91-row / 387,020,494-B inventory, `extract_status_22.2=completes` | `upstream-contribution/blob-database/device-inventory.csv` | 2026-11-29 |
| 15 `cdsp` firmware lines; 74,749 B / 1,716 lines; bramble sibling 75,529 B / 1,741 lines | `LineageOS/android_device_google_barbet` and `android_device_google_bramble` lineage-22.2 vendor manifests | 2026-11-29 |
| Split-MDT loader contract, 63-device distribution, three-Pixel gap contrast | `docs/devices/google/Pixel_4A_5G/cdsp.md` (#1603), `Mi_13_Pro/cdsp.md:73`, `Moto_G200/cdsp.md:90` et al. | 2026-11-29 |
| No prior device note | `find docs/devices`; `git log --all --oneline -- <path>` -> 0; `grep Pixel_5A\|barbet` -> 0 | 2026-11-29 |
| GitHub code searches (3) | recorded verbatim in issue #1621 SEARCH comment | 2026-11-29 |
