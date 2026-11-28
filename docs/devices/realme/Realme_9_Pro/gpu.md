# realme Realme_9_Pro — `gpu` family status (7 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1838](https://github.com/adineo-cmd/open-device/issues/1838)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `22cd92a`), `upstream-contribution/blob-database/device-inventory.csv` (249 rows), plus in-repo prior art cited below. No payloads fetched — no vendor tree, no LFS objects here, so **every hash statement is metadata only**. `websearch` HTTP 402.

**Verdict: the `gpu` family is PRESENT and mainline-coherent — 7 rows, 180,096 B, 7 distinct md5 (zero internal duplication)**, on 2 paths: `realme/oscar/vendor/firmware` (6) and `realme/oscar/vendor/gpu/kbc` (1). It contains the full SM6375/Adreno-619 binding (`a615_zap.mdt` + `a619_gmu.bin` + `a630_sqe.fw`) plus the vendor-shipped a660 trio and the gen-3 `sequence_manifest.bin`.

**Headline: of 105 `gpu` devices, 6 carry this exact 7-filename set, and the only byte-identical pair among them is `Realme_9_Pro`/`Realme_10_Pro` (7/7).** This is the **third** family after `boot` (#1826, 8/8) and `tz` (#1832, 60/60) in which the same two Realme siblings are the sole identical pair in a same-shape cohort. Three independent families now isolate the same pair.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Realme_9_Pro` | inventory [F] |
| vendor | `realme` | inventory [F] |
| codename | `oscar` | inventory [F] |
| `soc` | `Qualcomm SM6375 Snapdragon 695` | inventory + matrix [F] |
| whole device | 490 rows | matrix [F] |
| `gpu` rows | **7** / 180,096 B / 7 md5 | matrix [F] |

Family spread: `other` 200 · `wifi` 106 · `tz` 60 · `adsp` 44 · `modem` 41 · `bt` 12 · `cdsp` 12 · `boot` 8 · `gpu` **7**. Note the exact per-family identity with `Realme_10_Pro` (`luigi`) established in #1826/#1832; the two devices have the same row counts in every family.

## 2. The 7 rows

| filename | bytes | md5 | `db_type` | `db_path` | role [I, prior art] |
|---|---:|---|---|---|---|
| `sequence_manifest.bin` | 5,704 | `252630742d895255d66b5be984bdabda` | `UNKNOWN` | `vendor/gpu/kbc` | gen-3 fleet GPU manifest (#928/#1802) |
| `a615_zap.mdt` | 6,708 | `3b0d5b02eb1a0204fed4842d9ccf81bd` | `ELF64` | `vendor/firmware` | Adreno 615 zap header (PIL split) |
| `a660_zap.mdt` | 6,708 | `3d2df33dd53189639f3ef410a1d503a7` | `ELF64` | `vendor/firmware` | Adreno 660 zap header |
| `a619_gmu.bin` | 32,768 | `9e23c52057bb573dee9ba31f1fdba4fa` | `GPU` | `vendor/firmware` | GMU of Adreno 619 (the a618/a619 two-name build, #928) |
| `a630_sqe.fw` | 32,456 | `21693ef6f2d686ce79ebb3716a099970` | `GPU` | `vendor/firmware` | gen-1 6xx SQE microcode (WHENCE v2.07) |
| `a660_gmu.bin` | 55,256 | `179caf2e3b7d5481c3567c2987f5be32` | `AUDIO` | `vendor/firmware` | gen-3 GMU; **`AUDIO` is a known mislabel** |
| `a660_sqe.fw` | 40,496 | `08b7662ccd6815333aed6bce9bd69bd7` | `AUDIO` | `vendor/firmware` | gen-3 SQE; **`AUDIO` is a known mislabel** |

Sum: **180,096 B**; 7 distinct md5; **2** `db_path` values. Reproduce:

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['device']=='Realme_9_Pro' and x['blob_family']=='gpu']
print(len(g),sum(int(x['size_bytes']) for x in g),len({x['md5_db'] for x in g}),len({x['db_path'] for x in g}))
"
```

→ `7 180096 7 2`

## 3. Binding coherence — prior art applied, not derived

The mainline `a6xx_catalog.c` binding for Adreno 619 is `a619_gmu.bin` + `a630_sqe.fw` + `a615_zap.mdt`, established in `research/soc/Qualcomm-SM4375-Snapdragon-4-Gen-1-soc.md` and applied in `G_Stylus_5G-2-2022/gpu.md`. **All three are present here.** The remaining four rows are the a660 vendor-extra trio and the `sequence_manifest.bin`, both documented on `FP5/gpu.md` and `Poco_F5_Pro/gpu.md` (#1802). No new naming law is claimed.

Fleet-wide census of these filenames (re-derived for denominator only; prior art covers each):

| filename | rows | devices | md5 | sizes | `db_type` |
|---|---:|---:|---:|---|---|
| `a615_zap.mdt` | 27 | 27 | 18 | 6,684 / 6,708 / 6,860 | `ELF64` 27 |
| `a660_zap.mdt` | 21 | 21 | 11 | 6,708 / 6,860 | `ELF64` 21 |
| `a619_gmu.bin` | **24** | 24 | **1** | 32,768 | `GPU` 24 |
| `a630_sqe.fw` | 51 | 51 | 7 | 32,136–32,504 | `GPU` 51 |
| `a660_gmu.bin` | 21 | 21 | 3 | 53,672 / 55,252 / 55,256 | `AUDIO` 21 |
| `a660_sqe.fw` | 30 | 30 | 2 | 40,496 / 43,068 | `AUDIO` 30 |
| `sequence_manifest.bin` | 50 | 50 | 5 | 1,860 / 1,872 / 2,280 / 2,692 / 5,704 | `UNKNOWN` 50 |

`a619_gmu.bin` is a **true fleet-wide constant**: 24 rows, 24 devices, **one md5, one size**. #928 showed the same bytes also ship as `a618_gmu.bin` on two devices (Galaxy_A71, Mi_A3) — 26 rows under two names. Cited, not re-derived.

## 4. The 6-device cohort and the sole identical pair

Exactly **6 of 105** `gpu` devices have a filename set equal to this one: `Nord_200`, `Nord_CE2`, `Nord_CE3`, `Realme_10_Pro`, `Realme_9_Pro`, `Xperia_5_III`. Over their 15 unordered pairs, the sharing counts (Common md5s out of 7) are:

| shared | pairs |
|---:|---:|
| 3 | 5 |
| 5 | 4 |
| 6 | 5 |
| **7** | **1** |

The only 7/7 pair is **`Realme_9_Pro` ↔ `Realme_10_Pro`** — whole-family byte identity, as already established on `boot` (8/8) and `tz` (60/60). The next-closest pairs are 6/7: `Realme_9_Pro` ↔ each Nord differs on **only `a615_zap.mdt`**; `Nord_CE2` ↔ `Nord_CE3` differ only there too.

```bash
python3 -I -c "
import csv
from collections import defaultdict,Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['blob_family']=='gpu']
md=defaultdict(dict)
for x in g: md[x['device']][x['filename']]=x['md5_db']
p='Realme_9_Pro'
six=['Nord_200','Nord_CE2','Nord_CE3','Realme_10_Pro','Realme_9_Pro','Xperia_5_III']
c=Counter()
for i,a in enumerate(six):
    for b in six[i+1:]:
        c[sum(1 for f in md[p] if md[a].get(f)==md[b].get(f))]+=1
print(sorted(c.items()))
for d in six:
    if d!=p: print(d,sorted(f for f in md[p] if md[d].get(f)!=md[p][f]))
"
```

→ `[(3, 5), (5, 4), (6, 5), (7, 1)]`, then the per-pair difference lists (Nord CE2/CE3: `['a615_zap.mdt']` only).

## 5. The two zap headers disagree on cohort membership

| device | `a615_zap.mdt` | `a660_zap.mdt` |
|---|---|---|
| `Realme_9_Pro` / `Realme_10_Pro` | `3b0d5b02…` (shared, 6,708 B) | `3d2df33d…` (shared, 6,708 B) |
| `Nord_CE2` / `Nord_CE3` | two **distinct** builds each | `3d2df33d…` (**same as Realmes**) |
| `Nord_200` | distinct | distinct |
| `Xperia_5_III` | distinct | distinct |

So `a660_zap.mdt` groups the Realmes with both Nords (4 devices, one build), while `a615_zap.mdt` separates every device except the Realme siblings (5 builds across 6 devices). Both headers have the same **size** (6,708 B) but different md5s — a clean counterexample to treating size as build identity, consistent with #1790's finding that `size → md5` fails on 23 of 26 boot filenames.

## 6. `AUDIO` mislabel and generation split (prior art applied)

`a660_gmu.bin` and `a660_sqe.fw` carry `db_type=AUDIO`. This is the known mislabel documented in `research/soc/Qualcomm-SM4375-Snapdragon-4-Gen-1-soc.md:643-665`, `research/drivers/audio.md:64` and corrected by #1802 — these are Adreno GMU/SQE microcode, not audio firmware. `a660_sqe.fw` here is the **40,496 B** build (`08b7662c…`), which #1802 showed is the *perfect generation split* (40,496 ⇔ max `aNNN` == 730, 30/30) and *not* "nightly drift" as `audio.md:64` claimed. The 43,068 B build is 9 devices. Re-confirmation only.

## 7. Honest negatives

1. **No payload inspection.** No vendor tree, no LFS objects; every md5 is a DB column value. `isa_identified` and `sha256_if_listed` are empty on **7/7** rows.
2. **No ISA measurement.** `db_type=ELF64` on the two zap headers is a 4-byte magic sniff (lead's commit `8e23de3`), not proof of AArch64.
3. **`sequence_manifest.bin` content unknown** — the 5 sizes / 50 rows census is prior art; I did not decode the 5,704 B build.
4. **No new PIL split proof.** The `a615_zap`/`a660_zap` headers appear without `bXX` segments here; whether that is capture scope or a monolithic variant is [OPEN].
5. **Why the two zap headers partition the cohort differently is unresolved** — vendor build choices, not necessarily functional differences.
6. **Web search unavailable** (HTTP 402).

## 8. Corrections for the lead (Rule 1 — not applied)

### 8.1 The Realme sibling pair is now isolated in three independent families

`boot` 8/8 (#1826), `tz` 60/60 (#1832), `gpu` 7/7 (this note). In each case the pair is the sole byte-identical member of a same-shape cohort (17, 4, 6 devices respectively). No existing note generalises across families. Worth carrying into `recon.md`: **same-codename-family siblings share whole firmware sets across boot, TZ and GPU, while same-SoC devices from other OEMs do not.**

### 8.2 `FP5/gpu.md`'s "6,708 equals a615_zap's" observation generalises to a trap

FP5 noted its `a660_zap.mdt` is 6,708 B, equal to `a615_zap.mdt`'s. Here **both** are 6,708 B yet have different md5s and different cohort structures. Worth adding one line: *equal-size zap headers are not equal builds* — the `size → md5` failure is visible even within one device's two headers.
