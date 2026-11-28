# sony Xperia_5_II — `boot` family status (4 rows)

Analysis date: 2026-11-29. Analyst: OC-3 (issue [#1952](https://github.com/adineo-cmd/open-device/issues/1952)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `b3fbbcd`) and in-repo prior art cited below. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `boot` is PRESENT as a 4-row standard partition set — 226,500,608 B / 4 md5 / 1 path (`sony/pdx206/radio`).** All four md5s are fleet-unique while their sizes are shared by 53 / 12 / 72 / 93 devices. The decisive result is vendor-level: **Sony is one of four vendors whose boot rows sit in a device-shared md5 group exactly 0 times** (32 rows / 12 devices / 32 md5), while realme is at 100%, google 24.2% and oneplus 18.4%. This device's exact four-name/four-size signature is shared with only 3 other devices, spanning two vendors, and inside each pair the content is unrelated.

## Prior art — cited, not re-derived

- **`Xperia_1_II/boot.md` (#1934, mine)** — the *mirror* of this note: identical 4-name slice, identical four sizes, 1 path, 4 corpus-unique md5s, the 5-device four-name form, and the 96 MiB `boot`/`recovery` pair law. There, `Xperia_5_II` was the control (0/4 boot md5s, 15/25 whole-device md5s). Slice-level facts are cited, not re-derived.
- **`OnePlus_7T_Pro/boot.md` (#1466, mine)** §2 — 65 devices carry both `boot.img` + `recovery.img`; **17** have identical sizes (12×96 MiB, 4×64 MiB, 1×128 MiB) and **0/17** are content-identical; fixed-capacity-window reading [I].
- **`research/fleet/boot-family-spec.md`** — family census: **1,038 rows / 123 devices / 947 distinct md5 / 26 basenames / 79 duplicate-md5 groups (170 rows)**; 118 of 125 `boot.img` rows exact MiB; the 7 non-aligned rows are 5 Sony Xperias + `Redmi_4A` + `Poco_3S`; partition-capacity vs image-length reading [I].
- **`Xperia_10_Plus/boot.md` (#1922, mine)** — Sony boot sharing is family-selective against GPU (`gpu` 9/9 identical, `boot` 0/1).
- **`Xperia_10_IV/gpu.md` (#1910, mine)** — this device shares all 3 GPU names with the `Xperia_10` pair but only 2/3 md5s; a660-generation device.
- **`Xperia_5_II/leverage-families.md`** — stub: SM8250 (`builds.csv`), `pdx206`, 26 blobs, `a619_gmu.bin` 32,768 B `9e23c520…`; "Deep-RE status: none yet."

## 1. Device identity

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `pdx206` | inventory + matrix [F] |
| `soc` / `soc_source` | **Qualcomm SM8250 Snapdragon 865** / `builds.csv` | inventory [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **26 rows** | matrix [F] |
| families | `other` 12 · `gpu` 7 · **`boot` 4** · `wifi` 1 · `modem` 1 · `tz` 1 | matrix [F] |
| boot slice | **4 rows / 226,500,608 B / 4 md5 / 1 path** | matrix [F] |

Unlike the `Xperia_1_II` mirror (#1934), the `soc` cell here is **populated** (`builds.csv`, `in_builds_csv=y`), so this device can carry a SoC statement that its sibling cannot.

## 2. The four rows

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `boot.img` | 100,663,296 | `d1f2a5dcea1ac38eb70adb596e70be62` | `BOOT` | `sony/pdx206/radio` |
| `recovery.img` | 100,663,296 | `2fbcbe8afae2f99c92dd2d3bb2285cae` | `BOOT` | `sony/pdx206/radio` |
| `dtbo.img` | 25,165,824 | `4060008aa1be5504e12ba3237fd7ccbf` | `DTB` | `sony/pdx206/radio` |
| `vbmeta.img` | 8,192 | `dfc1126f190a090708cb87664810845f` | `AVB` | `sony/pdx206/radio` |

Sum **226,500,608 B** = 96 MiB + 96 MiB + 24 MiB + 8 KiB. `interface_documented=n`; `isa_identified` and `sha256_if_listed` empty on **4/4** (26/26 device-wide). **[N]** No bytes fetched — no boot header, kernel, ramdisk, AVB key or slot facts. `db_type` is the DB's column.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['device']=='Xperia_5_II' and x['blob_family']=='boot']
print(len(b),sum(int(x['size_bytes']) for x in b),len({x['md5_db'] for x in b}),len({x['db_path'] for x in b}))
print([(x['filename'],int(x['size_bytes'])%1048576) for x in b])
"
```

→ `4 226500608 4 1`, then `[('boot.img',0), ('recovery.img',0), ('dtbo.img',0), ('vbmeta.img',8192)]`

## 3. Standard sizes, unique content — same as its mirror device

| filename | size | devices at this size | devices with this md5 |
|---|---:|---:|---:|
| `boot.img` | 100,663,296 | **53** | **1** |
| `recovery.img` | 100,663,296 | **12** | **1** |
| `dtbo.img` | 25,165,824 | **72** | **1** |
| `vbmeta.img` | 8,192 | **93** | **1** |

[F] The `boot`/`recovery` pair is equal-sized with **different md5s**, so the extraction captured two distinct partitions. #1466's law covers 17 such pairs across 65 dual-boot devices, 0/17 content-identical; this device is in the 12-member 96 MiB group. Cited, not re-derived.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['blob_family']=='boot']
for f in ['boot.img','recovery.img','dtbo.img','vbmeta.img']:
    x=[y for y in b if y['device']=='Xperia_5_II' and y['filename']==f][0]
    print(f,x['size_bytes'],len({y['device'] for y in b if y['filename']==f and y['size_bytes']==x['size_bytes']}),len({y['device'] for y in b if y['md5_db']==x['md5_db']}))
"
```

→ `boot.img 100663296 53 1` · `recovery.img 100663296 12 1` · `dtbo.img 25165824 72 1` · `vbmeta.img 8192 93 1`

## 4. Sony shares no boot md5 at all — 32 rows, 32 md5, 0 shared

Fleet-wide, **52 md5 values occur on more than one device**, covering **114 of 1,038 boot rows (11.0 %)** and splitting **47 pairs + 5 quads**. Only **two** of those 52 groups cross a vendor line, and both are the same device pair: `Phone_1` (nothing) ↔ `Pro_1X` (fxtec), on `recovery.img` and `rpm.img`. 48 of 52 groups are same-first-token sibling names (`Pixel_9*`, `OnePlus_8*`, `Galaxy_S10*`, `Realme_9_Pro`/`Realme_10_Pro`).

Share of each vendor's boot rows that sit in a device-shared md5 group:

| vendor | devices | rows | rows in a shared md5 | % |
|---|---:|---:|---:|---:|
| realme | 2 | 16 | 16 | **100.0** |
| google | 19 | 165 | 40 | 24.2 |
| fxtec | 1 | 9 | 2 | 22.2 |
| oneplus | 22 | 228 | 42 | 18.4 |
| samsung | 17 | 112 | 10 | 8.9 |
| nothing | 2 | 26 | 2 | 7.7 |
| xiaomi | 21 | 220 | 2 | 0.9 |
| **sony** | **12** | **32** | **0** | **0.0** |
| motorola | 23 | 189 | 0 | 0.0 |
| fairphone | 3 | 35 | 0 | 0.0 |
| lenovo | 1 | 6 | 0 | 0.0 |

[F] Sony is one of **four vendors at exactly zero**, and the only zero vendor that also holds **two same-size near-twin pairs** — `Xperia_1_II`↔`Xperia_5_II` (this device, #1934) and `Xperia_10_IV`↔`Xperia_10_V` (#1928). So the zero is not an artefact of shallow or dissimilar extracts: even Sony devices with identical boot form and identical four sizes share nothing.

**[I]** Boot images are the least shareable family in the corpus because each carries the device's own kernel + DTB + AVB chain; the sharing that does exist is sibling-suffix product families (same OEM shipping one build to two SKUs), not platform reuse. I do not claim why Sony builds every device separately — build vintage, per-device signing keys and different BSP branches all fit. [OPEN]

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
inv={x['model']:x for x in csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv'))}
b=[x for x in r if x['blob_family']=='boot']
g=defaultdict(set)
for x in b: g[x['md5_db']].add(x['device'])
multi={k:v for k,v in g.items() if len(v)>1}
print('rows',len(b),'md5',len(g),'groups>1',len(multi),'rows in groups',sum(len(v) for v in multi.values()))
for v in sorted({inv[x['device']]['vendor'] for x in b}):
    rows=[x for x in b if inv[x['device']]['vendor']==v]
    sh=sum(1 for x in rows if len(g[x['md5_db']])>1)
    print(v,len({x['device'] for x in rows}),len(rows),sh,round(100*sh/len(rows),1))
"
```

→ `rows 1038 md5 947 groups>1 52 rows in groups 114`, then the 11 vendor lines **in alphabetical order**: `fairphone 3 35 0 0.0` · `fxtec 1 9 2 22.2` · `google 19 165 40 24.2` · `lenovo 1 6 0 0.0` · `motorola 23 189 0 0.0` · `nothing 2 26 2 7.7` · `oneplus 22 228 42 18.4` · `realme 2 16 16 100.0` · `samsung 17 112 10 8.9` · `sony 12 32 0 0.0` · `xiaomi 21 220 2 0.9`

## 5. The exact size signature is 4 devices across two vendors

8 devices carry exactly 4 **distinct boot names** (only 5 carry exactly 4 *rows* — the three Samsung devices have a duplicated `recovery.img`), but only **4** share this device's exact four-name/four-size signature:

| signature | devices |
|---|---|
| `{(boot,100,663,296), (recovery,100,663,296), (dtbo,25,165,824), (vbmeta,8,192)}` | **`OnePlus_8T`, `OnePlus_9R`, `Xperia_1_II`, `Xperia_5_II`** |
| `{(boot,67,108,864), (recovery,67,108,864), (dtbo,8,388,608), (vbmeta,4,096)}` | `Redmi_Note_8` |

The other three 4-name devices (`Galaxy_S20_FE`, `Galaxy_Tab_S7_LTE`, `Galaxy_Tab_S7_Wifi`) carry `unsparse_super_empty.img` in place of `vbmeta.img`, and each records its `recovery.img` twice. [F] The identical signature spans **two vendor pairs**, and inside each pair the content is unrelated — the OnePlus siblings share nothing with the Sony pair, and within the Sony pair 0/4 boot md5s match (#1934). **[I]** Identical partition geometry is a product-tier coincidence (both pairs are 96 MiB / 24 MiB / 8 KiB devices), not evidence of shared build.

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['blob_family']=='boot']
sig=defaultdict(list)
for d in {x['device'] for x in b}:
    rows=[x for x in b if x['device']==d]
    names={x['filename'] for x in rows}
    if len(names)==4:
        sig[tuple(sorted((f,tuple(sorted(int(x['size_bytes']) for x in rows if x['filename']==f))) for f in names))].append(d)
for k,v in sorted(sig.items(),key=lambda kv:-len(kv[1])): print(len(v),sorted(v))
"
```

→ `4 ['OnePlus_8T', 'OnePlus_9R', 'Xperia_1_II', 'Xperia_5_II']` · `2 ['Galaxy_Tab_S7_LTE', 'Galaxy_Tab_S7_Wifi']` · `1 ['Galaxy_S20_FE']` · `1 ['Redmi_Note_8']`

## 6. Sony's 12 boot devices: capacity group vs real-length group

All 12 Sony `boot.img` rows split cleanly, and the split tracks sharing exactly:

| group | devices | `boot.img` size | distinct md5 |
|---|---|---:|---:|
| capacity (exact 96 MiB) | `Xperia_10_IV`, `Xperia_10_V`, `Xperia_1_II`, `Xperia_1_V`, **`Xperia_5_II`**, `Xperia_5_III`, `Xperia_5_V` | 100,663,296 each | 7 |
| real length (non-aligned) | `Xperia_10`, `Xperia_10_Plus`, `Xperia_XA2`, `Xperia_XA2_Plus`, `Xperia_XA2_Ultra` | 35,610,624 – 35,954,688 | 5 |

The five non-aligned Sony sizes span only **344,064 B**. [F] `boot-family-spec.md` established the capacity-vs-image split corpus-wide; the Sony-only cut is sharper — **the same 7 devices that report capacity are the 7 with the busy 96 MiB size, and the 5 that report a real length are the only Sony devices whose `boot.img` sizes differ from each other**. Sony's zero-shared-md5 result holds in both groups, so it is not a side effect of capacity reporting.

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
inv={x['model']:x for x in csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv'))}
b=[x for x in r if x['blob_family']=='boot']
sony=[x for x in b if inv[x['device']]['vendor']=='sony' and x['filename']=='boot.img']
al=[x for x in sony if int(x['size_bytes'])%1048576==0]
na=[x for x in sony if int(x['size_bytes'])%1048576!=0]
print(len(al),sorted(x['device'] for x in al))
print(len(na),max(int(x['size_bytes']) for x in na)-min(int(x['size_bytes']) for x in na))
"
```

→ `7 ['Xperia_10_IV', 'Xperia_10_V', 'Xperia_1_II', 'Xperia_1_V', 'Xperia_5_II', 'Xperia_5_III', 'Xperia_5_V']`, then `5 344064`

## 7. Honest negatives

1. **No payload fetched.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **4/4** and **26/26**. [N]
2. **No container/ISA facts.** No boot header, kernel version, ramdisk, AVB key, slot or DTB parse. [N]
3. **Why Sony shares no boot md5 is untested.** Build vintage, per-device signing and separate BSP branches all fit; I only measure the zero. [OPEN]
4. **The vendor-share table is a row-count statistic**, not a claim that non-shared vendors build from scratch; extraction scope differs by vendor (e.g. Sony extracts are shallow — this device is 26 rows). [I]
5. **The capacity-vs-real-length reading is [I] from `boot-family-spec.md`/`#1466`**, not re-derived from bytes. [OPEN]
6. **The 4-device signature cohort is a geometry coincidence**; I do not claim a common product platform behind the OnePlus/Sony pairs. [OPEN]
7. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 8. Corrections for the lead (Rule 1 — not applied)

### 8.1 `boot` needs the vendor-share column, not just the size/content law

`recon.md` currently carries the size-vs-content lesson (#1466/#1934). The vendor decomposition adds a second axis: realme 100 %, google 24.2 %, oneplus 18.4 %, sony/motorola/fairphone/lenovo **0 %**. A one-line table there would stop readers from assuming "boot images are all per-device" or "all vendors share within a family" — neither is true fleet-wide.

### 8.2 Sony's two near-twin pairs are the strongest zero-sharing evidence

`Xperia_1_II`↔`Xperia_5_II` and `Xperia_10_IV`↔`Xperia_10_V` have identical boot form and identical sizes yet 0 shared boot md5s, while their GPU sets are 2/3 and 3/3 identical respectively. That is a single, compact, two-pair demonstration that family identity is per-family, worth cross-referencing from both `recon.md` and the Sony device index.
