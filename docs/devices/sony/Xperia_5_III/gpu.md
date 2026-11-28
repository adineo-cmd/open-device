# sony Xperia_5_III — `gpu` family status (7 rows)

Analysis date: 2026-11-29. Analyst: OC-3 (issue [#1964](https://github.com/adineo-cmd/open-device/issues/1964)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `fa4dc1b`) and in-repo prior art cited below. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `gpu` is PRESENT as a 7-row vendor-superset slice — 180,096 B / 7 md5 / 2 paths, naming four Adreno generations (`a615`, `a619`, `a630`, `a660`) on an SM8350 device.** Only three filenames can bind to the live Adreno 660; the other four are a complete second GPU's pair, an orphan GMU, and a KBC manifest (prior art, §1). The increment here is population context: **16 of the 21 a660-generation GPU devices fleet-wide carry all three "stray" payloads** — so the co-residency is the fleet default, not a Sony or SM8350 quirk — and this device is one of only **2 of 105** whose *both* ZAP builds are corpus-unique.

## Prior art — cited, not re-derived

- **`research/soc/Qualcomm-SM8350-Snapdragon-888-gpu.md` §3.1-3.3** — payload/mainline-backed: `a619_gmu.bin`, `a630_sqe.fw`, `a615_zap.mdt` alongside the correct a660 pair; `a630_sqe.fw` + `a615_zap.mdt` form a **matched pair** per `a6xx_catalog.c:792-801` (`revn = 615`); `a619_gmu.bin` is an orphan (no GMU partner); `sequence_manifest.bin` is a KBC manifest at `vendor/gpu/kbc/` with no `adreno` loader; `a660_zap.mdt` is 6,708 B with a digest differing from `OnePlus_9_Pro`'s same-size build. §4 proves the GMU ISA (ARMv7-M, Cortex-M3 class, 16 KiB ITCM + DTCM) and notes `a660_gmu.bin` at 55,256 B **exceeds** the 32 KiB two-TCM cap.
- **`Realme_9_Pro/gpu.md` (#1832, mine)** §4-5 — exactly **6 of 105** GPU devices share this 7-name shape; 15-pair distribution `3→5, 5→4, 6→5, 7→1`; sole 7/7 pair is the Realme siblings; `a660_zap` groups Realmes with both Nords while `a615_zap` separates nearly everything.
- **`Poco_F5_Pro/gpu.md` (#1802, mine)** — vendor-partition-superset pattern; the `AUDIO` mislabel on `a660_gmu`/`a660_sqe`; `a660_sqe.fw` 40,496 B ⇔ max `aNNN` 730.
- **`Xperia_10_IV/gpu.md` (#1910, mine)** §3 — this device shares all 3 a6xx-triplet names with the `Xperia_10` pair but only **2/3** md5s (different ZAP).
- **`Moto_G34_5G/other.md:154`**, **`Moto_G84_5G/other.md:129`** — `vendor/gpu/kbc` also holds `unified_ksqs.bin`; Sony SM6375 census scope.
- **`Xperia_5_III/leverage-families.md`** — stub: SM8350 (`builds.csv`), `pdx214`, `a619_gmu.bin` 32,768 B `9e23c520…`, "Deep-RE status: none yet."

## 1. Device identity and the seven rows

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `pdx214` | inventory + matrix [F] |
| `soc` / `soc_source` | **Qualcomm SM8350 Snapdragon 888** / `builds.csv` | inventory [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **43 rows** | matrix [F] |
| families | `other` 22 · `gpu` 7 · `adsp` 6 · `boot` 3 · `wifi` 3 · `modem` 1 · `tz` 1 | matrix [F] |
| GPU slice | **7 rows / 180,096 B / 7 md5 / 2 paths** | matrix [F] |

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `a615_zap.mdt` | 6,708 | `1fcd6ea780a6a56c2990edfbb15fa28f` | `ELF64` | `sony/pdx214/vendor/firmware` |
| `a619_gmu.bin` | 32,768 | `9e23c52057bb573dee9ba31f1fdba4fa` | `GPU` | `sony/pdx214/vendor/firmware` |
| `a630_sqe.fw` | 32,456 | `21693ef6f2d686ce79ebb3716a099970` | `GPU` | `sony/pdx214/vendor/firmware` |
| `a660_gmu.bin` | 55,256 | `179caf2e…` | `AUDIO` | `sony/pdx214/vendor/firmware` |
| `a660_sqe.fw` | 40,496 | `08b7662c…` | `AUDIO` | `sony/pdx214/vendor/firmware` |
| `a660_zap.mdt` | 6,708 | `203d73b414d1a0b9afd659db74511f98` | `ELF64` | `sony/pdx214/vendor/firmware` |
| `sequence_manifest.bin` | 5,704 | `252630742d895255d66b5be984bdabda` | `UNKNOWN` | `sony/pdx214/vendor/gpu/kbc` |

7 rows, 7 distinct md5s, 2 paths. `interface_documented=n`; `isa_identified` and `sha256_if_listed` empty on **7/7** (43/43 device-wide). **[N]** No bytes fetched — `ELF64`/`GPU`/`AUDIO`/`UNKNOWN` are DB columns. The ISA facts in §4 of `SM8350-gpu.md` are payload-backed prior art; I cite them and do not re-measure.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['device']=='Xperia_5_III' and x['blob_family']=='gpu']
print(len(g),sum(int(x['size_bytes']) for x in g),len({x['md5_db'] for x in g}),len({x['db_path'] for x in g}))
print(sorted({x['db_type'] for x in g}))
"
```

→ `7 180096 7 2`, then `['AUDIO', 'ELF64', 'GPU', 'UNKNOWN']`

## 2. The correction: the "second GPU" is the fleet default, not a Sony quirk

`SM8350-gpu.md` §3.1 reads the three off-generation payloads as the vendor tree shipping "a whole *second GPU's* matched firmware set" and generalises to the shared-superset vendor-partition model. Measured over the fleet's **21 GPU devices whose maximum Adreno generation is 660**:

| carries | devices |
|---|---|
| **all three** (`a615_zap` + `a619_gmu` + `a630_sqe`) | **16** |
| `a615_zap` | 16 |
| `a619_gmu` | 16 |
| `a630_sqe` | 17 |
| **none of the three** | **4** — `FP5`, `OnePlus_9`, `OnePlus_9RT`, `OnePlus_9_Pro` |

[F] The three payloads are present on **76.2 %** of a660 devices; the clean set is the minority. That strengthens §3.1 rather than contradicting it: co-residency is the **default for a660-generation vendor trees** across seven vendors (motorola 10, oneplus 6, realme 2, sony 1, fairphone 1, nothing 1), not a Sony or SM8350 anomaly. **[I]** The four exceptions all have 4-6 GPU rows, i.e. minimal captures rather than demonstrably clean partitions, so I cannot distinguish "superset" from "capture scope" as the mechanism. [OPEN]

```bash
python3 -I -c "
import csv,re
from collections import defaultdict,Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['blob_family']=='gpu']
dev=defaultdict(set)
for x in g: dev[x['device']].add(x['filename'])
def gens(s): return {int(m.group(1)) for n in s for m in [re.match(r'a(\d{3})_',n)] if m}
maxg={d:max(gens(s)) for d,s in dev.items() if gens(s)}
a660=[d for d,v in maxg.items() if v==660]
print(len(a660),sum(1 for d in a660 if {'a615_zap.mdt','a619_gmu.bin','a630_sqe.fw'}<=dev[d]))
print(sorted(d for d in a660 if not ({'a615_zap.mdt','a619_gmu.bin','a630_sqe.fw'}&dev[d])))
"
```

→ `21 16`, then `['FP5', 'OnePlus_9', 'OnePlus_9RT', 'OnePlus_9_Pro']`

## 3. A cohort ladder: seven files, six sharing scales

Each file has a different fleet width, and this device sits at the narrow end of two:

| file | fleet rows / devices / md5 / sizes | this build's cohort |
|---|---|---:|
| `sequence_manifest.bin` @ 5,704 B | 50 / 50 / 5 / 5 | **25** |
| `a619_gmu.bin` | 24 / 24 / **1** / 1 | **24** — fleet constant |
| `a660_sqe.fw` | 30 / 30 / 2 / 2 | **21** |
| `a630_sqe.fw` | 51 / 51 / 7 / 7 | **19** |
| `a660_gmu.bin` | 21 / 21 / 3 / 3 | **19** |
| `a615_zap.mdt` | 27 / 27 / **18** / 3 | **1** — corpus-unique |
| `a660_zap.mdt` | 21 / 21 / **11** / 2 | **1** — corpus-unique |

[F] The ladder spans 25 → 1 across seven files of one slice. `a619_gmu.bin` is a true fleet constant (24 rows, one md5, one size — matching #1832). The two ZAP headers are the only per-device files, and **both** of this device's builds are fleet-singletons: only **2 of the 105 GPU devices** have both ZAPs corpus-unique — this device and `Nord_200`.

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['blob_family']=='gpu']
for n in ['a615_zap.mdt','a619_gmu.bin','a630_sqe.fw','a660_gmu.bin','a660_sqe.fw','a660_zap.mdt','sequence_manifest.bin']:
    xs=[x for x in g if x['filename']==n]
    x=[y for y in xs if y['device']=='Xperia_5_III'][0]
    print(n,len(xs),len({y['device'] for y in xs}),len({y['md5_db'] for y in xs}),len({y['md5_db'] for y in xs if y['md5_db']==x['md5_db']}),len({y['device'] for y in xs if y['md5_db']==x['md5_db']}))
"
```

→ seven lines, in the script's order `a615_zap, a619_gmu, a630_sqe, a660_gmu, a660_sqe, a660_zap, sequence_manifest`; the last number on each line is the cohort width: `1, 24, 19, 19, 21, 1, 25`

## 4. The six-shape cohort, resolved per file

#1832 established that 6 devices share this exact 7-name set and that the Realme siblings are the only 7/7 pair. Per-file cohort widths inside the cohort explain its 15-pair distribution:

| file | cohort widths across the six |
|---|---|
| `a619_gmu.bin` | 24 ×6 — all identical |
| `sequence_manifest.bin` | 25 ×6 — all identical |
| `a660_sqe.fw` | 21 ×6 — all identical |
| `a630_sqe.fw` | 1, 19, 19, 19, 19, 19 — **`Nord_200` alone** |
| `a660_gmu.bin` | 1, 19, 19, 19, 19, 19 — **`Nord_200` alone** |
| `a660_zap.mdt` | 1, 4, 4, 4, 4, 1 — **`Nord_200` and this device alone** |
| `a615_zap.mdt` | 1, 1, 1, 2, 2, 1 — Realmes pair; rest singleton |

The pair structure falls out exactly: the five **3/7** pairs are all `Nord_200` against the other five, differing on **four** files (`a615_zap`, `a630_sqe`, `a660_gmu`, `a660_zap`); the four **5/7** pairs are all **this device** against `Nord_CE2`, `Nord_CE3` and both Realmes, differing on exactly `a615_zap` + `a660_zap`; the five **6/7** pairs are the `Nord_CE2`/`Nord_CE3`/`Realme_*` group among themselves, differing only on `a615_zap`; the one **7/7** pair is the Realmes. [F] So the cohort contains **two fleet-constant files, one 21-device file, two 19-device files, one 4-device file and one fully fragmented file** — and this device shares its two ZAP builds with nobody in it.

```bash
python3 -I -c "
import csv
from collections import defaultdict,Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['blob_family']=='gpu']
md=defaultdict(dict)
for x in g: md[x['device']][x['filename']]=x['md5_db']
six=['Nord_200','Nord_CE2','Nord_CE3','Realme_10_Pro','Realme_9_Pro','Xperia_5_III']
rows=[]
for i,a in enumerate(six):
    for b in six[i+1:]:
        rows.append((sum(1 for f in md[a] if md[a].get(f)==md[b].get(f)),a,b))
print(sorted(Counter(x[0] for x in rows).items()))
print(sorted([r for r in rows if r[0]==3]))
"
```

→ `[(3, 5), (5, 4), (6, 5), (7, 1)]`, then the five 3/7 pairs, all beginning `Nord_200`

## 5. Sony context: this is the only a660-max Sony device

Of the 12 Sony GPU devices, this is the **only one whose maximum generation is 660** — the others top out at 530 (five devices: `Xperia_10`, `Xperia_10_Plus`, `Xperia_XA2`, `Xperia_XA2_Plus`, `Xperia_XA2_Ultra`), 630 (two: `Xperia_10_IV`, `Xperia_10_V`), 650 (two: `Xperia_1_II`, `Xperia_5_II`) or 740 (two: `Xperia_1_V`, `Xperia_5_V`). [F] Its `a619_gmu.bin` md5 is shared with the 650-class pair (`Xperia_1_II`, `Xperia_5_II`), and its `a630_sqe.fw` + `sequence_manifest.bin` md5s with the 630-class pair (`Xperia_10_IV`, `Xperia_10_V`) — the only Sony device whose GPU set overlaps three different Sony generation classes.

## 6. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **7/7** and **43/43**. [N]
2. **No ISA measurement.** The Cortex-M3/16 KiB-TCM result is `SM8350-gpu.md` §4's payload work, cited not repeated; I did not read this device's bytes. [N]
3. **No live/dead binding proof.** Which files an Adreno 660 actually loads is cited from `a6xx_catalog.c` via §3.1. [N]
4. **KBC manifest not decoded**; its 5,704 B cohort law is #1910/#1832 prior art. [N]
5. **The 76 % co-residency is [F] counts + [I] reading.** Whether the four clean devices are genuinely superset-free or just shallowly captured is not distinguishable from the DB. [OPEN]
6. **Why both ZAP builds are per-device is unresolved** — 18 and 11 md5s at one or two sizes across 27 and 21 devices; signing vintage and per-device shader configuration both fit. [OPEN]
7. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 7. Corrections for the lead (Rule 1 — not applied)

### 7.1 §3.1's finding is stronger than it is stated — attach the 16/21 population

`SM8350-gpu.md` §3.1 reads the three off-generation payloads as a notable property of one device. Sixteen of the 21 a660-max GPU devices carry all three, across seven vendors, so the correct framing is **"a660 vendor trees ship a second GPU's matched pair plus an orphan GMU by default"**, with this device as a normal member rather than an example. That also means the "live set overstatement" arithmetic in §3.1 (11/6 rows, 7/3 filenames) applies to most a660 devices, not just Sony's.

### 7.2 The two-corpus-unique-ZAP pair deserves a note

Only `Xperia_5_III` and `Nord_200` have both `a615_zap.mdt` and `a660_zap.mdt` builds occurring on exactly one device. Given `a660_zap` has 11 md5s over 21 devices and `a615_zap` 18 over 27, two independent singletons on the same device is a strong per-device-build signal worth carrying into `recon.md`'s ZAP discussion.
