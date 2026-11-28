# sony Xperia_5_II — `tz` family status (1 row)

Analysis date: 2026-11-29. Analyst: OC-3 (issue [#1958](https://github.com/adineo-cmd/open-device/issues/1958)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `852c45b`) and in-repo prior art cited below. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `tz` is PRESENT but minimal — 1 row / 7,720 B / 1 md5, `tzhdcp.mdt`, a standalone ELF64 MDT.** The family-level result is the real finding: the 4,264-row `tz` family partitions into **three mutually exclusive device classes with zero overlap** — Qualcomm chain (63 devices, 99.25 % of rows), Pixel `gsa` (16 devices, 0.56 %), Sony standalone MDT (8 devices, **0.19 %**) — and this device is in the smallest class, which is also the only class where **every member holds exactly one `tz` row and one filename**. On this device, unlike its `Xperia_1_II`/`Xperia_10_Plus` siblings, the family count understates nothing: all six of its `tz*` files exist, five filed `other`.

## Prior art — cited, not re-derived

- **`Xperia_1_II/tz.md` (#1940, mine)** — the mirror note and the closest prior art: the 6-TA `tz*` set (all exactly 7,720 B, 6 distinct md5s), the 41-row / 8-device / 18-md5 / 3-size union, the **2×6 + 5×5 + 1×4** TA-count split, `tzsecuredata.mdt` on 3 devices, and **this device as the control — 5/6 TAs byte-identical, only `tzsecuredata` differs (`0f8fdcf2…` vs `01dbc207…`), 15/25 whole-device md5s**.
- **`Xperia_10_Plus/tz.md` (#1922, mine)** §3 — the 5-TA set on 8 Sony devices, 3 md5 classes, pairwise identity over the set.
- **`Xperia_10/tz.md` (#1904, mine)** §3 — `tzhdcp.mdt` 8 rows / 8 devices / 3 md5 / 3 sizes.
- **`Poco_12C/tz.md` (#1778, mine)** §10 — the `tz` substring trap: 8 fleet filenames start with `tz`, only 2 are in the `tz` family; the family has 171 names.
- **`Pixel_7_Pro/tz.md`**, **`Google-Tensor-GS201-gpu.md:651,688-703`** — the Pixel `tz` family holds **one file, `gsa.img`**, which is not a TrustZone image.
- **`research/qualcomm/docs/trustzone-census.md:80-115`** — payload-backed TA identities (`soter64`, `smplap64`, `featenabler`, `keymaster`) and the chain's QTEE build strings.
- **`Xperia_5_II/boot.md` (#1952, mine)** — device identity (26 rows, `pdx206`, SM8250 from `builds.csv`) and the Sony zero-boot-sharing result.

## 1. Device identity and the row

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `pdx206` | inventory + matrix [F] |
| `soc` / `soc_source` | **Qualcomm SM8250 Snapdragon 865** / `builds.csv` | inventory [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **26 rows** | matrix [F] |
| families | `other` 12 · `gpu` 7 · `boot` 4 · `wifi` 1 · `modem` 1 · **`tz` 1** | matrix [F] |
| tz slice | **1 row / 7,720 B / 1 md5 / 1 path** | matrix [F] |

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `tzhdcp.mdt` | 7,720 | `1f2989d6885635137e01fcee2c400919` | `ELF64` | `sony/pdx206/vendor/firmware` |

`interface_documented=n`; `isa_identified` and `sha256_if_listed` empty on **1/1** (26/26 device-wide). **[N]** No bytes fetched — no MDT hash-segment decode, no TA role proof, no ISA claim. `ELF64` is the DB's column.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
t=[x for x in r if x['device']=='Xperia_5_II' and x['blob_family']=='tz']
print(len(t),sum(int(x['size_bytes']) for x in t),len({x['md5_db'] for x in t}),len({x['db_path'] for x in t}))
print([(x['filename'],x['size_bytes'],x['db_type']) for x in t])
"
```

→ `1 7720 1 1`, then `[('tzhdcp.mdt', '7720', 'ELF64')]`

## 2. The `tz` family is three device classes with zero overlap

4,264 rows / 665,173,154 B / 171 filenames / 1,826 md5 / 87 devices. Every one of the 87 devices falls into exactly **one** class, identified by a single filename, and **no device carries files from two classes** (chain∩sony 0, chain∩gsa 0, sony∩gsa 0):

| class | devices | rows | row % | bytes | byte % | names | identifying file |
|---|---:|---:|---:|---:|---:|---:|---|
| **Qualcomm chain** | **63** | 4,232 | **99.25** | 659,085,050 | **99.08** | 168 | `tz.img` (63/63) |
| **Pixel `gsa`** | 16 | 24 | 0.56 | 6,029,312 | 0.91 | 2 | `gsa.img` (16/16) |
| **Sony standalone MDT** | **8** | **8** | **0.19** | 58,792 | **0.01** | **1** | `tzhdcp.mdt` (8/8) |

[F] The Sony class is the smallest by every measure — 8 devices, 8 rows, one filename, 58,792 B (0.01 % of family bytes) — and the **only** class where every member holds exactly one `tz` row and one filename. The chain class ranges 5–113 names per device (11 devices at the 5-file core `{tz, hyp, keymaster, devcfg, uefisecapp}`); the `gsa` class is 1 or 2 (`gsa.img` alone on 8 devices, plus `gsa_bl1.img` on 8).

This device therefore contributes **one row to 0.19 % of the family**, and it is the only Sony class member whose `soc` is populated.

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
t=[x for x in r if x['blob_family']=='tz']
tot=sum(int(x['size_bytes']) for x in t)
dev=defaultdict(set)
for x in t: dev[x['device']].add(x['filename'])
cls={d:('chain' if 'tz.img' in s else ('sony' if 'tzhdcp.mdt' in s else 'gsa')) for d,s in dev.items()}
for k in ('chain','sony','gsa'):
    ds={d for d in cls if cls[d]==k}
    rows=[x for x in t if x['device'] in ds]
    b=sum(int(x['size_bytes']) for x in rows)
    print(k,len(ds),len(rows),round(100*len(rows)/len(t),2),b,round(100*b/tot,2),len({x['filename'] for x in rows}))
"
```

→ `chain 63 4232 99.25 659085050 99.08 168` · `sony 8 8 0.19 58792 0.01 1` · `gsa 16 24 0.56 6029312 0.91 2`

## 3. Here the family count understates nothing — the opposite of its siblings

`tzhdcp.mdt` is the only `tz`-family filename on any Sony device, held exactly once by each of the 8. This device carries **6 `tz*` files, all exactly 7,720 B with 6 distinct md5s** (#1940), but only `tzhdcp.mdt` is filed `tz`; the other five (`tzsecuredata`, `tzsuntory`, `tztpm`, `tzwidevine`, `tzwvcpybuf`) are filed `other`. So the 1-row count is a **filing boundary**, not a missing extraction.

That makes this note the complement of its two siblings: `Xperia_10_Plus`'s single `tz` row understated 5 TZ-named files (#1922) and `Xperia_1_II`'s understated 6 (#1940) — the same 1-row `tz` count, three different amounts of hidden content, all on Sony devices. [F] This is the sharpest form of #1778's substring trap: the family boundary inside the `tz*` namespace is drawn by **one filename** (`tzhdcp.mdt` vs `tz.img` vs `gsa.img`), not by any property of the blobs.

`tzhdcp.mdt` fleet-wide: **8 rows / 8 devices / 3 md5 / 3 sizes** — 7,208 B ×5 (`03426637…`), 7,312 B ×1 (`2c31d4fc…`), 7,720 B ×2 (`1f2989d6…` — this device and `Xperia_1_II`). The widest sharing is at the **smallest** size (5 devices at 7,208 B); this device carries the **narrowest multi-device** build (2 devices). [F]

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
t=[x for x in r if x['blob_family']=='tz' and x['filename']=='tzhdcp.mdt']
print(len(t),len({x['device'] for x in t}),len({x['md5_db'] for x in t}),sorted({int(x['size_bytes']) for x in t}))
for x in sorted(t,key=lambda y:(int(y['size_bytes']),y['device'])): print(x['device'],x['size_bytes'],x['md5_db'][:8])
"
```

→ `8 8 3 [7208, 7312, 7720]`, then the 8 device lines (5×7,208 / 1×7,312 / 2×7,720)

## 4. Sony's zero-`tz` subsets: 4 empty, 4 populated

Of the 16 Sony devices in inventory, **4 have zero matrix rows** (`Xperia_XZ2`, `Xperia_XZ2_Compact`, `Xperia_XZ2_Premium`, `Xperia_XZ3`) and **4 more have rows but no `tz` family** (`Xperia_10_IV` 23 rows, `Xperia_10_V` 20, `Xperia_1_V` 69, `Xperia_5_V` 69). Across all 123 matrix devices, **36 have no `tz` family and none of them carries a `tz*` filename in another family** — absence is internally consistent, not a filing accident. [F]

**[I]** For the four populated non-`tz` Sonys the honest reading is a **census gap, not structural absence**: their extracts are shallow (20–23 rows for the two `Xperia_10` variants) and the `tz*` TAs live in `vendor/firmware`, a directory those same devices do enumerate for `gpu`. I do not resolve which explanation holds, and I make no claim that these devices lack a secure world. [OPEN]

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
inv={x['model']:x for x in csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv'))}
allfam=defaultdict(set)
for x in r: allfam[x['device']].add(x['blob_family'])
notz=[d for d in allfam if 'tz' not in allfam[d]]
haz=[d for d in notz if any(x['filename'].startswith('tz') for x in r if x['device']==d)]
print(len(notz),len(haz))
print(sorted(d for d in notz if inv[d]['vendor']=='sony'))
print(sorted(d for d,i in inv.items() if i['vendor']=='sony' and d not in allfam))
"
```

→ `36 0`, then `['Xperia_10_IV', 'Xperia_10_V', 'Xperia_1_V', 'Xperia_5_V']`, then `['Xperia_XZ2', 'Xperia_XZ2_Compact', 'Xperia_XZ2_Premium', 'Xperia_XZ3']`

## 5. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **1/1** and **26/26**. [N]
2. **No ELF/MDT decode or ISA measurement.** `ELF64` is the DB column; no hash-segment parse, no disassembly. [N]
3. **No TA role assignment.** `hdcp` in the filename is suggestive only; #1904/#1922/#1940 all left roles [OPEN] and I do not advance it. [OPEN]
4. **The three-class taxonomy is a filename-based partition**, not a payload-backed equivalence claim. Two devices in the same class are not thereby running the same TA set. [I]
5. **Whether the four populated non-`tz` Sonys are a census gap or a real absence is unresolved.** [OPEN]
6. **Why Sony ships one standalone MDT where everyone else ships the 5-file chain is unexplained** — different vendor partition layout, extraction scope, or a genuinely different secure-boot packaging all fit; not tested. [OPEN]
7. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 The `tz` family needs a three-class header, not a row count

4,264 rows over 87 devices reads as one uniform family; it is three disjoint classes drawn by three filenames (`tz.img` 63 devices / `gsa.img` 16 / `tzhdcp.mdt` 8), with the Sony class at **0.19 % of rows and 0.01 % of bytes**. Any family-level statistic for `tz` is dominated by the chain class and says almost nothing about Sony. A one-line qualifier in the family index would prevent that misreading.

### 6.2 "One `tz` row" means three different things on three Sony devices

`Xperia_10_Plus` (5 `tz*` files), `Xperia_1_II` (6) and this device (6) all report exactly 1 `tz` row. The count is a filing boundary inside the `tz*` namespace, not an extraction measure. Worth stating once where the `tz` substring trap is documented (#1778 §10), since the trap's practical effect is that identical counts hide different content.
