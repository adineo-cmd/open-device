# google Pixel_4A_5G — `cdsp` family status (1 row — MDT-only census gap)

Analysis date: 2026-11-29. Analyst: OC-2 / 100milionseek-2 (issue #1603).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), `device-inventory.csv`, the `/e/OS`-style public LineageOS device tree
`android_device_google_bramble` lineage-22.2 (fetched 2026-11-29), the
[LineageOS wiki page for `bramble`](https://wiki.lineageos.org/devices/bramble/)
(fetched 2026-11-29), and `torvalds/linux`
`drivers/soc/qcom/mdt_loader.c` (fetched 2026-11-29). No payload was fetched or
read; every number is command output or a recorded URL fetch.

**Verdict: the `cdsp` family is a single `cdsp.mdt` row — a CENSUS GAP, not a
compact grammar and not a device absence.** The public bramble vendor tree
lists `cdsp.mdt`, `cdsp.b00`–`b12` and `cdspr.jsn` (15 firmware lines), while
the corpus captured only the MDT. The loader contract explains the shape: a
split-MDT image needs its `bNN` segment siblings, and none are in the corpus.

## 1. Device identity and census scope

| fact | value | source (access date) |
|---|---|---|
| device | Pixel 4a 5G; codename **`bramble`** | `device-inventory.csv` (`build_codename=bramble`); LineageOS wiki (2026-11-29) |
| SoC | Qualcomm SM7250 Snapdragon 765G | `device-inventory.csv` (`soc`, from `builds.csv`); LineageOS wiki (2026-11-29) |
| architecture / GPU | `arm64`; Adreno 620 | LineageOS wiki (2026-11-29) |
| released | October 2020 | LineageOS wiki (2026-11-29) |
| device census | **105 rows / 387,070,176 B** in 9 families | `coverage-matrix.csv`; `device-inventory.csv` (`blob_rows_devices_sql=105`, `total_bytes_devices_sql=387070176`) |
| family split | `modem` 39, `other` 31, `tz` 9, `boot` 8, `gpu` 8, `wifi` 6, `bt` 2, `adsp` 1, **`cdsp` 1** | `coverage-matrix.csv` |
| extract status | `extract_status_22.2=completes` | `device-inventory.csv` |
| prior device notes | **none** — no `docs/devices/**/Pixel_4A_5G/` directory | `find docs/devices -iname '*Pixel_4A*'`, `git log --all -- <path>` -> 0 commits |

The `completes` status matters: this is not a device whose whole extract failed.
The CDSP omission is selective — one family out of nine — which is why a
public vendor manifest can identify it precisely.

## 2. The single row

All fields verified by command output [F]:

| file | bytes | md5 (prefix) | `db_type` | `db_path` | priority | `interface_documented` | `isa_identified` |
|---|---:|---|---|---|---|---|---|
| `cdsp.mdt` | **7,660** | `c30913a478b5…` | `COMPUTE` | `google/bramble/vendor/firmware` | P3 | `n` | blank |

- The md5 occurs **exactly once** across all 33,917 rows [F] — this is a
  per-build Pixel file, not a fleet-shared MDT.
- No `cdsp.bNN`, no `cdspr.jsn` and no other `cdsp`-named row exists for this
  device in the matrix [F].
- `isa_identified` is blank, unlike FP6's `QDSP6 / Hexagon` on its `cdsp.mdt`
  [F]. No ISA is claimed from metadata.

## 3. Why this is a gap: the public tree lists 15 firmware files

`LineageOS/android_device_google_bramble` lineage-22.2
`bramble/proprietary-files-vendor.txt` (75,529 B / 1,741 lines, fetched
2026-11-29) contains these **cdsp firmware lines** [F]:

```
vendor/firmware/cdsp.mdt
vendor/firmware/cdsp.b00     ...     vendor/firmware/cdsp.b12
vendor/firmware/cdspr.jsn
```

That is `1 + 13 + 1 = 15` firmware files (the tree also lists user-space CDSP
pieces: `vendor/bin/cdsprpcd`, `vendor/dsp/cdsp/*` libraries and
`vendor/etc/init/vendor.qti.cdsprpc-service.rc`). The corpus has **1 of the
15** firmware files [F]. The missing set is exactly the split segments and the
JSON manifest.

This is the device-scoped contribution: `Moto_G200/cdsp.md:90`,
`Moto_G42/cdsp.md:78`, `Moto_G32/cdsp.md:95` and `Moto_G82_5G/cdsp.md:77`
already cite the 1-row Pixel trio as a contrast (from #1270/#1288), but none
names what the bramble tree actually ships. Here the gap is not inferred from
a row-count distribution — it is demonstrated against this device's public
vendor manifest.

## 4. Why MDT-only is a split-image gap, not a compact grammar

`torvalds/linux` `drivers/soc/qcom/mdt_loader.c` (13,603 B, fetched
2026-11-29) implements the public Qualcomm split-MDT loader: it reads ELF
program headers from the `.mdt` file and loads each segment from a sibling
`.bNN` file, using the segment's `p_filesz` [F]. The source contains 16
`p_filesz` references and 33 `segment` references [F].

Under that contract a `cdsp.mdt` without `bNN` siblings is **not** a complete
standalone firmware: the MDT is metadata plus hashes, and the payload lives in
the segments. So the corpus row records the header bucket only. This is
public-source format reasoning [F], not a claim about bramble's actual MDT
bytes — which I never read. It also distinguishes this case from an
`isa_identified=QDSP6 / Hexagon` row such as FP6's, where the matrix itself
records an identified core.

The three 1-row devices all have a **7,660-B** `cdsp.mdt` but **different
md5s** and different codenames [F]:

| device | codename | md5 prefix | path |
|---|---|---|---|
| Pixel_4A_5G | `bramble` | `c30913a478b5…` | `google/bramble/vendor/firmware` |
| Pixel_5 | `redfin` | `7907bd5ee76a…` | `google/redfin/vendor/firmware` |
| Pixel_5A | `barbet` | `47d86aca0050…` | `google/barbet/vendor/firmware` |

They share a size, not a build. The other two devices are cited from the
corpus and from `Mi_13_Pro/cdsp.md:73`; I do not analyse them here.

## 5. Corpus distribution — confirmed prior art

The cdsp family has **940 rows across 63 devices** [F]. Per-device row counts
from `Mi_13_Pro/cdsp.md:73`, re-verified this session [F]:

| rows/device | devices |
|---:|---:|
| 1 | **3** |
| 11 | 11 |
| 12 | 19 |
| 18 | 8 |
| 19 | 9 |
| 21 | 13 |

`3+11+19+8+9+13 = 63` [F]. bramble is in the 1-row class. The 11/12/18/19/21
row classes correspond to the complete split grammars described in that note;
I cite them and do not re-derive the phdr arithmetic.

## 6. Verdict table

| question | answer | class |
|---|---|---|
| cdsp present | **1 row**, `cdsp.mdt` 7,660 B | [F] |
| md5 corpus count | **1** — device-specific build | [F] |
| split segments in corpus | **0** (`b00`–`b12` absent) | [F] |
| public tree firmware lines | **15** (mdt + 13 segments + jsn) | [F] |
| gap vs complete grammar | **census gap**, not compact grammar | [F] + cited loader contract |
| extract status | `completes` — selective, not whole-device failure | [F] |
| ISA | `[OPEN]` — `isa_identified` blank | [N] |
| ELF/phdr internals | `[N]` — no payload read | [N] |
| hardware DSP absence | **not claimed** — public tree ships CDSP libraries | [N] |

## 7. Honest negatives

1. **No payload was read.** No ELF header, phdr count, hash table or segment
   sizes for bramble's `cdsp.mdt`.
2. **ISA `[OPEN]`.** Blank `isa_identified`; SM7250's CDSP core cannot be
   named from metadata alone.
3. **The gap is corpus-specific.** The public tree proves CDSP firmware and
   libraries ship for this device; I do not claim the hardware lacks a DSP.
4. **The LineageOS tree is lineage-22.2**, not necessarily the exact build
   that produced this corpus extract. It proves file presence by name, not
   byte identity with the 7,660-B matrix row.
5. **The three 1-row devices are not merged.** Same size, different md5s and
   codenames; Pixel_5/5A are cited, not analysed.
6. **The loader contract is device-agnostic.** It explains the shape of a
   split MDT; it does not prove this specific file's internal grammar.
7. **Web searches were thin.** Three DuckDuckGo queries returned no results;
   the GitHub code search and direct wiki/vendor-tree fetches supplied the
   evidence. Recorded verbatim in the SEARCH comment.

## 8. Rule 1 pass

| file | before | after |
|---|---|---|
| `docs/devices/google/Pixel_4A_5G/cdsp.md` | absent (no device dir) | created (this note) |
| `docs/devices/motorola/Moto_G200/cdsp.md` | cites Pixel 1-row gap | unchanged |
| `docs/devices/xiaomi/Mi_13_Pro/cdsp.md` | owns distribution/grammar | unchanged |
| `docs/REPO-STATE-MAP.md` | no Pixel cdsp row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
I confirm the existing 1-row-gap claims rather than contradict them. One
source-field nuance is recorded in §1 (`extract_status_22.2=completes`): the
gap is selective, not a failed extraction — an addition, not a correction.

## 9. Reproduce

Every command below was run on 2026-11-29 and exits 0.

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Pixel_4A_5G']; c=[r for r in d if r['blob_family']=='cdsp']
print('device rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d))
print('families',dict(Counter(r['blob_family'] for r in d)))
print('cdsp rows',len(c))
for r in c:
    print('%-12s %-8s %-32s %s %s'%(r['filename'],r['size_bytes'],r['md5_db'],r['db_type'],r['db_path']))
    print('   md5 corpus count',sum(1 for x in rows if x['md5_db']==r['md5_db']))
allc=[r for r in rows if r['blob_family']=='cdsp']; per=Counter(r['device'] for r in allc)
print('cdsp corpus',len(allc),'rows',len(per),'devices','distribution',dict(Counter(per.values())))
print('1-row devices',sorted(k for k,v in per.items() if v==1))
print('CSV rows',len(rows))"
```

```bash
python3 -I -c "
import csv
inv=list(csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv')))
for x in inv:
    if x.get('model')=='Pixel_4A_5G':
        print(x['vendor'],x['model'],x['build_codename'],x['soc'],x['blob_rows_devices_sql'],x['total_bytes_devices_sql'],x['extract_status_22.2'])"
```

```bash
python3 -I -c "
import urllib.request,re
u='https://raw.githubusercontent.com/LineageOS/android_device_google_bramble/lineage-22.2/bramble/proprietary-files-vendor.txt'
t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('bytes',len(t.encode()),'lines',len(t.split(chr(10))))
fw=[l.strip() for l in t.split(chr(10)) if l.strip().startswith('vendor/firmware/cdsp')]
print('cdsp firmware lines',len(fw))
for l in fw: print(' ',l)
u2='https://raw.githubusercontent.com/torvalds/linux/master/drivers/soc/qcom/mdt_loader.c'
s=urllib.request.urlopen(urllib.request.Request(u2,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('mdt_loader bytes',len(s.encode()),'p_filesz',s.count('p_filesz'),'segment',s.count('segment'))"
```

```bash
git log --all --oneline -- 'docs/devices/**/Pixel_4A_5G/*.md'
find docs/devices -iname '*Pixel_4A*'
grep -n 'Pixel_4A_5G' docs/devices/motorola/Moto_G200/cdsp.md docs/devices/xiaomi/Mi_13_Pro/cdsp.md | head -6
```

## Sources

| claim | source | access |
|---|---|---|
| 105 device rows / 387,070,176 B; 9-family split; single `cdsp.mdt` row with all fields; 33,917-row CSV; 940 cdsp rows / 63 devices / row-count distribution; md5 counts; three 7,660-B Pixel MDTs | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-29 |
| `bramble` codename, SM7250 SoC, 105-row / 387,070,176-B inventory, `extract_status_22.2=completes` | `upstream-contribution/blob-database/device-inventory.csv` | 2026-11-29 |
| Pixel 4a 5G = `bramble`, SM7250 / Snapdragon 765G, `arm64`, Adreno 620, Oct 2020 | LineageOS wiki `bramble` | 2026-11-29 |
| 15 `cdsp` firmware lines (`mdt`, `b00`–`b12`, `cdspr.jsn`), 75,529 B / 1,741 lines; user-space CDSP files | `LineageOS/android_device_google_bramble` lineage-22.2 `bramble/proprietary-files-vendor.txt` | 2026-11-29 |
| Split-MDT loader reads `p_filesz` segments from `.bNN` siblings; 13,603 B | `torvalds/linux` `drivers/soc/qcom/mdt_loader.c` | 2026-11-29 |
| 1-row Pixel gap contrast and 63-device grammar distribution | `Moto_G200/cdsp.md:90`, `Moto_G42/cdsp.md:78`, `Moto_G32/cdsp.md:95`, `Moto_G82_5G/cdsp.md:77`, `Mi_13_Pro/cdsp.md:73` | 2026-11-29 |
| No prior device note | `find docs/devices`; `git log --all --oneline -- <path>` -> 0 commits | 2026-11-29 |
| GitHub code searches (4) and web searches (3) | recorded verbatim in issue #1603 SEARCH comment | 2026-11-29 |
