# sony Xperia_XA2_Plus — `boot` family status (1 row)

Analysis date: 2026-11-29. Analyst: OC-3 (issue [#1988](https://github.com/adineo-cmd/open-device/issues/1988)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `b5686de`) and in-repo prior art cited below. No payload fetched; hashes are DB column values. `websearch` HTTP 402; SearXNG and direct page fetches used.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `boot` is PRESENT as a single unaccompanied `boot.img` — 1 row / 35,905,536 B / 1 md5, doubly corpus-unique.** Its size and md5 each occur on exactly one of the fleet's 125 `boot.img` rows. It is the smallest member of #1916's 12 KiB SDM845 boot cluster, and it has three different sharing behaviours across families: boot unique, GPU 5-device-shared (#1982), TZ class-C singleton (#1922).

## Prior art — cited, not re-derived

- **`Xperia_10/boot.md` (#1898, mine)** — the 5-device Sony single-boot-row cohort and the 7 non-MiB `boot.img` sizes; **`Xperia_10_Plus/boot.md` (#1916, mine)** §4 — the same cohort's SoC ladder: three SDM845 devices span 12,288 B, this device the smallest.
- **`Xperia_5_II/boot.md` (#1952, mine)** — this device in the 5 real-length Sony boot class; **`OnePlus_7T_Pro/boot.md` (#1466)** and `research/fleet/boot-family-spec.md:220-235` — the 7 non-MiB rows.
- **`Xperia_10_Plus/tz.md` (#1922)** §3 — this device is the sole class-C TZ holder (`tzsuntory.mdt` `ac80c776`), while boot correlates with SoC.
- **`Xperia_XA2/gpu.md` (#1982, mine)** — this device's nine GPU files are md5-identical to the other four single-ZAP Sony a5xx devices; **`Poco_3S/gpu.md` (#1784)** — the 6-device a5xx grid.
- **External** — Nura/postmarketOS SDM660/630/636 wiki lists `Sony Xperia XA2 Plus (sony-voyager)` in its device table (fetched 2026-11-29); `LineageOS/android_device_sony_voyager` exists but a code search for `boot.img` in it returns 0. No published independent hash.

## 1. Device identity and the row

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `voyager` | inventory + matrix [F] |
| `soc` / `soc_source` | **Qualcomm SDM845 Snapdragon 845** / `builds.csv` | inventory [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **27 rows / 36,232,108 B** | matrix [F] |
| families | `wifi` 12 · `gpu` 9 · `other` 4 · `boot` 1 · `tz` 1 | matrix [F] |
| boot slice | **1 row / 35,905,536 B / 1 md5 / 1 path** | matrix [F] |
| `isa_identified` / `sha256_if_listed` | empty **27/27** device-wide | matrix [F] |

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `boot.img` | 35,905,536 | `5e87a33391d84895406f852f4cc5e531` | `BOOT` | `sony/voyager/radio` |

`interface_documented=n`. No `dtbo.img`, `recovery.img`, `vbmeta.img`, `init_boot.img`, `xbl.img` or `abl.img` — the slice is a bare boot image. **[N]** No bytes fetched; no header, kernel, ramdisk, AVB or slot claim.

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
a=[x for x in r if x['device']=='Xperia_XA2_Plus']
b=[x for x in a if x['blob_family']=='boot']
print(len(a),sum(int(x['size_bytes']) for x in a),dict(collections.Counter(x['blob_family'] for x in a)))
print(len(b),b[0]['size_bytes'],b[0]['md5_db'],b[0]['db_type'],b[0]['db_path'])
print(sum(1 for x in a if x['isa_identified']),sum(1 for x in a if x['sha256_if_listed']),sum(1 for x in a if x['interface_documented']=='y'))
"
```

→ `27 36232108 {'wifi': 12, 'gpu': 9, 'other': 4, 'boot': 1, 'tz': 1}`, then `1 35905536 5e87a33391d84895406f852f4cc5e531 BOOT sony/voyager/radio`, then `0 0 0`

## 2. Doubly corpus-unique, and the low end of the SDM845 cluster

Across **125 `boot.img` rows / 123 devices**, this size occurs on **1 row** and this md5 on **1 row** — both the device itself. [F] The remainder `35,905,536 % 1,048,576 = 253,952` places it among the **7** non-MiB-exact sizes (#1898, #1466). [F]

Ordered by size, the three SDM845 members of the single-boot-row cohort (#1916) are this device **35,905,536**, `Xperia_XA2` **35,913,728**, `Xperia_XA2_Ultra` **35,917,824** — a **12,288 B (12 KiB)** spread, with three distinct md5s. [F] This device is the low endpoint and is uniquely identifiable by either field. [I] The cluster is a real-image ladder, not padding; the mechanism (kernel, DTB, vendor-blob content) is untested. [OPEN]

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
boot=[x for x in r if x['blob_family']=='boot' and x['filename']=='boot.img']
x=[y for y in boot if y['device']=='Xperia_XA2_Plus'][0]
print(len(boot),len({y['device'] for y in boot}))
print(sum(1 for y in boot if y['size_bytes']==x['size_bytes']),sum(1 for y in boot if y['md5_db']==x['md5_db']),int(x['size_bytes'])%1048576)
print([(d,int(y['size_bytes']),y['md5_db'][:8]) for d in ['Xperia_XA2_Plus','Xperia_XA2','Xperia_XA2_Ultra'] for y in boot if y['device']==d])
"
```

→ `125 123`, then `1 1 253952`, then `[('Xperia_XA2_Plus', 35905536, '5e87a333'), ('Xperia_XA2', 35913728, 'ab6b17a1'), ('Xperia_XA2_Ultra', 35917824, 'b97d9272')]`

## 3. Three families, three sharing radii on one device

| family | identity | sharing radius |
|---|---|---|
| `boot` | 35,905,536 B / `5e87a333` | **0 other rows** — corpus-unique [F] |
| `gpu` | 9 files / 91,412 B (#1982) | **4 other devices** — modal a5xx set [F] |
| `tz` | 5 TAs, `tzsuntory` `ac80c776` (#1922) | **0 other devices** — class C singleton [F] |

[I] The same device is unique in boot, modal in GPU and singular in TZ. This is the sharpest form of #1916's "family-scoped twin" correction: any single-device identity claim must name its family, because none of the three sharing statements transfers. External searches found no independent boot hash for this board, so the boot uniqueness is a matrix-level result only. [N]

## 4. Honest negatives

1. **No payload fetched or parsed.** The hash and size are DB column values; `isa_identified` and `sha256_if_listed` empty **27/27**. [N]
2. **No container layout, ISA proof or interface fact.** No boot header, kernel/ramdisk, AVB descriptor or slot parse. [N]
3. **The 253,952 B non-MiB remainder is unexplained.** #1466/#1916's real-image reading is prior art [I]; the actual cause is not tested. [OPEN]
4. **No independent external hash** for this `boot.img`; external sources name the board/codename only. [N]
5. **Web search unavailable** through the original tool (HTTP 402); SearXNG and direct fetches used. [N]

## 5. Corrections for the lead (Rule 1 — not applied)

### 5.1 Record the low endpoint of the SDM845 cluster explicitly

#1916 lists the three-device 12 KiB spread, but not that the smallest member is doubly corpus-unique. A one-line note would let readers identify that build by either field and would stop a size-only census from treating the three SDM845 images as interchangeable.

### 5.2 Family-scoped identity belongs in the device index

This device is unique in `boot`, modal in `gpu` and singleton in `tz`. A single "twin of Xperia_XA2" line would be wrong for two of the three families; family qualifiers are needed wherever the cohort is cited.
