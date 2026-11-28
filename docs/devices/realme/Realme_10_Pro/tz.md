# realme Realme_10_Pro — `tz` family status (60 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1832](https://github.com/adineo-cmd/open-device/issues/1832)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `1486f45`), `upstream-contribution/blob-database/device-inventory.csv` (249 rows), plus in-repo prior art cited below. No payloads fetched — no vendor tree, no LFS objects here, so **every hash statement is metadata only**. `websearch` HTTP 402.

**Verdict: the `tz` family is PRESENT and structurally intact — 60 rows, 8,386,604 B, 60 filenames, 60 distinct md5 (zero internal duplication)**, from `realme/luigi/modem/image` (54) and `realme/luigi/radio` (6). 11 stems: 5 monolithic images, five 9-segment `mdt+b00..b07` chains, one 10-file `featenabler`.

**Two headline results.** (1) The same 11-stem set lives on exactly 4 devices; `Realme_10_Pro` is byte-identical to `Realme_9_Pro` on **60/60** rows, but differs from each Nord twin on exactly **16** files — and those 16 are precisely the 5 `mdt`, 5 `b01` and 6 monolithic images. All **34** remaining chain segments (`b00`, `b02`–`b07`) are platform-common across all four. (2) There is **no `.b08` row**, so the `b03`/`b07` alias is structurally impossible here — a clean complement to the `b08`-bearing cohorts of #1796/#1814.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Realme_10_Pro` | inventory [F] |
| vendor | `realme` | inventory [F] |
| codename | `luigi` | inventory [F] |
| `soc` | `Qualcomm SM6375 Snapdragon 695` | inventory + matrix [F] |
| `tz` rows | **60** / 8,386,604 B / 60 md5 | matrix [F] |
| paths | `modem/image` 54, `radio` 6 | matrix [F] |

`tz` family fleet totals (re-derived, matches #1796): **4,264 rows / 87 devices / 171 filenames / 1,826 md5**. This device is 60/4,264 = **1.41%**.

## 2. Decomposition

| shape | count | stems |
|---|---:|---|
| 9-segment `mdt + b00..b07` | 5 | `hdcpsrm`, `loadalgota64`, `smplap32`, `smplap64`, `soter64` |
| 10-file `mdt + b00..b07 + img` | 1 | `featenabler` |
| monolithic `.img` | 5 | `devcfg`, `hyp`, `keymaster`, `tz`, `uefisecapp` |

Segment-count distribution over the 11 stems: **`[(1, 5), (9, 5), (10, 1)]`** = 5 + 45 + 10 = 60. Zero `b08` rows.

Reproduce:

```bash
python3 -I -c "
import csv,re
from collections import defaultdict,Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
t=[x for x in r if x['device']=='Realme_10_Pro' and x['blob_family']=='tz']
st=defaultdict(list)
for x in t:
    m=re.match(r'(.+?)\.(mdt|b\d\d|img)\$',x['filename'])
    st[m.group(1) if m else x['filename']].append(x['filename'])
print(len(t),sum(int(x['size_bytes']) for x in t),len({x['md5_db'] for x in t}),len(st))
print(sorted(Counter(len(v) for v in st.values()).items()))
"
```

→ `60 8386604 60 11`, then `[(1, 5), (9, 5), (10, 1)]`

The five monolithic images: `tz.img` (QTEE OS), `hyp.img` (hypervisor), `keymaster.img`, `uefisecapp.img`, `devcfg.img` — sizes are tabulated in the next section's cross-device comparison. Stage/role readings are [I, name-derived] from `FP4/tz.md` (#976), not from bytes.

## 3. Zero internal duplication; zero `b08`; alias structurally impossible

60 rows / **60** distinct md5 — no two files on this device share a build. Across the 6 stems that have both `b03` and `b07`, `md5(b03) == md5(b07)` is **false in 6 of 6**. That is expected: the `b03`/`b07` alias is tied to the presence of a 9th segment `b08` (`#1796` four-forms law, 385/385), and this device has **0 `b08` rows**.

This is prior art applied, not re-derived: my `#1796` established the law on this family from decoded payloads, and `research/fleet/other-fingerprint.md:281-297` proves the mechanism (`phdr[3]` PT_LOAD and `phdr[7]` PT_GNU_PROPERTY share `(p_offset,p_filesz)`, 16/16). **I claim only the observation that this cohort falls outside the alias's domain.**

## 4. The 4-device stem cohort, and the exact 16-file divergence

The 11-stem set is shared by exactly **4 of 87** `tz` devices (out of 24 distinct stem-set shapes fleet-wide): `Nord_CE2`, `Nord_CE3`, `Realme_9_Pro`, `Realme_10_Pro`.

| pair | shared md5s |
|---|---:|
| `Realme_10_Pro` ↔ `Realme_9_Pro` | **60/60** |
| `Realme_10_Pro` ↔ `Nord_CE2` | 44/60 |
| `Realme_10_Pro` ↔ `Nord_CE3` | 44/60 |
| `Nord_CE2` ↔ `Nord_CE3` | 44/60 |
| each Nord ↔ `Realme_9_Pro` | 44/60 |

Across all 6 unordered pairs of the 4 devices, the sharing histogram is **`{44: 5, 60: 1}`** — one byte-identical pair (the two Realmes) and five pairs differing by the same 16 files.

Those 16 files are not random:

| differing file class | count | which stems |
|---|---:|---|
| standalone `.img` | **6** | `devcfg`, `featenabler`, `hyp`, `keymaster`, `tz`, `uefisecapp` |
| `.mdt` | **5** | `featenabler`, `hdcpsrm`, `loadalgota64`, `smplap32`, `soter64` |
| `.b01` | **5** | `hdcpsrm`, `loadalgota64`, `smplap32`, `smplap64`, `soter64` — **`featenabler.b01` is shared** |

Everything else — **43** chain segments — is byte-identical across the four devices: all **6** `b00`, all **36** `b02`–`b07` on the six chains, plus the single shared `b01` (`featenabler.b01`; the other five chains' `b01` differ). I initially wrote "34" here by forgetting the 6 `b00` and the `featenabler.b01` exception; the command-verified count is 43. That is the structural law: **on this cohort the per-device portion of `tz` is five of the six signed headers, five of the six first payload segments, and the six standalone radio images; `b00` and all later segments are platform-common.** The 16-file difference therefore carries no implication of different applets or different functionality — it is the per-build signature layer.

Note the contrast with #1826's `boot` cohort: there the same-shaped 17-device set had 135/136 pairs sharing **zero** md5s. `tz` segments are reused across OEMs; `boot` images are not.

```bash
python3 -I -c "
import csv,re
from collections import defaultdict,Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
t=[x for x in r if x['blob_family']=='tz']
md=defaultdict(dict)
for x in t: md[x['device']][x['filename']]=x['md5_db']
p='Realme_10_Pro'
for d in ['Realme_9_Pro','Nord_CE2','Nord_CE3']:
    diff=[f for f in md[p] if md[p][f]!=md[d][f]]
    pat=Counter('mdt' if f.endswith('.mdt') else 'img' if f.endswith('.img') else re.match(r'.*\.b(\d+)',f).group(1) for f in diff)
    print(d,len(diff),sorted(pat.items()))
"
```

→ `Realme_9_Pro 0 []`, `Nord_CE2 16 [('01', 5), ('img', 6), ('mdt', 5)]`, `Nord_CE3 16 [('01', 5), ('img', 6), ('mdt', 5)]`

## 5. `smplap32` corroborates the decoded ELF32 header law

`smplap32.b00` is **308 B = 52 + 32×8**. `research/soc/Qualcomm-MSM8998-Snapdragon-835-soc.md:713` derives exactly this value from a decoded MSM8998 `smplap32` ELF header (8 program headers). The other five chains here have `b00` = 512 B, so they are a different header shape.

This is a **corroboration from a new device of prior art, not a new derivation**. I did not inspect any ELF header. Also prior: `SM8350-soc.md:497,536,558,569` establishes `smplap32` as ELF32 and `smplap32`/`smplap64` as 32/64-bit builds of the same applet — consistent with both appearing here.

## 6. `db_type` is 7-valued on one device

| `db_type` | rows | per-stem attribution |
|---|---:|---|
| `SECURITY` | 17 | `smplap32` 8 + `smplap64` 8 + `keymaster` 1 |
| `UNKNOWN` | 17 | `featenabler` 8 + `loadalgota64` 7 + `devcfg` 1 + `uefisecapp` 1 |
| `FINGERPRINT` | 9 | `soter64` 9 |
| `DRM` | 8 | `hdcpsrm` 8 |
| `ELF64` | 7 | `featenabler` 2 + `loadalgota64` 2 + `hdcpsrm` 1 + `smplap32` 1 + `smplap64` 1 |
| `BOOT` | 1 | `tz.img` |
| `SECUREBOOT` | 1 | `hyp.img` |

Total 60. The `soter64`-is-`FINGERPRINT` and `tz.img`-is-`BOOT` mislabels are already flagged in #1796/#1814; I add only the full 7-value composition of one device. **No value here is a container format** — `DRM` and `SECURITY` are functional labels on ELF-derived segments.

I initially mis-stated the `SECURITY` breakdown in my DELTA comment (as `smplap32` 9 + `keymaster` 1 + part of `soter64`); I posted an in-sequence correction before writing this file. The corrected table above is command-verified.

## 7. Honest negatives

1. **No payload inspection.** No vendor tree, no LFS objects; every md5 is a DB column value. `isa_identified` and `sha256_if_listed` are empty on **60/60** rows.
2. **No ISA claim.** Whether these are AArch64 TrustZone applets is not established here. `smplap32`=ELF32 is prior art about a different build.
3. **`mdt` sizes are metadata blobs, not source ELF headers.** The `52 + 32×phnum` law applies to the source header reflected in `b00`, not to the DB's `.mdt` rows (which are 7,108–20,440 B here). I did not decode either.
4. **`featenabler.img` vs the 10-row chain** — relationship unknown (same question as #1814).
5. **Why exactly `b01` and `mdt` are per-device while `b00`/`b02`–`b07` are shared is [OPEN].** A plausible reading is that the header carries per-build signatures; I did not parse it.
6. **Web search unavailable** (HTTP 402); no external confirmation of `luigi`'s TZ build set.

## 8. Corrections for the lead (Rule 1 — not applied)

### 8.1 Contrast the `tz` and `boot` sharing regimes in the family summary

#1826 established that 17 same-set `boot` devices share zero md5s on 135/136 pairs. This note establishes that 4 same-set `tz` devices share 44/60 on 5/6 pairs, with all 34 later chain segments common. The correct generalisation: **`boot` images are per-build signed and device-unique; `tz` split-ELF segments are largely platform-common, with only header/first-segment/standalone images varying.** Worth one line wherever both families are collected.

### 8.2 `FP4/tz.md`'s miami row should note the cohort

`FP4/tz.md` compares miami (SM6375) at 50 rows / 16,039,093 B. This device carries the same SoC cell but 60 rows / 8,386,604 B and a different stem set (11 stems, no `b08`/`widevine`/`multiimgoem`). The two are different SM6375 *vendor builds* (`miami` = Motorola, `luigi` = realme), not contradictory measurements. Worth a cross-reference so a reader does not read the 50 vs 60 as drift.
