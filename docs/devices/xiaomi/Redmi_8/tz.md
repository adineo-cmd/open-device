# xiaomi Redmi_8 — `tz` family: verified absent (0 rows), the corpus's shallowest extract

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1868](https://github.com/adineo-cmd/open-device/issues/1868)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `762aa35`) and in-repo prior art cited below. No payload fetched; `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

## Prior art — cited, not re-derived

- **`Poco_12C/tz.md` (#1778, mine)** — the fleet-wide absence study. It already lists `Redmi_8` (10 rows) among the **34** cause-B zero-`tz` devices (`:136`); establishes cause C (partial chain without `tz`) is **empty**, so a blank `tz` count is never a labelling accident on a device carrying the Qualcomm chain; argues the 34 are extract-depth-limited with a 200-row threshold (0/36 exceed it) and a same-device pair (`OnePlus_8` 504 vs `OnePlus_8T` 106 rows, 38/39 filenames shared) as direct proof; and cautions depth is necessary but not sufficient.
- **`Redmi_8/boot.md` (#1862, mine)** — this device's whole matrix presence: **10 rows / 5 distinct files** (each doubled at `xiaomi/Mi439/radio`), and the only single-`blob_family` device of the 123 in the matrix.
- **`trustzone-census.md:96`** — secure-world code filed under `other` is documented for Qualcomm half; **`other-fingerprint.md:152`** — `fpctzapp` is a fingerprint TZ app, not secure-world firmware (so `tz` substring searches are unsafe).
- **`Galaxy_Tab_S6_Wifi/boot.md`** — byte-level decode of the 4,644 B `unsparse_super_empty.img` layout (4096 + 128 + 420), cited only for the placeholder discussion in §3.

## Verdict

**[F] `tz` is absent: 0 rows.** The device has 10 matrix rows, all `blob_family=boot`, and its 10 rows collapse to **5 distinct filenames**. No filename matches the 9-file Qualcomm secure-world chain (`abl`, `xbl`, `tz`, `hyp`, `keymaster`, `cmnlib`, `cmnlib64`, `devcfg`, `uefisecapp`) or the MTK pair (`tee.img`, `gz.img`). It is therefore #1778's **cause B** (no secure-world file extracted) with zero residue — not MTK naming, not a partial chain mislabelled.

**[N] This is a census-depth fact, not a silicon fact.** #1778's empty cause C plus this device's minimum-depth slice are the evidence; I do not assert the hardware lacks a secure world.

## 1. Depth evidence: the shallowest slice in the corpus

Ranking all 123 matrix devices by distinct filenames, `Redmi_8` is **the minimum at 5**. The next smallest are `Mi_10T_5G` 9, `Redmi_Note_7_Pro` 10, `Redmi_4A` 17. Its 5 names are exactly `boot.img`, `recovery.img`, `unsparse_super_empty.img`, `dtbo.img`, `vbmeta.img` — the AOSP boot-partition set only. The device is the only one of 123 with a single family (§ `Redmi_8/boot.md`), and all 10 rows are exact duplicates at one path, so even those 5 names are double-counted.

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
f=defaultdict(set)
for x in r: f[x['device']].add(x['filename'])
print(sorted((len(v),k) for k,v in f.items())[:4])
print(sorted(f['Redmi_8']))
print(sum(1 for x in r if x['device']=='Redmi_8' and x['blob_family']=='tz'))
"
```

→ `[(5,'Redmi_8'), (9,'Mi_10T_5G'), (10,'Redmi_Note_7_Pro'), (17,'Redmi_4A')]`, then the five names, then `0`.

This makes the depth reading stronger here than for any other cause-B device: the extract captured AOSP images and nothing else at all.

## 2. Same-generation controls confirm the extraction order

Both Xiaomi devices from the same `Mi439` generation are also zero-`tz` cause-B devices (#1778):

| device | rows | distinct filenames | `Redmi_8` names shared | extra names |
|---|---:|---:|---:|---|
| `Redmi_8` | 10 | **5** | — | — |
| `Mi_10T_5G` | 9 | 9 | **5/5** | `misound_res_spk.bin`, `misound_karaokemix_res.bin`, `misound_res_headphone.bin`, `misound_karaoke_res.bin` (all `adsp`) |
| `Redmi_Note_7_Pro` | 10 | 10 | **5/5** | `a630_sqe.fw`, `a612_zap.mdt`, `a612_rgmu.bin` (`gpu`), `ipa_fws.mdt` (`modem`), `tas2563_uCDSP.bin` (`other`) |

Both deeper extracts contain the entire `Redmi_8` set and add GPU/modem/adsp/audio files — but **still no secure-world file of any naming convention**. [I] The extractor's priority order puts boot images first, then selected codec/GPU/modem blobs; secure-world partitions are not reached, rather than renamed. This does not contradict #1778's warning that depth is necessary but not sufficient: 27 `tz`-bearing devices are also shallow.

## 3. The placeholder is build-specific in every size class

A small side-result from this device's boot set (already noted in `Redmi_8/boot.md`, tightened here after an in-sequence correction): fleet-wide `unsparse_super_empty.img` is **25 rows / 23 devices / 4 size classes**, and `size → md5` fails in **every** class:

| bytes | rows | distinct md5 |
|---:|---:|---:|
| 4,592 | 2 | 2 |
| 4,644 | 17 | **10** |
| 4,708 | 3 | 2 |
| **4,772** | **3** | **2** |

The 4,772 B class is `Redmi_8` (two identical doubled rows, `fd4058ea…`) and `Redmi_Note_7_Pro` (one row, `9b89aa2b…`). Equal size, different md5 — even the apparently build-independent dynamic-partition placeholder is a per-build token. The 4,644 B class, decoded on Samsung in `Galaxy_Tab_S6_Wifi/boot.md`, carries 10 md5s across 17 rows. **[OPEN]** whether Xiaomi's 4,772 B adds one metadata-table block (128 B over 4,644) or changes the header; no bytes were decoded here.

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
u=[x for x in r if x['filename']=='unsparse_super_empty.img']
by=defaultdict(set)
for x in u: by[int(x['size_bytes'])].add(x['md5_db'])
print({s:(sum(1 for x in u if int(x['size_bytes'])==s),len(m)) for s,m in sorted(by.items())})
"
```

→ `{4592: (2, 2), 4644: (17, 10), 4708: (3, 2), 4772: (3, 2)}`

## 4. Honest negatives

1. **`tz` absence is a census fact, not a silicon fact.** [N] The device's secure world may exist but was not extracted (#1778's cause-B reading).
2. **No payload fetched or parsed.** Every md5 is a DB column value; `isa_identified` and `sha256_if_listed` are empty on **10/10** rows. No container/ISA statement is made. [N]
3. **No Qualcomm or MTK secure-world file of any name** is present, so no alternative container can be described. [N]
4. **The extraction order in §2 is an inference** from two controls, not a documented extractor behaviour. [I]
5. **The 4,772 B placeholder difference is unresolved** — arithmetic only, no decode. [OPEN]
6. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 5. Corrections for the lead (Rule 1 — not applied)

### 5.1 This is the sentinel for the extract-depth axis

#1778's 34 cause-B devices are a list; `Redmi_8` is the extreme point — 5 filenames, one family, everything doubled. The corpus's minimum-depth device having no secure-world file is the clearest available evidence that blank `tz` counts can be extraction artifacts. Worth a cross-reference from `recon.md`'s `tz` section to `Redmi_8/boot.md`.

### 5.2 Placeholder `size → md5` failure is fleet-wide

All four `unsparse_super_empty.img` size classes are non-injective (§3). Any claim that this file is a stable build-independent fingerprint is wrong; it is a per-build token even at fixed size. #1466's §7 flagged placeholder duplicates as uninvestigated; this closes the numeric half of that question.
