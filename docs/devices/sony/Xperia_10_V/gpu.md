# sony Xperia_10_V — `gpu` family status (3 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1928](https://github.com/adineo-cmd/open-device/issues/1928)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `e99ba99`) and in-repo prior art cited below. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `gpu` is PRESENT as a 3-row legacy a6xx triplet — 44,868 B / 3 md5 / 2 paths.** All three GPU md5s match its twin `Xperia_10_IV`, and the 5,704 B `sequence_manifest.bin` is byte-identical **despite a different `db_path` codename** (`pdx235` vs `pdx225`). But the whole-device diff is family-selective: GPU/ADSP/modem identical, boot/wifi/haptic different — with the three boot files at **identical sizes** and different md5s. Same-SoC SM6375 devices split into three GPU-generation classes (8 a660 / 2 a630 / 2 a740), so the extract-depth story holds inside one SoC label.

## Prior art — cited, not re-derived

- **`Xperia_10_IV/gpu.md` (#1910, mine, this session)** — the twin GPU slice: exact 3-name set on `{Xperia_10_IV, Xperia_10_V}`, byte-identical on all 3 GPU rows; `a630_sqe.fw @ 32,456 B` occurs on 19 devices spanning max-gen 630 (4), 660 (14), 740 (1) — a cross-generation build; `sequence_manifest.bin @ 5,704 B` is a 25-device cohort with max-gen 630/660. It compared **only the GPU slice**.
- **`Xperia_10_V/leverage-families.md`** — stub: SM6375 (builds.csv), `pdx235`, 20 rows, 6 bm2n MODEM/ADSP files; "Deep-RE status: none yet — payload fetch is the gate."
- **`Poco_12C/tz.md` (#1778, mine)** §4 — this device has 20 rows and is one of four zero-`tz` SM6375 Xperias; extract depth, not silicon.
- **`Moto_G34_5G/adsp.md:126`, `Moto_G84_5G/adsp.md:129`** — Sony SM6375 devices census bm2n rows only; platform-common payloads, per-device signed images [I].
- **`research/soc/Qualcomm-SM8250-Snapdragon-865-gpu.md:§3.2`** — `sequence_manifest.bin`, 5,704 B, `252630742d895255d66b5be984bdabda`, is a **KBC manifest, not GPU firmware** (`vendor/gpu/kbc/`, no adreno loader) [N]. §3.1 gives `a615_zap`/`a660_zap` size cohorts.
- **`research/fleet/gpu-bdwlan.md:100-115`** — `a630_sqe.fw @ 32,456 B / 21693ef6…` is larry's payload-backed 19-device fleet blob; `a615_gmu.bin`/`a615_sqe.fw` have no DB rows.
- **`Poco_F5_Pro/gpu.md` (#1802, mine)** — GMU naming laws; no GMU file is expected on an a615/a630 device.

## 1. Device identity

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `pdx235` | inventory [F] |
| `soc` / `soc_source` | **Qualcomm SM6375 Snapdragon 695** / `builds.csv` | inventory [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **20 rows** | matrix [F] |
| families | `adsp` 6 · `other` 5 · `boot` 3 · **`gpu` 3** · `wifi` 2 · `modem` 1 · `tz` 0 | matrix [F] |
| GPU slice | **3 rows / 44,868 B / 3 md5 / 2 paths** | matrix [F] |

## 2. The 3 rows

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `sequence_manifest.bin` | 5,704 | `252630742d895255d66b5be984bdabda` | `UNKNOWN` | `sony/pdx235/vendor/gpu/kbc` |
| `a615_zap.mdt` | 6,708 | `2003c731f0216cc1c7812d2f4f2eb78c` | `ELF64` | `sony/pdx235/vendor/firmware` |
| `a630_sqe.fw` | 32,456 | `21693ef6f2d686ce79ebb3716a099970` | `GPU` | `sony/pdx235/vendor/firmware` |

Sum **44,868 B**; `interface_documented=n`, `isa_identified` and `sha256_if_listed` empty on **3/3** (and **20/20** device rows). **[N]** No bytes fetched — the `ELF64`/`GPU`/`UNKNOWN` typings are DB columns, not header reads; no ISA measurement.

**No GMU file.** #1802's naming law predicts this for an a615/a630 device: `aNNN_gmu.bin` stops at a662, `gmu_gen*` starts at gen ≥ 730. `gpu-bdwlan.md:114` confirms from a real SM6375 extraction that `a615_gmu.bin`/`a615_sqe.fw` have no DB rows and this generation ships `a619_gmu.bin` + `a630_sqe.fw`.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['device']=='Xperia_10_V' and x['blob_family']=='gpu']
print(len(g),sum(int(x['size_bytes']) for x in g),len({x['md5_db'] for x in g}),len({x['db_path'] for x in g}))
"
```

→ `3 44868 3 2`

## 3. Byte-identical GPU content, different path: the codename is in `db_path`

All three GPU md5s are identical to `Xperia_10_IV` (twin, `pdx225`). The 5,704 B `sequence_manifest.bin` `25263074…` is byte-identical too, but its `db_path` is `sony/pdx235/vendor/gpu/kbc` here vs `sony/pdx225/vendor/gpu/kbc` on the twin. [F] The path encodes the codename; the content does not. `SM8250-gpu.md:§3.2` already identified this exact md5 as a KBC manifest and **not GPU firmware**; I cite that and do not re-derive its role.

The broader cohorts are prior art too: `a615_zap.mdt` is 27 rows / 27 devices / **18 md5 / 3 sizes** fleet-wide (6,684 B ×1; **6,708 B ×19 rows / 10 md5**; 6,860 B ×7). This device's `2003c731…` build occurs on **2 devices / 1 md5** (the twins). `a630_sqe.fw @ 32,456 B` is the 19-device cross-gen build from #1910.

## 4. The whole-device twin diff: family-selective identity

`Xperia_10_V` has 20 files, `Xperia_10_IV` 23, and **all 20 names of the former are shared**. **15 of 20 (75%)** are md5-identical:

| family | shared / identical | files |
|---|---:|---|
| `adsp` | **6 / 6** | all bm2n files |
| `gpu` | **3 / 3** | this slice |
| `modem` | **1 / 1** | `ipa_fws.mdt` |
| `other` | **4 / 5** | `aw882xx_acf.bin` differs — 1,504 B here vs 1,048 B on the twin |
| `wifi` | **1 / 2** | `bdwlan.bin` differs at the same 26,328 B |
| `boot` | **0 / 3** | `boot.img`, `dtbo.img`, `vbmeta.img` — **same sizes, different md5s** |

The three boot files have identical lengths (100,663,296 / 25,165,824 / 8,192 B) but distinct md5s (`579d4f10…`/`00ea77d2…`/`a4ae2495…` here vs `bcc88077…`/`a769104a…`/`c7e4d8be…`), so a size-only census would call them identical. [F] **[I]** The sharing is family-selective, not device-wide: GPU/ADSP payloads are platform-common (consistent with `Moto_G34/G84` adsp notes), while boot images are per-device builds even at the same byte length. I do not claim the signing mechanism. [OPEN]

This device is among the shallowest GPU extracts: **3 devices strictly shallower** (`Redmi_Note_7_Pro` 10, `Redmi_4A` 17, `Poco_3S` 19) and **one tie at 20** (`Z5_Pro_GT`) — so 4th/5th, not a unique rank. I initially wrote "4th"; corrected publicly in sequence before this file was written.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
a={x['filename']:x['md5_db'] for x in r if x['device']=='Xperia_10_V'}
b={x['filename']:x['md5_db'] for x in r if x['device']=='Xperia_10_IV'}
print(len(a),len(b),len(set(a)&set(b)),len(set(a)-set(b)),len(set(b)-set(a)))
print(sorted(f for f in set(a)&set(b) if a[f]!=b[f]))
"
```

→ `20 23 20 0 3`, then `['aw882xx_acf.bin', 'bdwlan.bin', 'boot.img', 'dtbo.img', 'vbmeta.img']` (5 differing md5s on 20 shared names)

## 5. Same SoC, three GPU generations — extract depth, not silicon

Of the **12 SM6375 devices in the matrix** (15 in the inventory), the maximum Adreno generation splits **8 a660 / 2 a630 / 2 a740**:

| class | devices | GPU rows | representative names |
|---|---|---:|---|
| **a630** | `Xperia_10_IV`, **`Xperia_10_V`** | **3** | `a615_zap.mdt`, `a630_sqe.fw`, `sequence_manifest.bin` |
| a660 | `Edge_30_Neo`, `Moto_G34_5G`, `Moto_G82_5G`, `Moto_G84_5G`, `Nord_CE2`, `Nord_CE3`, `Realme_9_Pro`, `Realme_10_Pro` | 7-19 | `a619_gmu`, `a630_sqe`, `a660_*`, `sequence_manifest` |
| a740 | `Xperia_1_V`, `Xperia_5_V` | 4 | `a740_sqe.fw`, `a740_zap.mdt`, `gmu_gen70200.bin`, `sequence_manifest.bin` |

Exactly **2 of 105 GPU devices** carry this device's exact 3-name set. The `a615_zap.mdt` filename alone spans three sizes and 18 md5s; the same SoC label therefore covers three different GPU file sets. [F] [I] This is #1778's extract-depth-vs-silicon lesson applied *inside* one SoC label, not across SoCs.

```bash
python3 -I -c "
import csv,re
from collections import Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
inv={x['model']:x for x in csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv'))}
g=[x for x in r if x['blob_family']=='gpu']
dev={}
for x in g: dev.setdefault(x['device'],set()).add(x['filename'])
hi={d:max([int(m.group(1)) for n in f for m in [re.match(r'a(\\d{3})_',n)] if m],default=None) for d,f in dev.items()}
inmat={x['device'] for x in r}
sm=[d for d,i in inv.items() if 'SM6375' in i['soc'] and d in inmat]
print(len(sm),dict(Counter(hi[d] for d in sm)))
"
```

→ `12 {660: 8, 630: 2, 740: 2}`

## 6. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **3/3** GPU rows and **20/20** device rows. [N]
2. **No MDT/ELF decode or ISA measurement.** The ZAP hash-segment work in `gpu-bdwlan.md` is payload-backed prior art from a different device; I did not read this file's segments. [N]
3. **KBC manifest not decoded.** Its 5,704 B cohort law and "not GPU firmware" classification are cited from `SM8250-gpu.md`, not re-measured here. [N]
4. **SoC quoted from the DB** (`soc_source=builds.csv`), not measured. [F, DB]
5. **Why the twins' boot files differ at identical sizes is unresolved** — build vintage, signing or per-device configuration all fit; not tested. [OPEN]
6. **Why SM6375 ships three GPU generation classes is unresolved** — likely different Adreno revisions behind one marketing label, but I did not verify. [OPEN]
7. **Rank was initially mis-stated** ("4th"); corrected publicly to 3 strictly shallower + 1 tie at 20, i.e. tied 4th/5th. [F]
8. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 7. Corrections for the lead (Rule 1 — not applied)

### 7.1 Codename belongs in `db_path`, not in blob identity

`sequence_manifest.bin @ 5,704 B / 25263074…` is identical across `pdx225` and `pdx235`, while the `db_path` differs. A per-path dedupe would count it twice. Worth a one-line note wherever `db_path`-derived cohorts are presented.

### 7.2 The twin pair is GPU/ADSP-identical but boot/wifi-distinct

`Xperia_10_IV/gpu.md` documented GPU identity; the whole-device numbers here are 15/20 identical, with `adsp` 6/6, `gpu` 3/3 and `boot` 0/3 — the boot files differing at identical sizes. That is a compact, checkable example for `recon.md` of family-selective identity, stronger than either note alone.

### 7.3 Same-SoC generation classes need a standing qualifier

12 SM6375 matrix devices split 8 a660 / 2 a630 / 2 a740 by maximum Adreno filename. Any statement of the form "SM6375 ships the a619/a660 stack" needs the Xperia exception attached; the current `Moto_G34/G84` adsp notes already hint at the split but do not tabulate it.
