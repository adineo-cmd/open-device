# realme Realme_10_Pro — `boot` family status (8 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1826](https://github.com/adineo-cmd/open-device/issues/1826)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `7bdb423`), `upstream-contribution/blob-database/device-inventory.csv` (249 rows), plus in-repo prior art cited below. No payloads fetched — no vendor tree, no LFS objects here, so **every hash statement is metadata only**. `websearch` HTTP 402.

**Verdict: the `boot` family is PRESENT as the complete SM6375-generation 8-part boot chain — 8 rows, 197,070,848 B, 8 distinct md5**, all under `realme/luigi/radio`. All 8 are 4096-aligned; stage roles are readable from `db_type` without payloads.

**Headline: 17 devices carry this exact 8-filename set, but of their 136 unordered pairs, 135 share ZERO md5s and exactly one pair is byte-identical — `Realme_9_Pro` ↔ `Realme_10_Pro` (8/8).** Every one of this device's 8 builds is shared with exactly one other device, and that device is always `Realme_9_Pro`. Composition is platform-wide; content is almost entirely per-device, with a single legitimate sibling exception.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Realme_10_Pro` | inventory [F] |
| vendor | `realme` | inventory [F] |
| build codename | `luigi` | inventory [F] |
| `soc` | `Qualcomm SM6375 Snapdragon 695` | inventory + matrix [F] |
| matrix rows, whole device | 490 / not re-summed here | matrix [F] |
| `boot` rows | **8** / 197,070,848 B / 8 md5 | matrix [F] |

Whole-device family spread: `other` 200 · `wifi` 106 · `tz` 60 · `adsp` 44 · `modem` 41 · `bt` 12 · `cdsp` 12 · `boot` **8** · `gpu` 7. The SM6375 cell is corroborated by the `luigi` codename and the device's membership in the SM6375 mid-tier adsp/venus cohorts (`Moto_G34_5G/adsp.md`, `other.md`), though the repo contains known wrong SM6375 cells on other devices (Xperia pdx234, Nord_CE2) — flagged there, not re-derived here.

## 2. The 8 rows

| filename | bytes | md5 | `db_type` | stage role [I] |
|---|---:|---|---|---|
| `xbl.img` | 3,538,944 | `ca0bfbb36161597c803f55afc58dfb41` | `UEFIBOOT` | XBL — primary bootloader (UEFI) |
| `xbl_config.img` | 65,536 | `40ec3d0b86cbe1348547078eb54df09c` | `ELF64` | XBL config fragment |
| `abl.img` | 208,896 | `99a23f521164980199432dbddfa45edb` | `UEFIBOOT` | ABL — Android bootloader / fastboot |
| `qupfw.img` | 57,344 | `50f11606d63d67a2f669f1f3336d7aa1` | `ELF64` | QUP serial-engine firmware |
| `rpm.img` | 253,952 | `ae0e313faea977511b1aa9f3da1db341` | `ELF64` | RPM — resource/power manager |
| `boot.img` | 167,772,160 | `0d231a3860ec94d0711d719d2bdb4037` | `BOOT` | AOSP boot image (kernel + ramdisk) |
| `dtbo.img` | 25,165,824 | `73c735dec148d52045d22818f3ca9695` | `DTB` | AOSP device-tree overlay (`dt_table`, magic `0xd7b7ab1e` per `boot-dtb.md`) |
| `vbmeta.img` | 8,192 | `fe642d2f3b2a7565a5863cfe3ed92c7b` | `AVB` | AVB metadata (verifies boot/dtbo) |

Sum: **197,070,848 B**; 8 distinct md5; 1 `db_path`.

Reproduce:

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['device']=='Realme_10_Pro' and x['blob_family']=='boot']
print(len(b), sum(int(x['size_bytes']) for x in b), len({x['md5_db'] for x in b}), len({x['db_path'] for x in b}))
print('all 4096-aligned:', all(int(x['size_bytes'])%4096==0 for x in b))
"
```

→ `8 197070848 8 1`, then `all 4096-aligned: True`

## 3. The 8-filename set: 17 devices, but content is almost entirely disjoint

The `boot` family spans **123 devices** (1,038 rows, 26 filenames, 947 md5 — #1790). Of these, **17** have a `boot` set exactly equal to this device's 8 filenames. I enumerate the whole set before generalising (per the shard's standing rule):

```
Edge_30_Neo      Moto_G34_5G      Moto_G42         Moto_G10
Moto_G_Stylus_5G Moto_G52         Realme_9_Pro     Nord_CE3
Moto_G84_5G      Nord_CE2         G_Stylus_5G-2-2022
Realme_10_Pro    Moto_G82_5G      Moto_G30         Moto_G_5G_2024
Moto_G32         Mi_A3
```

Seven devices are strict supersets (`Defy_2021`, `Moto_E7_Plus`, `Moto_G9`, `Moto_G9_Power`, `Moto_G_Power`, `Phone_1`, `Pro_1X`), 11 are strict subsets. #1790 established 23 distinct shapes over 123 devices; this is one of them and it is not rare.

### 3.1 The pairwise structure

Over all **136** unordered pairs among the 17 same-set devices, md5 agreement across the 8 filenames is:

| shared md5s | pairs |
|---:|---:|
| **0** | **135** |
| 8 | **1** |

The single byte-identical pair is **`Realme_9_Pro` ↔ `Realme_10_Pro`**. Both have 8 rows / 197,070,848 B / 8 md5, and all 8 md5s match position-for-position. For `Realme_10_Pro`, each of its 8 md5s maps to exactly **2 devices** — itself and `Realme_9_Pro`. So the sibling pair is an isolated duplicate in a cohort that otherwise shares *no bytes at all*.

```bash
python3 -I -c "
import csv
from collections import defaultdict,Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['blob_family']=='boot']
fn=defaultdict(set); md=defaultdict(dict)
for x in b:
    fn[x['device']].add(x['filename']); md[x['device']][x['filename']]=x['md5_db']
same=sorted(d for d,s in fn.items() if s==fn['Realme_10_Pro'])
pairs=Counter()
for i,d1 in enumerate(same):
    for d2 in same[i+1:]:
        pairs[sum(1 for f in fn['Realme_10_Pro'] if md[d1].get(f)==md[d2].get(f))]+=1
print(len(same), sorted(pairs.items()), sum(pairs.values()))
print([d for d,s in md.items() if s==md['Realme_10_Pro']])
"
```

→ `17 [(0, 135), (8, 1)] 136`, then `['Realme_10_Pro', 'Realme_9_Pro']`

## 4. The no-`aop` shape, and what "SM6375 shape" does and does not mean

`FP4/boot.md` (#970) observes that "miami (SM6375) lacks [aop.img]". All 17 same-set devices here also lack `aop.img`; the 7 strict supersets all carry it (along with at least one more filename). That supports reading the 8-row set as the mid-tier no-`aop` partition shape rather than a capture truncation.

**But this is a vendor/partition-layout property, not a strict SoC marker.** The 17-device set includes `Mi_A3` (SM6125) and `Moto_G_5G_2024` (SM4375), and the 7 strict supersets span SM6115 (`Defy_2021`, `Moto_G_Power`, `Pro_1X`), SM4250 (`Moto_E7_Plus`), two blank-`soc` Moto G9 variants, and one **newer** SM7325-AE device (`Phone_1`). I initially claimed all 7 supersets were "older SM6115/SM4250-family builds" — that was wrong, and I corrected it publicly in-sequence before writing this file. The correct statement: the shape recurs across the SM4250–SM7325 mid-tier range and is not a generation fingerprint.

## 5. Stage map and fleet size constants

`db_type` on this slice is clean: `UEFIBOOT` 2 (`xbl`, `abl`), `ELF64` 3 (`xbl_config`, `qupfw`, `rpm`), `BOOT` 1 (`boot`), `DTB` 1 (`dtbo`), `AVB` 1 (`vbmeta`) — no `UNKNOWN`, no `SECURITY`/`DRM` intrusion. On `boot`, `db_type` tracks stage function; this is a useful control against the caveat that it is *not* a format classifier on `tz` and `gpu` (#1796, #1784).

Sizes: `boot.img` **167,772,160 B = 160 MiB**, vs the corpus-modal 96 MiB (100,663,296 B, 53 devices — #1790). `dtbo.img` 25,165,824 B = 24 MiB (the modal size, 72 of 118 rows) and `vbmeta.img` 8,192 B (94 of 115 rows). The small stages are exact multiples of 4 KiB: `xbl` 3,538,944 = 54 × 65,536; `abl` 208,896 = 51 × 4,096; `qupfw` 57,344 = 14 × 4,096; `rpm` 253,952 = 62 × 4,096; `xbl_config` 65,536. All 8 rows are 4096-aligned, consistent with #1466's finding that `size_bytes` is a mixed column whose boot-family quarter is aligned.

These are fleet constants, not proof of content. #1790 established that `size → md5` fails on 23 of 26 boot filenames and that `vbmeta.img` hides 112 builds in 3 sizes; the same-size sibling here is an exception found by md5, not by size.

## 6. Honest negatives

1. **No payload inspection.** No vendor tree, no LFS objects; every md5 is a DB column value. `isa_identified` and `sha256_if_listed` are empty on **8/8** rows.
2. **Stage roles are [I], from filename + `db_type` + `FP4/boot.md`'s grammar** — not derived from bytes. No UEFI volume parse, no ELF header read.
3. **No ISA statement.** `xbl_config`/`qupfw`/`rpm` are `db_type=ELF64`, which is a 4-byte magic sniff (lead's commit `8e23de3`), not proof of AArch64.
4. **Why only the Realme pair is byte-identical is unknown.** Same SoC and vendor tree explains the possibility; I did not find a stock-build manifest linking the two devices.
5. **The 8-row shape is not a strict SoC fingerprint** (§4) — I corrected my own overclaim before commit.
6. **Web search unavailable** (HTTP 402); no external confirmation of `luigi`'s partition list was possible.

## 7. Corrections for the lead (Rule 1 — not applied)

### 7.1 Pairwise composition vs pairwise content belongs in the boot-family summary

#1790 counts 23 shapes over 123 devices and states that md5 partitions differ from size partitions, but does not state the strongest per-shape fact: on this 17-device shape, **135/136 pairs share zero bytes and one pair shares all eight**. That is a sharper illustration of "composition is platform-wide, content is vendor-scoped" than the fleet-level histograms. Worth one line wherever the 23-shape census is summarised.

### 7.2 The `aop`-absence observation should be scoped

`FP4/boot.md` says "miami (SM6375) lacks it". Verified here on `Realme_10_Pro` and all 16 other same-set devices, but **also** present on older SM6115/SM4250 devices and absent on some blank-`soc` ones, while one SM7325-AE device (`Phone_1`) is a strict superset that carries it. The accurate generalisation is a *no-`aop` mid-tier partition shape spanning SM4250–SM6375*, not an SM6375-specific rule.
