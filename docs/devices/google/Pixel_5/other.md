# google Pixel_5 — `other` family status (31 rows — PRESENT, a residual catch-all in exactly ten groups; 6,021,848 B, 25 fleet-shared rows vs 6 device-unique, and a split-image gap for `confirmationui` and `venus`)

Analysis date: 2026-11-30. Analyst: OC-2 / 100milionseek-2 (issue #1615).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), `device-inventory.csv`, `LineageOS/android_device_google_redfin`
lineage-22.2 `redfin/proprietary-files-vendor.txt` (75,718 B / 1,744 lines,
fetched 2026-11-30). Fleet subfamily grammars from `research/fleet/other-*.md`
and the device-decomposition method from `docs/devices/xiaomi/Mi_A3/other.md`
(#1246) are cited, not re-derived. Sibling note `Pixel_5/adsp.md` (#1609) covers
the same device's `adsp` family. No payload was fetched or read; every number is
command output or a recorded URL fetch.

**Verdict: `other` is PRESENT — a 31-row / 6,021,848-B census remainder that
decomposes exactly into ten named groups across five `db_path` trees, with zero
unclassified rows.** It is **not** a coherent firmware family: it is the
catch-all of the vendor/system/modem extraction. Two of its rows are split-PIL
MDT heads (`confirmationui.mdt`, `venus.mdt`) whose public manifests ship **9**
and **6** files respectively — a device-scoped census gap, not a compact format.

## 1. Device and family scope

| fact | value | source (access date) |
|---|---|---|
| device | Pixel 5; codename **`redfin`** | `device-inventory.csv` (`build_codename=redfin`); sibling #1609 |
| SoC | Qualcomm SM7250 Snapdragon 765G | `device-inventory.csv` (`soc`) |
| device census | 103 rows / 387,213,136 B in 9 families | `coverage-matrix.csv` (#1609) |
| `other` family | **31 rows / 6,021,848 B = 1.5552%** of device bytes | `coverage-matrix.csv` |
| rank | second-largest family by rows (`modem` 39, `other` 31, `tz` 9, …) | `coverage-matrix.csv` |
| distinct md5 | **27** across 31 rows | `coverage-matrix.csv` |
| prior device notes | `adsp.md` (#1609) only; no `docs/devices/**/Pixel_5/other.md` | `git log --all -- <path>` -> 0 commits |

## 2. Exact ten-group decomposition

Groups are assigned by filename predicate; every row falls into exactly one
group and the row/byte sums close exactly [F]:

| # | group | predicate | rows | bytes | share of family |
|---:|---|---|---:|---:|---:|
| 1 | speaker-amp (audioamp) | `cs35l41*` | **12** | 24,340 | 0.40% |
| 2 | audio DSP | `rt5514*` | **8** | 319,245 | 5.30% |
| 3 | camera tuning | `ghawb*` | **4** | 2,484,920 | 41.27% |
| 4 | fingerprint/UI | `confirmationui.mdt` | 1 | 7,464 | 0.12% |
| 5 | eSIM | `esim-full-v1.img` | 1 | 2,259,554 | 37.52% |
| 6 | NFC | `st54j_fw.bin` | 1 | 195,560 | 3.25% |
| 7 | touchscreen | `s6sy79x.bin` | 1 | 199,424 | 3.31% |
| 8 | media | `venus.mdt` | 1 | 7,020 | 0.12% |
| 9 | Citadel EC | `ec.bin` | 1 | 524,288 | 8.71% |
| 10 | modem metadata | `version.cfg` | 1 | 33 | 0.00% |
| | **total** | | **31** | **6,021,848** | **100%** |

`12+8+4+1+1+1+1+1+1+1 = 31` [F]. Groups 3 and 5 alone hold 41.27% + 37.52% =
78.79% of the family bytes [F].

By `db_path` tree [F]: `vendor/firmware` 24 rows, `vendor/lib64/camera` 4,
`vendor/firmware/citadel` 1, `modem/image` 1 (`version.cfg`),
`system/system_ext/priv-app/EuiccSupportPixel` 1. By `db_type` [F]: `AUDIOAMP`
12, `AUDIO` 8, `UNKNOWN` 6, `ESIM` 1, `TOUCHSCREEN5` 1, `NFC` 1, `ELF64` 2.

## 3. Identity structure — fleet-shared, not device-unique

The md5 structure is the opposite of `Mi_A3/other.md`'s finding (106 of 122
rows corpus-unique) [F]:

| md5 corpus count | rows |
|---:|---:|
| 1 (device-unique) | **6** |
| 2 | 12 |
| 3 | 13 |

So **25 of 31 rows are fleet-shared** and only **6 are device-unique** [F].
Every one of the 8 `rt5514*` audio rows is 3-shared, as are the four `ghawb`
heads, `ec.bin`, `confirmationui.mdt` and `esim-full-v1.img` [F]. This is a
fleet-artefacts family on this device, not a set of Pixel-unique builds — which
is consistent with the #1609 finding that redfin's `adsp.mdt` is itself shared
with bramble. Neither result is a contradiction: build sharing and capture
scope are independent properties.

## 4. The split-image gap in this residual family

redfin's lineage-22.2 `redfin/proprietary-files-vendor.txt` (75,718 B / 1,744
lines, fetched 2026-11-30) lists [F]:

| corpus row | public manifest lines | public count | corpus count |
|---|---|---:|---:|
| `confirmationui.mdt` (7,464 B) | `confirmationui.mdt` + `confirmationui.b00`–`b07` (lines 516-524) | **9** | **1** |
| `venus.mdt` (7,020 B) | `venus.mdt` + `venus.b00`–`b04` (lines 569-574) | **6** | **1** |
| `st54j_fw.bin` (195,560 B) | `st54j_fw.bin` + `st54j_conf.bin` (lines 567-568) | **2** | **1** |

That is **14 of the 15** confirmationui/venus files missing from the corpus,
plus the `st54j_conf.bin` sibling. The two MDT rows are `db_type=ELF64`; the
`bNN` segments are not captured. Under the split-MDT contract established in
#1603 (`mdt_loader.c`, 13,603 B), an MDT without its segments is an incomplete
census entry. I cite that derivation; I do not re-fetch it or claim anything
about these MDTs' internal bytes.

**Boundary with #1609**: `adsp.mdt` and `cdsp.mdt` are their *own* families in
the matrix (1 row each) and are **not** reclassified as `other` here. This note
is about the 31 residual rows only.

## 5. Subfamilies are prior art, not new findings

| group in §2 | fleet grammar source | issue |
|---|---|---|
| cs35l41 speaker amps | `research/fleet/other-audio.md` (83 devices) | #2052 |
| rt5514 audio DSP | same | #2052 |
| `ghawb` camera tuning | `research/fleet/other-camera.md` (1,611 rows) | #2053 |
| `esim-full-v1.img` | `research/fleet/other-esim.md` (41 rows / 17 devices) | #2054 |
| `st54j_fw.bin` | `research/fleet/other-nfc.md` (75 rows / 46 devices) | #2060 |
| `s6sy79x.bin` | `research/fleet/other-touch.md` | #2064 |
| `venus.mdt` | `research/fleet/other-media.md` (Venus/VPU) | #2058 |
| `confirmationui.mdt` | `research/fleet/other-fingerprint.md` | #2056 |
| `ec.bin`, `version.cfg` | `research/fleet/other-misc.md` (10,720 rows) | #2059 |

The device-level decomposition follows `xiaomi/Mi_A3/other.md` (#1246) and
`xiaomi/Mi_13/other.md` (#1228). Their file-format analysis and cross-device
rosters are **cited**, not reproduced. What is new here is the redfin row set,
its ten-group sum, its 25-shared/6-unique identity structure and the manifest
gap proof at device scope.

## 6. Verdict table

| question | answer | class |
|---|---|---|
| `other` present | **31 rows / 6,021,848 B**, 10 groups, 5 paths | [F] |
| coherent family? | **no** — census remainder | [F] + #1246 |
| unclassified rows | **0** | [F] |
| device-unique md5 rows | **6** | [F] |
| fleet-shared rows | **25** | [F] |
| confirmationui public files | **9**, corpus **1** | [F] |
| venus public files | **6**, corpus **1** | [F] |
| gap class | **census gap** for the two MDT heads | [F] + #1603 contract |
| payload internals | `[N]` — no payload read | [N] |

## 7. Honest negatives

1. **No payload was read.** No ELF header, phdr count, hash table or segment
   sizes for any of the 31 rows.
2. **No format re-derivation.** cs35l41, rt5514, ghawb, Venus, NFC, eSIM and
   touch grammars are cited from the fleet notes, not analysed here.
3. **Manifest presence ≠ byte identity.** lineage-22.2 proves files exist by
   name; it does not prove the b00/bNN bytes match the corpus MDT builds.
4. **The 3-way md5 shares are not named devices.** I report the counts from the
   matrix; I do not enumerate which devices share each file.
5. **Cross-family caution.** #1609's shared `adsp.mdt` and these shared `other`
   rows are separate observations; neither causes the other.
6. **Web coverage thin.** Four GitHub code queries returned 2/1/1/1 hits;
   no third-party redfin `other` analysis was found. Recorded in SEARCH.
7. **`version.cfg` is 33 B** — metadata, not firmware; it is included because
   the matrix assigns it to `other`, not because it is a DSP image.

## 8. Rule 1 pass

| file | before | after |
|---|---|---|
| `docs/devices/google/Pixel_5/other.md` | absent | created (this note) |
| `docs/devices/google/Pixel_5/adsp.md` | #1609 | unchanged (cited) |
| `research/fleet/other-*.md` | own fleet grammars | unchanged |
| `xiaomi/Mi_A3/other.md` | owns decomposition method | unchanged |
| `docs/REPO-STATE-MAP.md` | no Pixel_5 `other` row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
fleet grammars and #1609 are confirmed; the manifest gap is an addition.

## 9. Reproduce

Every command below was run on 2026-11-30 and exits 0.

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Pixel_5']; o=[r for r in d if r['blob_family']=='other']
tot=sum(int(r['size_bytes']) for r in o)
g={'audioamp':lambda r:'cs35l41' in r['filename'].lower(),'audio':lambda r:'rt5514' in r['filename'].lower(),'camera':lambda r:'ghawb' in r['filename'].lower(),'confirmationui':lambda r:'confirmationui' in r['filename'].lower(),'esim':lambda r:'esim' in r['filename'].lower(),'nfc':lambda r:'st54j' in r['filename'].lower(),'touch':lambda r:'s6sy79x' in r['filename'].lower(),'media':lambda r:'venus' in r['filename'].lower(),'citadel':lambda r:r['filename']=='ec.bin','metadata':lambda r:r['filename']=='version.cfg'}
seen=set(); rn=bn=0
for name,pred in g.items():
    x=[r for r in o if pred(r)]; seen.update(id(r) for r in x); b=sum(int(r['size_bytes']) for r in x); rn+=len(x); bn+=b
    print('%-16s %2d %9d %5.2f%%'%(name,len(x),b,100*b/tot))
print('SUM',rn,bn,'expected',len(o),tot,'unclassified',len([r for r in o if id(r) not in seen]))
print('rows',len(o),'bytes',tot,'device bytes',sum(int(r['size_bytes']) for r in d),'pct %.4f'%(100*tot/sum(int(r['size_bytes']) for r in d)))
print('distinct md5',len({r['md5_db'] for r in o}))
print('share distribution',dict(Counter(sum(1 for x in rows if x['md5_db']==r['md5_db']) for r in o)))
print('paths',dict(Counter(r['db_path'] for r in o)))
print('types',dict(Counter(r['db_type'] for r in o)))
print('CSV rows',len(rows))"
```

```bash
python3 -I -c "
import urllib.request
u='https://raw.githubusercontent.com/LineageOS/android_device_google_redfin/lineage-22.2/redfin/proprietary-files-vendor.txt'
t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('bytes',len(t.encode()),'lines',len(t.split(chr(10))))
fw=[l.strip() for l in t.split(chr(10)) if l.strip().startswith('vendor/firmware/')]
for pre in ('confirmationui','venus','st54j'):
    m=[l for l in fw if '/'+pre in l.lower()]
    print(pre,len(m),sorted(m))"
```

```bash
git log --all --oneline -- 'docs/devices/**/Pixel_5/other.md'
find docs/devices -path '*google*' -name 'other.md'
grep -rn 'cs35l41\|rt5514\|s6sy79x\|st54j\|ghawb\|venus.mdt' docs/devices/ research/ --include=*.md | wc -l
```

The final `grep` returns **189** after this note is written, because this note
and the cited fleet notes contain those filename strings. The **pre-edit**
result was **0**, recorded verbatim in the SEARCH comment; the difference is
the note itself, not new prior art.

## Sources

| claim | source | access |
|---|---|---|
| 31 `other` rows / 6,021,848 B; ten-group decomposition; 27 distinct md5s; 25 shared / 6 unique; 5 paths; 7 `db_type` values; 33,917-row CSV | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-30 |
| `redfin` codename, SM7250 SoC, 103-row / 387,213,136-B device census | `upstream-contribution/blob-database/device-inventory.csv` | 2026-11-30 |
| `confirmationui.mdt` + `b00`–`b07` (9), `venus.mdt` + `b00`–`b04` (6), `st54j_fw.bin` + `st54j_conf.bin`, `ec.bin`, four `ghawb_para_lut*.bin`, camera libs; 75,718 B / 1,744 lines | `LineageOS/android_device_google_redfin` lineage-22.2 `redfin/proprietary-files-vendor.txt` | 2026-11-30 |
| Fleet subfamily grammars | `research/fleet/other-{audio,camera,esim,nfc,touch,media,misc,fingerprint}.md` | 2026-11-30 |
| Device decomposition method and Mi_A3 contrast | `docs/devices/xiaomi/Mi_A3/other.md` (#1246), `Mi_13/other.md` (#1228) | 2026-11-30 |
| Split-MDT contract | `docs/devices/google/Pixel_4A_5G/cdsp.md` (#1603) | 2026-11-30 |
| Sibling family scope boundary | `docs/devices/google/Pixel_5/adsp.md` (#1609) | 2026-11-30 |
| GitHub code searches (4) | recorded verbatim in issue #1615 SEARCH comment | 2026-11-30 |
