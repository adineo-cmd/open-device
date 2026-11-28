# xiaomi Poco_F6_PRo — `tz` family status (100 rows)

Analysis date: 2026-11-26/28. Analyst: OC-3 (issue [#1814](https://github.com/adineo-cmd/open-device/issues/1814)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `9a31eeb`), `upstream-contribution/blob-database/device-inventory.csv` (249 rows). No payloads fetched — no vendor tree, no LFS objects in this checkout, so **every hash statement is metadata only**. `websearch` HTTP 402.

**Verdict: the `tz` family is PRESENT and large — 100 rows, 9,271,566 B, 100 filenames, 91 distinct md5**, from `xiaomi/vermeer/radio` (6) and `xiaomi/vermeer/modem/image` (94). 2.35% of the 4,264-row family.

Two structural results. First, the 15-basename set is the **15-stem tier of a 15→16→17 ladder**, and the 9 devices holding it are a strict **superset** of #1808's `boot` 6-device cohort — adding exactly the three devices whose `boot` sets take the 16-file shape. Second, and the headline: those 9 devices have **identical filenames and 9 distinct md5 signatures**, yet the sharing matrix is a clean **3-group block structure** (77 / 62 / 7), so "same set" hides a three-way content split.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Poco_F6_PRo` (DB spelling of "Poco F6 Pro") | inventory [F] |
| vendor | `xiaomi` | inventory [F] |
| build codename | `vermeer` | inventory [F] |
| `soc` / `soc_source` | **blank / blank** | inventory [F] |
| `in_builds_csv` | `n` | inventory [F] |
| matrix rows, whole device | 720 / 1,416,159,695 B | matrix [F] |
| `tz` rows | **100** / 9,271,566 B / 91 md5 | matrix [F] |
| `tz` share of family | 100 of 4,264 = **2.35%** | matrix [F] |

Family: **4,264 rows / 87 devices / 171 filenames / 1,826 md5** (re-derived, matches #1796).

## 2. The 100 rows decompose as 15 stems

| shape | count | stems |
|---|---:|---|
| nine-segment `mdt + b00..b08` | 8 | `hdcp1`, `hdcp2p2`, `hdcpsrm`, `loadalgota64`, `smplap64`, `soter64`, `sp_license`, `winsecap` |
| eleven-file `mdt + img + b00..b08` | 1 | `featenabler` |
| four-segment `b00..b03`, **no `mdt`** | 1 | `cpusys_vm` |
| monolithic `.img` | 5 | `devcfg`, `hyp`, `keymaster`, `tz`, `uefisecapp` |

Segment-count distribution over the 15 stems: **1 file ×5, 4 files ×1, 10 files ×8, 11 files ×1** = 100.

`featenabler` is the **only** stem carrying both an `.mdt` and a monolithic `.img` — a ten-segment chain plus a payload image. `cpusys_vm` is the only multi-segment stem with **no `mdt` at all** (a 4-part chain: 180 / 516,096 / 4,621 / 16,320 B).

Monolithic image sizes: `tz.img` 3,973,120 · `hyp.img` 1,458,176 · `keymaster.img` 409,600 · `uefisecapp.img` 180,224 · `featenabler.img` 98,304 · `devcfg.img` 57,344.

Reproduce:

```bash
python3 -I -c "
import csv,re
from collections import defaultdict,Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
t=[x for x in r if x['device']=='Poco_F6_PRo' and x['blob_family']=='tz']
st=defaultdict(list)
for x in t:
    m=re.match(r'(.+?)\.(mdt|b\d\d|img)\$',x['filename'])
    st[m.group(1)].append(x['filename'])
print(len(t),len({x['md5_db'] for x in t}),len(st),sum(int(x['size_bytes']) for x in t))
print(sorted(Counter(len(v) for v in st.values()).items()))
"
```

→ `100 91 15 9271566`, then `[(1, 5), (4, 1), (10, 8), (11, 1)]`

## 3. The 100 → 91 gap is exactly the `b03`/`b07` alias (prior art)

Nine md5 collisions, and every one is a `b03`/`b07` pair on a nine-or-eleven-file stem:

```
featenabler  loadalgota64  winsecap  smplap64  soter64
hdcp1        hdcp2p2       hdcpsrm   sp_license
```

Total locally duplicated bytes: **14,896 B**. The `b08`-present ⇔ `b03`==`b07` law holds **15/15 stems** on this device.

**This is prior art and is not claimed.** `docs/devices/xiaomi/Poco_F5/tz.md` (#1796, my own) established it on this family from decoded payloads with the mechanism, in four equivalent forms at 385/385; `research/fleet/other-fingerprint.md:281-297` proves it independently on the `fingerprint` family via `phdr[3]`/`phdr[7]` sharing one `(p_offset,p_filesz)`, 16/16.

Consistency check against #1796's 300 B cut: all nine `b03` sizes here are 408–9,168 B, i.e. **all on the EQ side of the void** (`sp_license` 408 is the smallest, `smplap64` 9,168 the largest). No `b03` here falls in the 130–252 B NE band. Re-confirmed, not re-claimed.

## 4. The 15-stem set is a 3-tier ladder, and it nests inside #1808's `boot` cohort

Exactly **9 devices** carry this precise 15-stem set. Two devices strictly contain it:

| stems | devices | extra |
|---:|---|---|
| **15** | **9**: `Mi_13`, `Mi_13_Pro`, `Nord_4`, `Nord_CE4`, `OnePlus_11_5G`, `OnePlus_12`, `Pad_Pro`, `Poco_F6_PRo`, `Redmi_K60_Pro` | — |
| 16 | `Edge_40_Pro` | `+ dxhdcp2` |
| 17 | `FP6` | `+ focal64`, `+ multiimgoem` |

There are **24 distinct stem-set shapes over 87 devices**; **13 devices have 15 stems**, 9 of them with this exact set.

**The nesting relation with `boot` is exact.** #1808 established a `boot` 15-file 6-device cohort (`Mi_13`, `Mi_13_Pro`, `Nord_CE4`, `OnePlus_11_5G`, `Poco_F6_PRo`, `Redmi_K60_Pro`) whose supersets are the 16-file shape (`FP6`, `Nord_4`, `OnePlus_12`, `Pad_Pro`). Here:

```
boot-6  ⊂  tz-9
tz-9 − boot-6  =  {Nord_4, OnePlus_12, Pad_Pro}
```

— precisely the three devices (of the four) whose `boot` sets are the **16-file** shape. So the trio that diverges on `boot` by carrying `cpucp_dtb.img` is *also* the trio that diverges on `tz`. **Two independent families isolate the same three devices.** `FP6` is the fourth 16-file `boot` device but sits in the 17-stem `tz` tier, so it is outside this cohort on both counts.

```bash
python3 -I -c "
import csv,re
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
def stem(f):
    m=re.match(r'(.+?)\.(mdt|b\d\d|img)\$',f); return m.group(1) if m else f
tz=defaultdict(set); bt=defaultdict(set)
for x in r:
    if x['blob_family']=='tz': tz[x['device']].add(stem(x['filename']))
    if x['blob_family']=='boot': bt[x['device']].add(x['filename'])
t9=[d for d,s in tz.items() if s==tz['Poco_F6_PRo']]
b6=[d for d,s in bt.items() if s==bt['Poco_F6_PRo']]
print(len(t9),len(b6),set(b6)<=set(t9),sorted(set(t9)-set(b6)))
"
```

→ `9 6 True ['Nord_4', 'OnePlus_12', 'Pad_Pro']`

## 5. Headline: one stem set, three byte-level blocks

All 9 devices share the 100 filenames and all 9 have **distinct** full-file md5 signatures — no two devices are identical. But the pairwise sharing matrix is a clean block structure:

```
              Mi_13  Mi_13P  Nord_4  NordCE4  OP11  OP12  PadPro  PocoF6  RedmiK60
Mi_13          100     77      7      62     62     7      7      77      77
Mi_13_Pro       77    100      7      62     62     7      7      77      77
Nord_4           7      7    100       7      7    73     73       7       7
Nord_CE4        62     62      7     100     72     7      7      62      62
OnePlus_11_5G   62     62      7      72    100     7      7      62      62
OnePlus_12       7      7     73       7      7   100     88       7       7
Pad_Pro          7      7     73       7      7    88   100       7       7
Poco_F6_PRo     77     77      7      62     62     7      7     100      77
Redmi_K60_Pro   77     77      7      62     62     7      7      77     100
```

| group | devices | within-group shared |
|---|---|---:|
| **A** | `Mi_13`, `Mi_13_Pro`, `Poco_F6_PRo`, `Redmi_K60_Pro` (all Xiaomi) | **77** |
| **B** | `Nord_CE4`, `OnePlus_11_5G` | **72** |
| **C** | `Nord_4`, `Pad_Pro`, `OnePlus_12` | **73** |

Cross-group: **A↔B = 62**, **A↔C = 7**, **B↔C = 7**.

`Poco_F6_PRo` shares **77 of 100** files with the other three Xiaomi devices, **62** with the Nothing/OnePlus pair, and only **7** with group C. The "identical stem set" is therefore a *composition* statement, not a content statement — the strongest available illustration that boot-chain composition is SoC-scoped while content is vendor-scoped.

Reproduce:

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
nine=['Mi_13','Mi_13_Pro','Nord_4','Nord_CE4','OnePlus_11_5G','OnePlus_12','Pad_Pro','Poco_F6_PRo','Redmi_K60_Pro']
m=defaultdict(dict)
for x in r:
    if x['blob_family']=='tz' and x['device'] in nine: m[x['filename']][x['device']]=x['md5_db']
p='Poco_F6_PRo'
for d in nine:
    if d!=p: print(d, sum(1 for f in m if m[f].get(p) and m[f].get(p)==m[f].get(d)))
"
```

### 5.1 The universal floor is seven middle segments

The only files identical on **all 9** devices:

```
hdcp1.b04   hdcpsrm.b04   hdcpsrm.b05   soter64.b04
sp_license.b04   sp_license.b05   winsecap.b05
```

All seven are `b04`/`b05` mid-chain segments — **never** an `mdt`, **never** a `.img`, never `b00`/`b01`/`b02`. That is the SM8550-class `tz` invariant: the shared floor is seven middle segments, while every header, every entry segment and every monolithic image is per-device.

## 6. `db_type` spans 8 values on one slice

| `db_type` | rows | which stems |
|---|---:|---|
| `UNKNOWN` | 27 | `featenabler` 9, `loadalgota64` 8, `winsecap` 8, `devcfg` 1, `uefisecapp` 1 |
| `DRM` | 27 | `hdcp1` 9, `hdcp2p2` 9, `hdcpsrm` 9 |
| `SECURITY` | 14 | `smplap64` 9, `cpusys_vm` 4, `keymaster` 1 |
| `ELF64` | 11 | 8 stems: `featenabler` 2, `loadalgota64` 2, `winsecap` 2, and 1 each for `hdcp1`/`hdcp2p2`/`hdcpsrm`/`smplap64`/`sp_license` — always the `mdt` and/or `b00`. `soter64` and `cpusys_vm` contribute **none**. |
| `FINGERPRINT` | 10 | `soter64` (all 10) |
| `CERT` | 9 | `sp_license` |
| `BOOT` | 1 | `tz.img` |
| `SECUREBOOT` | 1 | `hyp.img` |

**No `db_type` value here is a container format** — the same slice is `ELF64` and `SECURITY` and `DRM` depending on which functional group a filename belongs to. The `soter64`-is-`FINGERPRINT` and `tz.img`-is-`BOOT` cases are already flagged in prior art (#1796). New here is the full 8-value composition for one device, which makes the point sharper than any single example: **a consumer cannot recover the `tz` family from `db_type`.**

```bash
python3 -I -c "
import csv
from collections import Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
t=[x for x in r if x['device']=='Poco_F6_PRo' and x['blob_family']=='tz']
print(len(set(x['db_type'] for x in t)), sorted(Counter(x['db_type'] for x in t).items()))
"
```

→ `8 [('BOOT', 1), ('CERT', 9), ('DRM', 27), ('ELF64', 11), ('FINGERPRINT', 10), ('SECUREBOOT', 1), ('SECURITY', 14), ('UNKNOWN', 27)]`

## 7. Honest negatives

1. **No payload inspected.** No vendor tree, no LFS objects. Every md5 is a DB column value. `isa_identified` and `sha256_if_listed` are empty on **100/100** rows.
2. **`b03`/`b07` identity is taken from the DB, not re-measured.** The law is prior art proven from real payloads; here I only confirm the DB's md5s are equal. I cannot say the underlying bytes match — though the DB's own consistency (15/15 stems, all on the EQ side of the size void) is strong corroboration.
3. **SoC is inference.** `soc` blank, `in_builds_csv = n`; SM8550 comes from `cdsp-fleet/census.md:226` and `Mi_12/adsp.md:104` [I].
4. **No ISA statement.** Whether these chains are AArch64 TrustZone images is not established here. The prior art's RISC-V findings are for `shrm`/`aop`/`cpucp` on FP6, a different partition set.
5. **What `featenabler.img` is (vs its 10-segment chain) is unknown.** It is the only stem with both an `.mdt` and an `.img`; I did not determine the relationship.
6. **Why group C is byte-divergent is not answered.** Group C (`Nord_4`, `Pad_Pro`, `OnePlus_12`) shares only 7 files with everyone else. The three are the `boot`-16-file trio plus/minus `FP6`; whether that is causal or coincidental is not determined here.
7. **`cpusys_vm` has no `mdt`.** Whether that is a genuine structural difference or a census capture gap cannot be distinguished from this DB alone.

## 8. Corrections for the lead (Rule 1 — not applied)

### 8.1 The `boot` cohort and the `tz` cohort are nested, and no note records it

§4. #1808's `boot` 6-cohort is a strict subset of this `tz` 9-cohort, and the difference is exactly the three devices whose `boot` sets take the 16-file shape. Neither note existed before this session, so this is not a correction to existing text — but the pattern is worth carrying into `recon.md`'s family sections: **cohorts are nested across families, not independent.** A device that diverges on one boot-chain family tends to diverge on another.

### 8.2 `recon.md`'s `tz` description should mention the 3-tier stem ladder

`tz` is described in prior art as 4,264 rows / 87 devices / 171 filenames, and #1796 characterised segment counts (183 eight-segment, 169 nine-segment, 12 `mdt+img`, 21 eleven-file). The **stem-set** view adds a different axis: 24 distinct stem sets over 87 devices, with the SM8550 class forming a 15→16→17 ladder. I did not verify how `recon.md` currently words the family, so this is a suggestion rather than a defect report.

### 8.3 `db_type` for the `tz` family is 8-valued on a single device

§6. The existing notes each flag one mislabel (`soter64`, `tz.img`). The 8-value composition of one device's 100 rows is a stronger statement of the same defect and may be worth one line wherever the `db_type` caveat is collected.
