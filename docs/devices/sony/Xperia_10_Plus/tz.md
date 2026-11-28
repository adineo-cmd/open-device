# sony Xperia_10_Plus — `tz` family status (1 row)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1922](https://github.com/adineo-cmd/open-device/issues/1922)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `a8da2cb`) and in-repo prior art cited below. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `tz` is PRESENT but minimal — 1 row / 7,208 B / 1 md5, `tzhdcp.mdt`, a standalone ELF64 MDT.** Against `Xperia_10` the entire 29-file device differs in only **3 files**, and **none of them is a TZ or `other` file** — all 5 `tz*` TAs are md5-identical despite a different documented SoC. Across the 8 fleet holders of the 5-file `tz*` set, the devices partition into **3 classes** whose boundary **crosses** the SoC boundary: TZ applets track the build, not the part.

## Prior art — cited, not re-derived

- **`Xperia_10/tz.md` (#1904, mine)** — the sibling slice: 1 `tz` row, 5 `tz*` filenames all exactly 7,208 B with 5 distinct md5s, 1 filed `tz` / 4 filed `other`; the `tzhdcp.mdt` 8-device 5/2/1 size split; roles explicitly left [OPEN].
- **`Xperia_10/boot.md` (#1898, mine)** — the 5-device single-boot-row Sony cohort; its "Filename caution" flags the 1-row vs 5-filename mismatch and defers roles here.
- **`Xperia_10_Plus/boot.md` (#1916, mine)** — device identity (SDM636, `mermaid`, 29 rows, `wifi` 13 · `gpu` 10 · `other` 4 · `boot` 1 · `tz` 1) and the family-scoped sharing table.
- **`Poco_12C/tz.md` (#1778, mine)** §10 error 2 — the `tz` substring trap and the 8-device `tzhdcp.mdt` count.
- **`research/qualcomm/docs/trustzone-census.md:96`** — secure-world TAs are routinely filed under `other`; **`other-fingerprint.md:152`** — `fpctzapp` guard.
- **`Qualcomm-SM8350-Snapdragon-888-soc.md:500-501`** — `tzhdcp`/`tzsuntory`/`tztpm` named among `.mdt` applets.

## 1. Device identity and the row

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `mermaid` | inventory [F] |
| `soc` / `soc_source` | **Qualcomm SDM636 Snapdragon 636** / `builds.csv` | inventory [F] |
| whole device | 29 rows | matrix [F] |
| families | `wifi` 13 · `gpu` 10 · `other` 4 · `boot` 1 · **`tz` 1** | matrix [F] |
| tz slice | **1 row / 7,208 B / 1 md5 / 1 path** | matrix [F] |

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `tzhdcp.mdt` | 7,208 | `034266375ef446b6c0ea138b48adb6f7` | `ELF64` | `sony/mermaid/vendor/firmware` |

`interface_documented=n`; `isa_identified` and `sha256_if_listed` empty on **1/1** (and **29/29** device rows). **[N]** No bytes fetched — no MDT hash-segment decode, no TA role proof, no ISA claim. `db_type=ELF64` is the DB's column.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
t=[x for x in r if x['device']=='Xperia_10_Plus' and x['blob_family']=='tz']
print(len(t),sum(int(x['size_bytes']) for x in t),len({x['md5_db'] for x in t}),len({x['db_path'] for x in t}))
print([(x['filename'],x['size_bytes'],x['db_type']) for x in t])
"
```

→ `1 7208 1 1`, then `[('tzhdcp.mdt', '7208', 'ELF64')]`

## 2. The 29-file diff against `Xperia_10`: boot and wifi move, TZ does not

`Xperia_10_Plus` has 29 files, `Xperia_10` has 28, and **28 names are shared**:

| relation | count | files |
|---|---:|---|
| names only in `Xperia_10_Plus` | 1 | `a512_zap.mdt` |
| names only in `Xperia_10` | **0** | — |
| shared names, **identical md5** | **25** | everything else |
| shared names, **different md5** | **3** | `boot.img`, `bdwlan.bin`, `bdwlanb1.bin` |

So two devices with **different documented SoCs** (SDM636 vs blank) and different boot images share **every TZ-family and every `other`-family byte**. The `other` family on this device is *entirely* the four `tz*` TAs — one of only **4 of 120** `other`-carrying devices whose whole `other` family is TZ-named (`Xperia_10`, `Xperia_10_Plus`, `Xperia_XA2`, `Xperia_XA2_Plus`). [F]

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
a={x['filename']:x['md5_db'] for x in r if x['device']=='Xperia_10_Plus'}
b={x['filename']:x['md5_db'] for x in r if x['device']=='Xperia_10'}
print(len(a),len(b),len(set(a)&set(b)),len(set(a)-set(b)),len(set(b)-set(a)))
print(sorted(f for f in set(a)&set(b) if a[f]!=b[f]))
"
```

→ `29 28 28 1 0`, then `['bdwlan.bin', 'bdwlanb1.bin', 'boot.img']`

## 3. Three classes over the 8 holders of the `tz*` set — SoC does not predict the class

The five `tz*` filenames exist on exactly **8 devices fleet-wide, all Sony**: `Xperia_10`, `Xperia_10_Plus`, `Xperia_XA2`, `Xperia_XA2_Plus`, `Xperia_XA2_Ultra` (all 5), plus `Xperia_1_II`, `Xperia_5_II` (all 5), and `Xperia_5_III` (3 of 5). Within the 5 single-boot-row devices the md5 signature gives **3 classes**:

| class | devices | `tzhdcp` | `tzwvcpybuf` | `tzwidevine` | `tzsuntory` | `tztpm` |
|---|---|---|---|---|---|---|
| **A** | `Xperia_10`, **`Xperia_10_Plus`** | `03426637` | `e0dcf09a` | `7e72df51` | `6a4c9aa1` | `2cea06f4` |
| **B** | `Xperia_XA2`, `Xperia_XA2_Ultra` | `03426637` | `e0dcf09a` | `7e72df51` | **`a812518f`** | `2cea06f4` |
| **C** | `Xperia_XA2_Plus` | `03426637` | `e0dcf09a` | `7e72df51` | **`ac80c776`** | `2cea06f4` |

**4 of the 5 TAs are byte-identical across all five devices.** Only `tzsuntory.mdt` varies, and it has **4 distinct md5s across the 7 full-set holders** (the `Xperia_1_II`/`Xperia_5_II` pair adds `5264b018` at 7,720 B). Pairwise identity over the 5-TA set: `Xperia_10`↔`Xperia_10_Plus` **5/5**, `Xperia_XA2`↔`Xperia_XA2_Ultra` **5/5**, every other pair **4/5**.

**[I]** The class boundary crosses the SoC boundary: the SDM845 `Xperia_XA2_Plus` is alone in class C while the SDM636 device joins the blank-SoC `Xperia_10` in class A. This is the **opposite** of #1916's boot-size result, where size tracked the documented part. TZ applets here track the **build**, boot images track the **SoC** — two families on the same devices with different determinism. I do not claim the mechanism (vendor build vintage, signing identity, per-device applet configuration); it is untested. [OPEN]

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
five=['Xperia_10','Xperia_10_Plus','Xperia_XA2','Xperia_XA2_Plus','Xperia_XA2_Ultra']
tas=['tzhdcp.mdt','tzwvcpybuf.mdt','tzwidevine.mdt','tzsuntory.mdt','tztpm.mdt']
sig={d:tuple(sorted((x['filename'],x['md5_db']) for x in r if x['device']==d and x['filename'] in tas)) for d in five}
g=defaultdict(list)
for d,s in sig.items(): g[s].append(d)
print(len(g),[sorted(v) for v in g.values()])
for t in tas: print(t,len({x['md5_db'] for x in r if x['filename']==t and x['device'] in five}))
"
```

→ `3 [['Xperia_10', 'Xperia_10_Plus'], ['Xperia_XA2', 'Xperia_XA2_Ultra'], ['Xperia_XA2_Plus']]`, then `1 1 1 3 1`

## 4. The `tz` substring trap is two-directional

Fleet-wide, **8 filenames begin with `tz`**, and they are spread over **three families**:

| family | `tz*` filenames | rows / devices |
|---|---|---:|
| `tz` | `tz.img`, `tzhdcp.mdt` | 63 / 63 and 8 / 8 |
| `other` | `tzsecuredata.mdt`, `tzsuntory.mdt`, `tztpm.mdt`, `tzwidevine.mdt`, `tzwvcpybuf.mdt` | 5 filenames |
| **`boot`** | **`tzsw.img`** | **16 / 16** (Pixel 6/7/8/9 family) |

Conversely the `tz` family holds **171 filenames and only 2 begin with `tz`**; the other 169 are `cmnlib*`/`cmnlib64*`, `hyp.img`, `keymaster.img`, `devcfg.img`, `uefisecapp.img`, `gsa.img`/`gsa_bl1.img`, `widevine.*`, `hdcp*`/`dxhdcp2.*`/`hdcp2p2.*`/`hdcpsrm.*`/`hdcptest.*`, `soter64.*`, `focal64.*`, `smplap32/64.*`, `loadalgota64.*`, `sp_license.*`, `winsecap.*`, `featenabler.*`, `multiimgoem.img`, `cpusys_vm.*`, `tmel_peach_10/20.elf`.

So a `tz*` filename search **misses 169 of 171** `tz`-family names and **over-counts by 6** in other families. #1778 counted 27 substring matches across the corpus; this is the structural version of that observation. This device is a clean instance: 1 `tz` row, 5 `tz*` filenames, no `tz*` outside `tz`/`other`. [F]

## 5. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **1/1** and **29/29**. [N]
2. **No ELF/MDT decode.** The MDT hash-segment structure is not read here; the newer `research/adsp` SHA-384 work covers a different family. [N]
3. **No TA role assignment.** `hdcp`/`widevine`/`tpm`/`suntory`/`wvcpybuf` names are suggestive; four are filed `other` and I do **not** claim they are secure-world images. #1904 left this [OPEN] and I do not advance it. [OPEN]
4. **No ISA measurement.** `ELF64` is the DB column; no disassembly was run. [N]
5. **Why `tzsuntory.mdt` alone varies is unresolved** — 4 md5s across 7 holders, while the other four TAs are constant. Signing vintage, per-device applet config and extraction variance all fit; untested. [OPEN]
6. **The class↔build vs class↔SoC reading is [I].** The data shows the boundary crosses SoC; the cause is not established. [OPEN]
7. **SoC is quoted from the DB** (`soc_source=builds.csv`), not measured. [F, DB]
8. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 Replace the "27 filenames contain `tz`" count with the two-sided statement

The structural fact is: 8 filenames begin with `tz` (2 `tz`, 5 `other`, 1 `boot`), and the `tz` family has 171 names of which only 2 begin with `tz`. That single sentence prevents both the false negative (169 names missed) and the false positive (6 names over-counted) that a substring search produces.

### 6.2 Record that TZ applets and boot images have *different* determinism on the same devices

#1916 showed `boot.img` size clustering by SoC (12 KiB spread among three SDM845 devices, the SDM636 device 36,864 B outside). Here the same five devices' TZ applet set clusters **by build, not SoC**, with the SDM845 `Xperia_XA2_Plus` alone in its class. A cross-reference in `recon.md` would stop readers from assuming a single "device identity" axis governs all families.

### 6.3 Note the `other`-family purity as a detector signal

Only **4 of 120** `other`-carrying devices have an `other` family composed entirely of `tz*` files. That is a cheap, checkable signature of a shallow Sony extract and would be worth one line in the family index.
