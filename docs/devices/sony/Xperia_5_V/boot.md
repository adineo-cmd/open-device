# sony Xperia_5_V — `boot` family status (5 rows)

Analysis date: 2026-11-29. Analyst: OC-3 (issue [#1970](https://github.com/adineo-cmd/open-device/issues/1970)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `43b1b1e`) and in-repo prior art cited below. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `boot` is PRESENT as the 5-name form — 5 rows / 239,087,616 B / 5 md5 / 1 path, all five md5s corpus-unique while four of the five sizes are shared by 11–72 devices.** Three results carry the note. First, the exact 5-name set occurs on **only 3 devices fleet-wide** and **all 15 name-pairs across them share 0 md5s**, despite four of five sizes being common to all three — the family's cleanest geometry-vs-content case. Second, **`init_boot.img` presence equals the modern-GPU class exactly: 29 of 29, zero exceptions across all 123 devices**, with the boundary sharp at Adreno 740 — which closes the `[OPEN]` that `Poco_F5/boot.md` §7 left on this question. Third, the **12,288 B `vbmeta.img` class** is 11 devices and a strict subset of the `init_boot` holders.

## Prior art — cited, not re-derived

- **`research/fleet/boot-family-spec.md`** — family census **1,038 rows / 123 devices / 947 md5 / 26 basenames / 156 sizes / 23,864,283,348 B**; four container grammars; the **94.40 %** `boot.img` partition-capacity defect (118/125 MiB-aligned; 96 MiB ×53, 64 MiB ×25, 192 MiB ×21; the 7 non-aligned rows are 5 Sony Xperias + `Redmi_4A` + `Poco_3S`); `init_boot.img` at **29 rows / 29 devices / one size**; the AVB `AVB0`/`AVBf` laws reproduced on real bytes (256 B header, 64 B footer, `sha256(header‖aux)` and hash-descriptor digests both matching).
- **`Xperia_5_II/boot.md` (#1952, mine)** §6 — the Sony 12-device **capacity-vs-real-length split**, in which this device is one of the **7 at exact 96 MiB**, and the 5 non-aligned Sonys span only 344,064 B. Also the vendor decomposition of boot sharing (realme 100 %, google 24.2 %, oneplus 18.4 %, **sony 0.0 %**).
- **`Xperia_1_II/boot.md` (#1934, mine)** — the 4-name form, `md5 → size` as a function, 96 MiB `boot`/`recovery` pair law.
- **`Poco_F5/boot.md`** §3 — `init_boot.img` as the "cleanest illustration": **29 devices / 1 size / 29 md5 (29.0×)**; `md5 ⇒ size` a hard law while `size ⇒ md5` fails on 23 of 26 names. §7 — `init_boot` absence left **[OPEN]**, with the explicit note that **10 of the 20 devices at exactly 192 MiB do have it**, so size does not settle presence.
- **`Pixel_7_Pro/boot.md` §3.2** — the only existing generation law: `init_boot.img` presence tracks **GS101 vs GS201+ exactly** (absent on all 3 GS101 devices, present on all 16 GS201/G3/G4 devices; 8-row vs 9-row form). A Tensor-internal law; the fleet-wide question was open.
- **`Pixel_8/boot.md:53,93`** — `init_boot.img` 8,388,608 B, 13 rows / 13 devices / 1 size, per-device md5.
- **`Poco_F6_PRo/boot.md:37,108,162`** — a 5-name superset carrying `init_boot` with MiB-aligned boot/dtbo/init_boot/recovery.
- **`Xperia_1_V/gpu.md` (#1946, mine)** — the twin: 4 GPU rows, a740, **3/4 md5s identical to this device**, sole difference `a740_zap.mdt` at the same 4,044 B and path.
- **`Mi_13/adsp.md:19,232`**, **`Mi_13/other.md:19`** — standing public-spec flag that both `*_V` devices carry `SM6375` in the DB but are SM8550-AB.
- **`Poco_F5_Pro/gpu.md:151`** — the `_gmu.bin` → `gmu_gen*` naming switch at gen 662, which is what makes a filename-only GPU-generation classifier sound for the 7xx/8xx line.
- **`research/qualcomm/results/census.md:681-689`** — payload-decoded `gen70900`/`gen71100`/`gen80300` ZAP images (12,088 B, ELF/Hexagon), confirming those names are real GPU generations and not extraction artefacts.

## 1. Device identity and the five rows

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `pdx237` | inventory + matrix [F] |
| `soc` / `soc_source` | `Qualcomm SM6375 Snapdragon 695` / `builds.csv` — **contradicted**, see §5 | inventory [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **69 rows** | matrix [F] |
| families | `adsp` 45 · `other` 14 · **`boot` 5** · `gpu` 4 · `wifi` 1 | matrix [F] |
| boot slice | **5 rows / 239,087,616 B / 5 md5 / 1 path** | matrix [F] |

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `boot.img` | 100,663,296 | `8657e979…` | `BOOT` | `sony/pdx237/radio` |
| `recovery.img` | 104,857,600 | `3029f95d…` | `BOOT` | `sony/pdx237/radio` |
| `dtbo.img` | 25,165,824 | `dfbde200…` | `DTB` | `sony/pdx237/radio` |
| `init_boot.img` | 8,388,608 | `632a9567…` | `BOOT` | `sony/pdx237/radio` |
| `vbmeta.img` | 12,288 | `6ca2a545…` | `AVB` | `sony/pdx237/radio` |

Sum **239,087,616 B** = 96 MiB + 100 MiB + 24 MiB + 8 MiB + 12 KiB. `interface_documented=n`; `isa_identified` and `sha256_if_listed` empty on **5/5** (69/69 device-wide). **[N]** No bytes fetched — no boot header, kernel version, ramdisk, AVB key, slot or DTB parse. `db_type` is the DB's column.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['device']=='Xperia_5_V' and x['blob_family']=='boot']
print(len(b),sum(int(x['size_bytes']) for x in b),len({x['md5_db'] for x in b}),len({x['db_path'] for x in b}))
print(sorted((x['filename'],x['size_bytes']) for x in b))
"
```

→ `5 239087616 5 1`, then the five `(filename, size)` pairs

## 2. Three devices share the exact 5-name form and share 0 md5s

Only three devices carry exactly `{boot.img, dtbo.img, init_boot.img, recovery.img, vbmeta.img}` and nothing else: **`OnePlus_12R`**, **`Xperia_1_V`**, **`Xperia_5_V`**. [F] Across them, **all 15 (device-pair, filename) combinations are distinct builds — 0 shared md5s.** Yet four of the five sizes are identical across all three; only `boot.img` separates (`OnePlus_12R` 201,326,592 = 192 MiB, both Sonys 100,663,296 = 96 MiB).

| | `boot.img` | `dtbo.img` | `init_boot.img` | `recovery.img` | `vbmeta.img` |
|---|---:|---:|---:|---:|---:|
| `OnePlus_12R` | 201,326,592 | 25,165,824 | 8,388,608 | 104,857,600 | 12,288 |
| `Xperia_1_V` | 100,663,296 | 25,165,824 | 8,388,608 | 104,857,600 | 12,288 |
| `Xperia_5_V` | 100,663,296 | 25,165,824 | 8,388,608 | 104,857,600 | 12,288 |

[F] This is the family's cleanest geometry-vs-content case: one name set, five sizes (four common to all three), **zero shared bytes** — including between the two Sony twins, whose `gpu` sets are **3/4 identical** (#1946). Same form, same sizes, different builds, same device pair.

16 devices carry a *superset* of these five names; 13 of them are 12–17-row vendor extracts and the other three are exactly these three. [F]

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['blob_family']=='boot']
five={'boot.img','dtbo.img','init_boot.img','recovery.img','vbmeta.img'}
dev=defaultdict(set)
for x in b: dev[x['device']].add(x['filename'])
exact=sorted(d for d,s in dev.items() if s==five)
print(len(exact),exact)
md={d:{x['filename']:x['md5_db'] for x in b if x['device']==d} for d in exact}
print(sum(1 for i,a in enumerate(exact) for c in exact[i+1:] for f in five if md[a][f]==md[c][f]))
"
```

→ `3 ['OnePlus_12R', 'Xperia_1_V', 'Xperia_5_V']`, then `0`

## 3. `init_boot.img` presence is exactly the modern-GPU class — 29/29, zero exceptions

`Poco_F5/boot.md` §7 left this **[OPEN]** and demonstrated that `boot.img` size does not predict it (10 of 20 devices at exactly 192 MiB do have `init_boot.img`). Classifying every GPU device by filename generation only — `aNNN_` for Adreno, `gmu_genNNxxx`/`genNNxxx_` for the 7xx/8xx line, `mali_csffw-*` for Mali:

| GPU class | devices | with `init_boot.img` |
|---|---:|---:|
| Adreno 300 / 530 / 630 / 640 / 650 / 660 / 702 / 730 | **76** | **0** |
| Adreno 740 | 10 | **10** |
| `gen70900` / `gen71100` / `gen80000` / `gen80300` (non-Adreno 7xx–8xx) | 6 | **6** |
| Mali `csffw` | 13 | **13** |
| **total** | **105** | **29** |

The 29 `init_boot.img` holders are **exactly** the 29 modern-class devices: **set equality, symmetric difference empty**, checked over all 123 matrix devices (the 18 devices with no GPU rows carry no `init_boot.img` either). [F] The boundary is sharp at **Adreno 740**: all **10** a740 devices have it, all **76** at a730-or-below do not. Breakdown of the ≤730 class: 300 ×1, 530 ×6, 630 ×18, 640 ×7, 650 ×12, 660 ×21, 702 ×2, 730 ×9.

**[I]** This is a correlation, not a cause. Every modern-class device here is an Android 13+ ship and `init_boot` is the Android 13 generic-ramdisk split, so GPU generation is functioning as a **SoC-vintage proxy**. That is consistent with `Pixel_7_Pro/boot.md` §3.2's Tensor-internal law (GS101 absent, GS201+ present) — the fleet law generalises it — but the mechanism is not proven here. [OPEN]

The classifier is deliberately **filename-derived and does not read the `soc` column**, which matters for this very device: its `soc` cell says `SM6375` while its GPU set is a740 (#1946, `Mi_13` flag). Under a `soc`-based prediction this device would be misclassified; under the GPU-generation rule it is correctly placed.

```bash
python3 -I -c "
import csv,re
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['blob_family']=='gpu']
def cls(d):
    ns={x['filename'] for x in g if x['device']==d}
    a={int(m.group(1)) for n in ns for m in [re.match(r'a(\d{3})_',n)] if m}
    if a: return ('adreno',max(a))
    gg={int(m.group(1)) for n in ns for m in [re.match(r'(?:gmu_)?gen(\d{2})\d{3}',n)] if m}
    if gg: return ('gen',max(gg))
    if any(n.startswith('mali') for n in ns): return ('mali',0)
    return ('none',0)
b=[x for x in r if x['blob_family']=='boot']
init={x['device'] for x in b if x['filename']=='init_boot.img'}
gdev={x['device'] for x in g}
old=[d for d in gdev if cls(d)[0]=='adreno' and cls(d)[1]<=730]
new=[d for d in gdev if (cls(d)[0]=='adreno' and cls(d)[1]>=740) or cls(d)[0] in ('gen','mali')]
print(len(old),any(d in init for d in old),len(new),all(d in init for d in new))
print(sorted(init)==sorted(new))
"
```

→ `76 False 29 True`, then `True`

## 4. The 12,288 B `vbmeta.img` class is 11 devices, a strict subset of the `init_boot` holders

`vbmeta.img` has exactly three sizes corpus-wide:

| size | pages | rows | devices | md5 |
|---:|---:|---:|---:|---:|
| 4,096 | 1 | 10 | 9 | 9 |
| 8,192 | 2 | 94 | 93 | 92 |
| 12,288 | 3 | 11 | 11 | 11 |

[F] The 12,288 B class is **3 AVB pages instead of 2**, and its 11 members are `FP6`, `Nord_4`, `Nord_CE4`, `OnePlus_11_5G`, `OnePlus_12`, `OnePlus_12R`, `OnePlus_13`, `Pad_2_Pro`, `Pad_Pro`, `Xperia_1_V`, `Xperia_5_V` — a **strict subset of the 29 `init_boot` holders** (18 holders sit at 8,192 B; **no** device at 12,288 B lacks `init_boot.img`). [F] Mean boot rows rise 7.0 (4 KiB) → 8.67 (8 KiB) → 13.0 (12 KiB), consistent with a larger AVB descriptor set on the fuller extracts, but three points is a trend, not a law. [I]

```bash
python3 -I -c "
import csv
from collections import defaultdict,Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['blob_family']=='boot']
v=[x for x in b if x['filename']=='vbmeta.img']
print(dict(Counter(int(x['size_bytes']) for x in v)))
v12={x['device'] for x in v if int(x['size_bytes'])==12288}
init={x['device'] for x in b if x['filename']=='init_boot.img'}
print(len(v12),v12<=init)
"
```

→ `{8192: 94, 4096: 10, 12288: 11}`, then `11 True`

## 5. Sony context: the fullest Sony boot extract, and a per-family contrast with its twin

Sony contributes **32 boot rows over 12 devices** (3.08 % of family rows, 6.24 % of family bytes) in four shapes: **5** devices with `boot.img` alone (`Xperia_10`, `Xperia_10_Plus`, `Xperia_XA2`, `Xperia_XA2_Plus`, `Xperia_XA2_Ultra`), **3** with `{boot, dtbo, vbmeta}` (`Xperia_10_IV`, `Xperia_10_V`, `Xperia_5_III`), **2** with the 4-name form (`Xperia_1_II`, `Xperia_5_II`), and **2** with the 5-name form (this device and `Xperia_1_V`). [F] This device therefore holds **5 of Sony's 32 boot rows (15.6 %)** and ties its twin for the fullest Sony boot extract.

Against the twin, per family:

| family | rows (each) | shared names | identical md5s |
|---|---:|---:|---:|
| `adsp` | 45 | 45 | **45** |
| `boot` | 5 | 5 | **0** |
| `gpu` | 4 | 4 | 3 |
| `other` | 14 | 13 | 7 |
| `wifi` | 1 | 1 | 1 |

Whole device: 69 rows each, 68 shared names, **56 identical**. [F] That is the sharpest per-family contrast recorded for a Sony pair — the entire DSP set byte-identical, the entire boot set not, on two devices with the same five boot names and the same five boot sizes. It is a concrete counterexample to any "sibling devices share firmware" heuristic, and the per-family granularity is the point: the answer differs by family, and by a lot.

The `soc` cell (`SM6375`) contradicts this device's a740 GPU set and the public-spec reading flagged in `Mi_13/adsp.md`/`other.md` (SM8550-AB). I quote the DB cell and use the GPU filenames instead; I did not check a spec sheet myself.

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
fam=defaultdict(lambda:[{},{}])
for x in r:
    if x['device'] in ('Xperia_5_V','Xperia_1_V'):
        fam[x['blob_family']][0 if x['device']=='Xperia_5_V' else 1][x['filename']]=x['md5_db']
for f in sorted(fam):
    p,q=fam[f]; sh=set(p)&set(q)
    print(f,len(p),len(q),len(sh),sum(1 for k in sh if p[k]==q[k]))
"
```

→ `adsp 45 45 45 45` · `boot 5 5 5 0` · `gpu 4 4 4 3` · `other 14 14 13 7` · `wifi 1 1 1 1`

## 6. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **5/5** and **69/69**. [N]
2. **No container or ISA facts.** No boot header, kernel, ramdisk, AVB key, slot or DTB parse; the AVB structural laws in `boot-family-spec.md` §4 are payload-backed prior art, cited not repeated. [N]
3. **The `init_boot` law is a correlation, not a mechanism.** GPU generation is acting as a SoC-vintage proxy; the causal chain (SoC → Android 13 → generic ramdisk) is [I], not measured. [OPEN]
4. **The law is filename-classified.** A device whose GPU filenames are missing or unusual would fall out of the classifier rather than be counted as a counterexample; the 18 no-GPU-row devices are excluded, not tested. [OPEN]
5. **Zero shared boot md5s between the twins is a measured zero, not an explanation.** Build vintage, per-device signing and separate BSP branches all fit. [OPEN]
6. **The 4 KiB → 8 KiB → 12 KiB `vbmeta` trend is 3 data points.** [I]
7. **`soc` cell contradicts the GPU evidence** (SM6375 vs a740/SM8550-class); I flag it and do not resolve it. [OPEN]
8. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 7. Corrections for the lead (Rule 1 — not applied)

### 7.1 `Poco_F5/boot.md` §7's `init_boot` [OPEN] is answerable — the predictor is the GPU generation

That note concluded size does not settle `init_boot.img` presence and left it open. It does not need to be open: **presence equals the modern-GPU class on 29 of 29 devices with zero exceptions across all 123**, boundary at Adreno 740. The useful form for `recon.md` is "`init_boot` ⟺ Adreno ≥740 / Mali / `gen7xxx`+", with the caveat that it is a vintage proxy rather than a hardware requirement.

### 7.2 The twins' per-family split belongs in the Sony index

`Xperia_1_V` ↔ `Xperia_5_V`: `adsp` **45/45 identical**, `boot` **0/5**, `gpu` 3/4, `other` 7/13. A single line in the Sony device index would pre-empt both errors readers make — "same device, different size" and "different builds everywhere".
