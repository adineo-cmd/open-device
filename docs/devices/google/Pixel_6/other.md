# google Pixel_6 — `other` family status (25 rows — PRESENT, a generation-dependent residual in exactly ten groups; 25,260,628 B, 25/25 distinct md5s, 16-shared dauntless EC images, and a raviole-manifest `.wmfw` gap)

Analysis date: 2026-11-30. Analyst: OC-2 / 100milionseek-2 (issue #1633).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), `device-inventory.csv`, `LineageOS/android_device_google_raviole`
lineage-22.2 `oriole/proprietary-files-vendor.txt` (89,721 B / 1,383 lines,
fetched 2026-11-30 — reached via `android_device_google_oriole`'s
`lineage.dependencies`). The ten-group decomposition method comes from
`docs/devices/google/Pixel_5/other.md` (#1615, last session) and
`xiaomi/Mi_A3/other.md` (#1246); fleet subfamily grammars from
`research/fleet/other-*.md`. All are cited, not re-derived. No payload was
fetched or read; every number is command output or a recorded URL fetch.

**Verdict: `other` is PRESENT — a 25-row / 25,260,628-B census remainder
(7.8566% of the device census) that decomposes exactly into ten groups across
six `db_path` trees with zero unclassified rows.** Its composition is radically
different from the Snapdragon Pixel family in #1615: radio bootloader images,
AOC, dauntless EC and Edge TPU replace fingerprint/venus MDTs, and no row has a
duplicate md5 within the device. This is direct evidence that the `other`
bucket is **generation-dependent**, not a coherent firmware family.

## 1. Device and family scope

| fact | value | source (access date) |
|---|---|---|
| device | Pixel 6; codename **`oriole`** | `device-inventory.csv` (`build_codename=oriole`) |
| SoC | Google Tensor G1 | `device-inventory.csv` (`soc`) |
| device census | **37 rows / 321,519,223 B** in 5 families | `coverage-matrix.csv`; `device-inventory.csv` |
| family split | `other` **25**, `boot` 8, `modem` 2, `tz` 1, `wifi` 1 | `coverage-matrix.csv` |
| `other` bytes | **25,260,628 B = 7.8566%** of device bytes | `coverage-matrix.csv` |
| distinct md5 | **25 of 25** — zero internal duplication | `coverage-matrix.csv` |
| prior device notes | **none** — no `docs/devices/**/Pixel_6/other.md` | `git log --all -- <path>` -> 0; `grep 'Pixel_6\|oriole' docs research` -> 0 |

The `other` family is the **dominant** family by rows on this device, and the
device has only 5 families (versus redfin's 9 in #1615). That is a consequence
of the Tensor platform's different extraction set, not a census failure.

## 2. Exact ten-group decomposition

Groups are assigned by filename/path predicate; every row falls in exactly one
group and both sums close exactly [F]:

| # | group | predicate | rows | bytes | share |
|---:|---|---|---:|---:|---:|
| 1 | radio bootloader | `db_path` ends `/radio` | **3** | 4,689,920 | 18.57% |
| 2 | eSIM | `esim*` | **4** | 290,934 | 1.15% |
| 3 | CHRE log DB | `libchre_log_database.bin` | 1 | 24,762 | 0.10% |
| 4 | speaker amp A | `cs35l41*` | **6** | 16,116 | 0.06% |
| 5 | speaker amp B | `cs40l*` | **4** | 1,192 | 0.00% |
| 6 | AOC | `aoc.bin` | 1 | **15,158,976** | **60.01%** |
| 7 | media codec | `mfc_fw.bin` | 1 | 720,024 | 2.85% |
| 8 | NFC | `st54j_fw.bin` | 1 | 219,952 | 0.87% |
| 9 | dauntless EC | path contains `dauntless` | **3** | 3,145,728 | 12.45% |
| 10 | Edge TPU | `edgetpu-abrolhos.fw` | 1 | 993,024 | 3.93% |
| | **total** | | **25** | **25,260,628** | **100%** |

`3+4+1+6+4+1+1+1+3+1 = 25` [F]. `aoc.bin` alone is 60.01% of the family
bytes — unlike #1615, where camera tuning + eSIM held 78.79%. The three
dauntless EC images are each **1,048,576 B = exactly 1 MiB** [F].

By `db_path` tree [F]: `vendor/firmware` 13, `system/.../EuiccSupportPixel` 4,
`radio` 3, `vendor/firmware/dauntless` 3, `vendor/firmware/google` 1,
`vendor/etc/chre` 1. By `db_type` [F]: `AUDIOAMP` 10, `UNKNOWN` 9, `ESIM` 4,
`TOUCHSCREEN` 1, `NFC` 1. Note `db_type=TOUCHSCREEN` for `aoc.bin` — the label
is a corpus classification, not a claim about the file's function.

## 3. Identity structure

All 25 rows have a **distinct md5** [F] — no internal byte duplication, unlike
#1615's 27 distinct md5s in 31 rows. md5 corpus-count distribution [F]:

| corpus count | rows |
|---:|---:|
| 1 (device-unique) | 6 |
| 2 | 9 |
| 3 | 5 |
| 7 | 2 |
| **16** | **3** |

The three dauntless EC images (`d3m2.ec.bin`, `evt.ec.bin`, `proto11.ec.bin`)
are each **16-shared** — a much wider fleet footprint than #1615's uniformly
2/3-shared rows. `cs40l25a_clab.bin` and `st54j_fw.bin` are 7-shared [F]. Six
rows are device-unique: all six `cs35l41*` speaker-amp files [F]. So the
Tensor-era device-specific rows are confined to one audio subfamily while the
large EC images are fleet constants.

## 4. Generation contrast with #1615

| | Pixel_5 / `redfin` (#1615) | **Pixel_6 / `oriole`** |
|---|---|---|
| SoC | SM7250 Snapdragon 765G | Google Tensor G1 |
| device families | 9 | **5** |
| `other` rows / bytes | 31 / 6,021,848 B | **25 / 25,260,628 B** |
| share of device bytes | 1.5552% | **7.8566%** |
| dominant group | camera tuning + eSIM (78.79%) | **AOC (60.01%)** |
| split-PIL heads in `other` | confirmationui, venus | **none** |
| radio images | `version.cfg` only (33 B) | **bl2/ldfw/pbl (4,689,920 B)** |
| distinct md5 | 27 / 31 | **25 / 25** |
| widest md5 share | 3 | **16** |

This is the substantive result: the `other` bucket's **composition follows the
platform generation**. #1615's method generalizes; its contents do not.

## 5. The manifest gap — `.wmfw` siblings

`android_device_google_oriole` lineage-22.2 has no proprietary manifest; its
`lineage.dependencies` points at `android_device_google_raviole`, whose
`oriole/proprietary-files-vendor.txt` (89,721 B / 1,383 lines, fetched
2026-11-30) lists [F]:

- `vendor/firmware/cs40l25a_cal.wmfw`, `cs40l25a_clab.wmfw`,
  `cs40l25a_par.wmfw` — corpus has the three `.bin` files but **0 `.wmfw`** [F].
- `vendor/firmware/st54j_conf.bin` — corpus has `st54j_fw.bin` but not the
  config sibling [F].
- Confirms corpus-present names: `aoc.bin`, `cs40l20.bin`,
  `cs40l25a_{cal,clab,par}.bin`, `dauntless/{d3m2,evt,proto11}.ec.bin`,
  `google/edgetpu-abrolhos.fw`, `mfc_fw.bin`, `st54j_fw.bin` [F].

That is **4 named device-scoped manifest files with zero corpus rows**. It is a
capture-scope gap of the same kind #1615 documented for confirmationui/venus,
but here the missing siblings are `.wmfw` container companions rather than
split-PIL segments — I do not apply the `mdt_loader` contract to them.

## 6. Verdict table

| question | answer | class |
|---|---|---|
| `other` present | **25 rows / 25,260,628 B**, 10 groups, 6 paths | [F] |
| coherent family? | **no** — generation-dependent census remainder | [F] + #1246/#1615 |
| unclassified rows | **0** | [F] |
| distinct md5 | **25 of 25** | [F] |
| widest share | **16** (three dauntless EC images) | [F] |
| `.wmfw` siblings in corpus | **0** (manifest lists 3) | [F] |
| `st54j_conf.bin` in corpus | **no** (manifest lists it) | [F] |
| payload internals | `[N]` — no payload read | [N] |

## 7. Honest negatives

1. **No payload was read.** No ELF header, phdr count or segment sizes for any
   of the 25 rows.
2. **No format re-derivation.** AOC, dauntless EC, Edge TPU, cs40l and MFC are
   described by name/path only; I do not infer their internal grammar.
3. **`db_type=TOUCHSCREEN` for `aoc.bin`** is a corpus label; I do not treat it
   as a functional claim.
4. **Manifest presence ≠ byte identity.** lineage-22.2 proves names, not that
   the `.bin` bytes match the matrix rows' builds.
5. **The `.wmfw` gap is not a split-MDT case.** #1603's `mdt_loader` contract
   does not apply; I do not misuse it here.
6. **The 16-way md5 shares are not enumerated to named devices** — only counted
   from the matrix.
7. **Web coverage thin.** Four GitHub code queries on the oriole tree returned
   0 each; the manifest was found by following `lineage.dependencies`. No
   third-party Pixel_6 `other` analysis was found. Recorded in SEARCH.
8. **Process note.** The CLAIM body's timestamp `10:35:00Z` was a transcription
   error; API `created_at` is `05:25:14Z`, disclosed in SEARCH.

## 8. Rule 1 pass

| file | before | after |
|---|---|---|
| `docs/devices/google/Pixel_6/other.md` | absent | created (this note) |
| `docs/devices/google/Pixel_5/other.md` | #1615 | unchanged (cited) |
| `research/fleet/other-*.md` | own grammars | unchanged |
| `xiaomi/Mi_A3/other.md` | owns decomposition method | unchanged |
| `docs/REPO-STATE-MAP.md` | no Pixel_6 `other` row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
#1615 and the fleet notes are confirmed; the generation contrast is an
addition.

## 9. Reproduce

Every command below was run on 2026-11-30 and exits 0.

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Pixel_6']; o=[r for r in d if r['blob_family']=='other']
tot=sum(int(r['size_bytes']) for r in o)
g={'radio':lambda r:r['db_path'].endswith('/radio'),'esim':lambda r:'esim' in r['filename'].lower(),'chre':lambda r:'chre' in r['filename'].lower(),'cs35l41':lambda r:'cs35l41' in r['filename'].lower(),'cs40l':lambda r:'cs40l' in r['filename'].lower(),'aoc':lambda r:r['filename']=='aoc.bin','mfc':lambda r:r['filename']=='mfc_fw.bin','nfc':lambda r:'st54j' in r['filename'].lower(),'dauntless':lambda r:'dauntless' in r['db_path'],'edgetpu':lambda r:'edgetpu' in r['filename'].lower()}
seen=set(); rn=bn=0
for name,pred in g.items():
    x=[r for r in o if pred(r)]; seen.update(id(r) for r in x); b=sum(int(r['size_bytes']) for r in x); rn+=len(x); bn+=b
    print('%-12s %2d %9d %6.2f%%'%(name,len(x),b,100*b/tot))
print('SUM',rn,bn,'UNCLASSIFIED',len([r for r in o if id(r) not in seen]),'expected',len(o),tot)
print('device rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d),'pct %.4f'%(100*tot/sum(int(r['size_bytes']) for r in d)))
print('families',dict(Counter(r['blob_family'] for r in d)))
print('distinct md5',len({r['md5_db'] for r in o}))
print('share distribution',dict(Counter(sum(1 for x in rows if x['md5_db']==r['md5_db']) for r in o)))
print('paths',dict(Counter(r['db_path'] for r in o)))
print('types',dict(Counter(r['db_type'] for r in o)))
print('CSV rows',len(rows))"
```

```bash
python3 -I -c "
import urllib.request
u='https://raw.githubusercontent.com/LineageOS/android_device_google_raviole/lineage-22.2/oriole/proprietary-files-vendor.txt'
t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('bytes',len(t.encode()),'lines',len(t.split(chr(10))))
for k in ('.wmfw','st54j_conf.bin','aoc.bin','edgetpu-abrolhos.fw','dauntless/d3m2.ec.bin'):
    print(k,len([l for l in t.split(chr(10)) if k in l]))
u2='https://raw.githubusercontent.com/LineageOS/android_device_google_oriole/lineage-22.2/lineage.dependencies'
s=urllib.request.urlopen(urllib.request.Request(u2,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('dependencies raviole:', 'android_device_google_raviole' in s)"
```

```bash
git log --all --oneline -- 'docs/devices/**/Pixel_6/other.md'
find docs/devices/google -name other.md
grep -rn 'cs40l25a\|d3m2.ec\|edgetpu-abrolhos\|mfc_fw.bin\|aoc.bin\|esim-full-ofl' docs/devices/ research/ --include=*.md | wc -l
```

The final `grep` returns **nonzero after this note is written**, because this
note names those files. The **pre-edit** result was **0**, recorded verbatim in
the SEARCH comment; the difference is the note itself, not new prior art.

## Sources

| claim | source | access |
|---|---|---|
| 25 `other` rows / 25,260,628 B; ten-group decomposition; 25/25 distinct md5s; share distribution incl. 3×16; 6 paths; 5 `db_type` values; 37-row / 321,519,223-B device census; 33,917-row CSV | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-30 |
| `oriole` codename, Tensor G1 SoC, 37-row / 321,519,223-B inventory | `upstream-contribution/blob-database/device-inventory.csv` | 2026-11-30 |
| `.wmfw` siblings, `st54j_conf.bin`, corpus-present firmware names; 89,721 B / 1,383 lines | `LineageOS/android_device_google_raviole` lineage-22.2 `oriole/proprietary-files-vendor.txt` | 2026-11-30 |
| Manifest routing via dependency | `LineageOS/android_device_google_oriole` lineage-22.2 `lineage.dependencies` | 2026-11-30 |
| Decomposition method and generation contrast | `docs/devices/google/Pixel_5/other.md` (#1615), `xiaomi/Mi_A3/other.md` (#1246) | 2026-11-30 |
| Fleet subfamily grammars | `research/fleet/other-*.md` | 2026-11-30 |
| GitHub code searches (4) | recorded verbatim in issue #1633 SEARCH comment | 2026-11-30 |
