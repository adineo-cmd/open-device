# sony Xperia_1_II — `boot` family status (4 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1934](https://github.com/adineo-cmd/open-device/issues/1934)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `a23cf36`) and in-repo prior art cited below. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `boot` is PRESENT as a 4-row standard partition set — 226,500,608 B / 4 md5 / 1 path (`sony/pdx215/radio`).** All four md5s are **corpus-unique** while their sizes are shared by 53/12/72/93 devices — a fleet-standard capacity with per-device content on every row. The 4-name form occurs on 5 devices; the closest sibling `Xperia_5_II` matches every filename and size but **0/4 md5s**.

## Prior art — cited, not re-derived

- **`OnePlus_7T_Pro/boot.md` (#1466, mine)** §2 — of **65** devices carrying both `boot.img` and `recovery.img`, **17** have identical sizes (**12×96 MiB, 4×64 MiB, 1×128 MiB**) and **0/17** are content-identical; fixed-capacity-window reading [I]. `Xperia_1_II` is in the 96 MiB group.
- **`research/fleet/boot-family-spec.md`** — 16 sizes for 125 `boot.img` rows, 118 exact MiB; `has dtbo ⇔ boot % 1 MiB == 0` (116/116).
- **`Poco_12C/tz.md` (#1778, mine)** — this device, at **26 rows**, is the smallest `tz`-bearing device in the 200-row threshold argument.
- **`Poco_F5_Pro/gpu.md` (#1802, mine)** — `(model, build_codename)` is the recommended join key: this model has **2 inventory rows** (`''`/`SM8250`) for 26 matrix rows.
- **`research/laptop/qualcomm-adreno-a650-fleet.md:193-232`** — payload-backed finding that the `Xperia_1_II | pdx215 | a650_gmu.bin` row's contents are pdx203's and the real pdx215 does not carry that blob; the codename may be the Xperia 1 III (SM8350). **[OPEN]** identity; I make no SoC claim.
- **`Xperia_10_Plus/tz.md` (#1922, mine)** — the 5-TA set, including this device's 7,720 B `tzhdcp.mdt` build.

## 1. Device identity

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `pdx215` | matrix [F] |
| `soc` / `soc_source` | **blank / blank** | inventory + matrix [F] |
| `in_builds_csv` | `n` | inventory [F] |
| inventory rows for this model | **2** (`''` / `SM8250`) | #1802 join-key finding [F] |
| whole device | **26 rows** | matrix [F] |
| families | `other` 12 · `gpu` 7 · **`boot` 4** · `wifi` 1 · `modem` 1 · `tz` 1 | matrix [F] |
| boot slice | **4 rows / 226,500,608 B / 4 md5 / 1 path** | matrix [F] |

## 2. The four rows

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `boot.img` | 100,663,296 | `f764aed38007f76132aea695b3ce0bf2` | `BOOT` | `sony/pdx215/radio` |
| `recovery.img` | 100,663,296 | `35b9fe10cae62e6b26e51a39074364ec` | `BOOT` | `sony/pdx215/radio` |
| `dtbo.img` | 25,165,824 | `1db7da56c6c8414325412398add0f1d0` | `DTB` | `sony/pdx215/radio` |
| `vbmeta.img` | 8,192 | `d45fb48bc8830ab8a6a17b50b549f28a` | `AVB` | `sony/pdx215/radio` |

Sum **226,500,608 B** (96 MiB + 96 MiB + 24 MiB + 8 KiB). The first three rows are exact MiB multiples; `vbmeta.img` is 8,192 B. `interface_documented=n`, `isa_identified` and `sha256_if_listed` empty on **4/4** (26/26 device-wide). **[N]** No bytes fetched: no boot-header parse, kernel/ramdisk/AVB/slot facts. `db_type` is the DB's column.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['device']=='Xperia_1_II' and x['blob_family']=='boot']
print(len(b),sum(int(x['size_bytes']) for x in b),len({x['md5_db'] for x in b}),len({x['db_path'] for x in b}))
print([(x['filename'],x['db_type'],int(x['size_bytes'])%1048576) for x in b])
"
```

→ `4 226500608 4 1`, then `('boot.img','BOOT',0)`, `('recovery.img','BOOT',0)`, `('dtbo.img','DTB',0)`, `('vbmeta.img','AVB',8192)`

## 3. Standard sizes, unique content on all four rows

Each md5 occurs on **exactly 1 device** fleet-wide, while each size is one of the busiest in the corpus:

| filename | size | devices at this size | devices with this md5 |
|---|---:|---:|---:|
| `boot.img` | 100,663,296 | **53** | **1** |
| `recovery.img` | 100,663,296 | **12** | **1** |
| `dtbo.img` | 25,165,824 | **72** | **1** |
| `vbmeta.img` | 8,192 | **93** | **1** |

[F] This is #1466's fixed-capacity-window reading [I] extended from the boot/recovery pair to all four partitions: the *capacity* is fleet-standard, the *content* is per-device. Note that the `boot.img`/`recovery.img` pair is equal-sized here with **different md5s** — so the extraction did capture two distinct partitions, not a duplicated file. #1466's law covers 17 such pairs across 65 dual-boot devices, 0/17 content-identical; the size groups are 12×96 MiB, 4×64 MiB, 1×128 MiB. This device is in the 96 MiB group.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['blob_family']=='boot']
for f in ['boot.img','recovery.img','dtbo.img','vbmeta.img']:
    x=[y for y in b if y['device']=='Xperia_1_II' and y['filename']==f][0]
    print(f,x['size_bytes'],len({y['device'] for y in b if y['filename']==f and y['size_bytes']==x['size_bytes']}),len({y['device'] for y in b if y['md5_db']==x['md5_db']}))
"
```

→ `boot.img 100663296 53 1` · `recovery.img 100663296 12 1` · `dtbo.img 25165824 72 1` · `vbmeta.img 8192 93 1`

## 4. The 5-device form and the `Xperia_5_II` control

Across 123 boot devices there are **23 distinct boot-name forms**. This device's form `{boot.img, recovery.img, dtbo.img, vbmeta.img}` is carried by exactly **5**: `OnePlus_8T`, `OnePlus_9R`, `Redmi_Note_8`, `Xperia_1_II`, `Xperia_5_II`.

The closest control is `Xperia_5_II`: same **26** total rows, same four boot filenames, same four sizes, sibling codename (`pdx206` vs `pdx215`). Yet **0/4 boot md5s match** (`579d4f10…` vs `f764aed3…` on boot, etc.), and across the whole device only **15 of 25 shared filenames** are md5-identical. [F] **[I]** Shape and size do not predict content, even within one vendor's sibling pair; this is the sharpest available instance of the §3 size-vs-content split. I do not claim why the builds differ (nightly vintage, signing, device-specific AVB keys all fit). [OPEN]

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['blob_family']=='boot']
form=defaultdict(list)
for d in {x['device'] for x in b}:
    form[tuple(sorted({x['filename'] for x in b if x['device']==d}))].append(d)
t=tuple(sorted({x['filename'] for x in b if x['device']=='Xperia_1_II'}))
print(len(form),sorted(form[t]))
a={x['filename']:x['md5_db'] for x in r if x['device']=='Xperia_1_II'}
c={x['filename']:x['md5_db'] for x in r if x['device']=='Xperia_5_II'}
print(len(a),len(c),len(set(a)&set(c)),sum(1 for f in set(a)&set(c) if a[f]==c[f]))
"
```

→ `23 ['OnePlus_8T', 'OnePlus_9R', 'Redmi_Note_8', 'Xperia_1_II', 'Xperia_5_II']`, then `26 26 25 15`

## 5. Honest negatives

1. **No payload fetched.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **4/4** and **26/26**. [N]
2. **No container/ISA/interface facts.** No boot header, kernel version, ramdisk, AVB key, slot or DTB parse. [N]
3. **SoC not asserted.** `soc` blank, `in_builds_csv=n`, and the model has 2 conflicting inventory rows (#1802). The `pdx215` label is contested by payload-backed prior art (`adreno-a650-fleet.md`); I do not resolve it. [OPEN]
4. **The fixed-capacity reading is [I] from #1466**, not re-derived from bytes; the cause of the per-device md5s is untested. [OPEN]
5. **The sibling divergence is unexplained** — 0/4 boot md5s identical despite identical sizes and shape; build vintage/signing/AVB keys all fit, not tested. [OPEN]
6. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 State size-vs-content as the boot family's central fact

This device has the cleanest four-row version of #1466's observation: 53/12/72/93 devices at the four sizes, **1 device at each md5**. A one-line statement in `recon.md`'s boot section would stop readers from treating shared sizes as shared content.

### 6.2 Add the 5-device four-name form and the sibling control

23 boot-name forms exist across 123 devices; this exact form has 5 members. The `Xperia_1_II`/`Xperia_5_II` pair has identical shape, sizes and row count but 0/4 boot md5s and 15/25 whole-device md5s shared — a compact check that form is not content.
