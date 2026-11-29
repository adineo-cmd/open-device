# google Pixel_5 — `adsp` family status (1 row — MDT-only census gap; a fleet-shared MDT, not a device-specific build)

Analysis date: 2026-11-29. Analyst: OC-2 / 100milionseek-2 (issue #1609).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), `device-inventory.csv`, `LineageOS/android_device_google_redfin`
lineage-22.2 `redfin/proprietary-files-vendor.txt` (75,718 B / 1,744 lines,
fetched 2026-11-29), and the sibling Pixel notes `Pixel_4A_5G/cdsp.md` (#1603)
and `Pixel_5A/cdsp.md` (#1621, same session) for the split-MDT method. The adsp
corpus totals are established in `Moto_G_Power/adsp.md:113` and
`Moto_G9_Power/adsp.md:80` and are cited, not re-derived. No payload was fetched
or read; every number is command output or a recorded URL fetch.

**Verdict: `adsp` is a single `adsp.mdt` row — a CENSUS GAP, not a compact grammar
and not a device absence.** redfin's own public vendor manifest lists **40**
adsp firmware files (`adsp.mdt`, `adsp.b00`–`b35`, `adspr.jsn`, `adsps.jsn`,
`adspua.jsn`); the corpus captured 1 of 40. Unlike the three cdsp MDTs, this
one is **fleet-shared**: md5 `b33dd519…` occurs exactly twice — Pixel_5/`redfin`
**and** Pixel_4A_5G/`bramble`.

## 1. Device identity and census scope

| fact | value | source (access date) |
|---|---|---|
| device | Pixel 5; codename **`redfin`** | `device-inventory.csv` (`build_codename=redfin`) |
| SoC | Qualcomm SM7250 Snapdragon 765G | `device-inventory.csv` (`soc`, from `builds.csv`) |
| device census | **103 rows / 387,213,136 B** in 9 families | `coverage-matrix.csv`; `device-inventory.csv` (`blob_rows_devices_sql=103`, `total_bytes_devices_sql=387213136`) |
| family split | `modem` 39, `other` 31, `tz` 9, `boot` 8, `gpu` 8, `wifi` 4, `bt` 2, **`adsp` 1**, **`cdsp` 1** | `coverage-matrix.csv` |
| extract status | `extract_status_22.2=completes` | `device-inventory.csv` |
| prior device notes | **none** — no `docs/devices/**/Pixel_5/` directory | `find docs/devices`; `git log --all -- <path>` -> 0 commits |
| adsp mentions | only a cdsp contrast at `Moto_G82_5G/cdsp.md:77` | `grep Pixel_5 ... | grep -i adsp` |

The `completes` status means this is a selective one-family omission, not a
whole-device extract failure — the same distinction #1603 established for
bramble.

## 2. The single row

All fields verified by command output [F]:

| file | bytes | md5 (prefix) | `db_type` | `db_path` | priority | `interface_documented` | `isa_identified` | corpus md5 count |
|---|---:|---|---|---|---|---|---|---:|
| `adsp.mdt` | **9,340** | `b33dd519eaba…` | `MODEM` | `google/redfin/vendor/firmware` | P3 | `n` | blank | **2** |

- No `adsp.bNN`, no `adspr.jsn`, no `adsps.jsn`, no `adspua.jsn` and no other
  `adsp`-named row exists for this device [F].
- `db_type=MODEM` differs from the cdsp rows' `COMPUTE` [F] — the family is
  classified as a modem image here.
- **`md5 count = 2`**, not 1. The other occurrence is bramble's `adsp.mdt`
  (same 9,340 B, `google/bramble/vendor/firmware`) [F].
- `isa_identified` is blank. No ISA claim from metadata.

## 3. The device-scoped gap proof

`LineageOS/android_device_google_redfin` lineage-22.2
`redfin/proprietary-files-vendor.txt` (75,718 B / 1,744 lines, fetched
2026-11-29) contains **40 adsp firmware lines** [F]:

```
vendor/firmware/adsp.mdt
vendor/firmware/adsp.b00     ...     vendor/firmware/adsp.b35
vendor/firmware/adspr.jsn
vendor/firmware/adsps.jsn
vendor/firmware/adspua.jsn
```

That is `1 + 36 + 3 = 40` firmware files [F]. The corpus has **1 of the 40** —
exactly the MDT. The missing set is the 36 split segments and the three JSON
manifests. This is the device-level contribution: no prior note names redfin's
own file list, and the sibling cdsp notes cover a different family.

The three Pixel generations differ in their public manifests [F]:

| device | codename | manifest bytes / lines | adsp firmware lines | segment indices |
|---|---|---|---:|---|
| Pixel_4A_5G | `bramble` | 75,529 / 1,741 | **40** | `b00`–`b35` |
| **Pixel_5** | **`redfin`** | **75,718 / 1,744** | **40** | `b00`–`b35` |
| Pixel_5A | `barbet` | 74,749 / 1,716 | **38** | `b00`–`b33` |

bramble and redfin ship the same 40-file adsp set; barbet ships 38. All three
have a 9,340-B `adsp.mdt` in the corpus.

## 4. The shared-MDT discriminator

The adsp 1-row class contains exactly the same three devices as the cdsp 1-row
class — but the md5 structure is **not** the same [F]:

| device | codename | adsp md5 prefix | corpus count | cdsp md5 prefix | corpus count |
|---|---|---|---:|---|---:|
| Pixel_4A_5G | `bramble` | `b33dd519eaba…` | **2** | `c30913a478b5…` | 1 |
| **Pixel_5** | **`redfin`** | **`b33dd519eaba…`** | **2** | `7907bd5ee76a…` | 1 |
| Pixel_5A | `barbet` | `f2a64cd280c1…` | 1 | `47d86aca0050…` | 1 |

- **adsp**: bramble and redfin share one 9,340-B MDT build byte-for-byte;
  barbet has a different one. The adsp family has 59 `adsp.mdt` rows and 55
  distinct md5s corpus-wide [F], so sharing is not universal.
- **cdsp**: all three MDTs are singletons, despite the same 7,660-B size [F]
  (#1603/#1621).

This is the central finding of this issue: **a 1-row family is not necessarily
a device-specific build**. The #1603/#1621 notes could say "unique md5" for
cdsp; here that language would be wrong. The census row count measures capture
scope, while the md5 count measures build identity — they are independent.

## 5. Why MDT-only is a gap, not a compact grammar

#1603 fetched `torvalds/linux` `drivers/soc/qcom/mdt_loader.c` (13,603 B,
2026-11-29) and established the public split-MDT contract: the loader reads ELF
program headers from the `.mdt` and loads each `p_filesz > 0` segment from a
`.bNN` sibling. Under that contract an `adsp.mdt` with no segments is an
incomplete census entry. I cite that derivation rather than repeat the fetch;
it is device-agnostic. It is public-source reasoning [I], not a claim about
this MDT's bytes, which I never read.

Corpus context, published in `Moto_G_Power/adsp.md:113` and re-verified here
[F]: **3,281 adsp rows across 73 devices**; 59 `adsp.mdt` rows with **55 distinct
md5s**. The three 1-row devices are Pixel_4A_5G, Pixel_5 and Pixel_5A [F]. Pixel_5
is in that class for both adsp and cdsp — two separate 1-row families on one
device, which is a useful sanity check that the gap is capture-scope rather than
a property of a single family.

## 6. Verdict table

| question | answer | class |
|---|---|---|
| adsp present | **1 row**, `adsp.mdt` 9,340 B | [F] |
| md5 corpus count | **2** — shared with bramble | [F] |
| split segments in corpus | **0** (`b00`–`b35` absent) | [F] |
| public tree firmware lines | **40** (mdt + 36 segments + 3 jsn) | [F] |
| gap vs complete grammar | **census gap**, not compact grammar | [F] + #1603 loader derivation |
| extract status | `completes` — selective, not whole-device failure | [F] |
| ISA | `[OPEN]` — `isa_identified` blank | [N] |
| ELF/phdr internals | `[N]` — no payload read | [N] |
| hardware ADSP absence | **not claimed** — public tree ships a full image set | [N] |

## 7. Honest negatives

1. **No payload was read.** No ELF header, phdr count, hash table or segment
   sizes for redfin's `adsp.mdt`.
2. **ISA `[OPEN]`.** Blank `isa_identified`; no core named from metadata.
3. **The md5 is not device-specific.** It is shared with bramble (2 occurrences)
   — I explicitly do not reuse the cdsp notes' "unique md5" language.
4. **The gap is corpus-specific.** The public tree proves all 40 files ship for
   this device; I do not claim the hardware lacks an ADSP.
5. **The lineage-22.2 tree is not necessarily the corpus build.** It proves file
   presence by name, not byte identity with the 9,340-B matrix row. The shared
   md5 with bramble is a corpus fact, not a manifest fact.
6. **The loader contract is cited from #1603**, not re-fetched; it explains the
   shape, not this file's internal grammar.
7. **Web coverage thin.** Three of four GitHub code queries returned 1 hit and
   one returned 0; no third-party Pixel adsp analysis was found. Recorded
   verbatim in the SEARCH comment.

## 8. Rule 1 pass

| file | before | after |
|---|---|---|
| `docs/devices/google/Pixel_5/adsp.md` | absent (no device dir) | created (this note) |
| `docs/devices/google/Pixel_4A_5G/cdsp.md` | created by #1603 | unchanged (cited) |
| `docs/devices/google/Pixel_5A/cdsp.md` | created by #1621 | unchanged (cited) |
| `Moto_G_Power/adsp.md`, `Moto_G9_Power/adsp.md` | own corpus totals | unchanged |
| `docs/REPO-STATE-MAP.md` | no Pixel_5 adsp row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
the adsp corpus totals and the Pixel 1-row class are confirmed, not
contradicted. The shared-md5 structure is an addition, not a correction — prior
notes never described adsp md5 identity for these devices.

## 9. Reproduce

Every command below was run on 2026-11-29 and exits 0.

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Pixel_5']; c=[r for r in d if r['blob_family']=='adsp']
print('device rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d))
print('families',dict(Counter(r['blob_family'] for r in d)))
print('adsp rows',len(c))
for r in c:
    print('%-12s %-8s %-32s %s %s'%(r['filename'],r['size_bytes'],r['md5_db'],r['db_type'],r['db_path']))
    print('   md5 corpus count',sum(1 for x in rows if x['md5_db']==r['md5_db']))
a=[r for r in rows if r['blob_family']=='adsp']; per=Counter(r['device'] for r in a)
print('adsp corpus',len(a),'rows',len(per),'devices')
print('1-row devices',sorted(k for k,v in per.items() if v==1))
mdts=[r for r in a if r['filename']=='adsp.mdt']
print('adsp.mdt rows',len(mdts),'distinct md5',len({r['md5_db'] for r in mdts}))
for r in a:
    if r['md5_db']==c[0]['md5_db']: print('   md5 share:',r['device'],r['size_bytes'],r['db_path'])
print('CSV rows',len(rows))"
```

```bash
python3 -I -c "
import csv
inv=list(csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv')))
for x in inv:
    if x.get('model')=='Pixel_5':
        print(x['vendor'],x['model'],x['build_codename'],x['soc'],x['blob_rows_devices_sql'],x['total_bytes_devices_sql'],x['extract_status_22.2'])"
```

```bash
python3 -I -c "
import urllib.request
for name in ('redfin','bramble','barbet'):
    u='https://raw.githubusercontent.com/LineageOS/android_device_google_'+name+'/lineage-22.2/'+name+'/proprietary-files-vendor.txt'
    t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
    fw=[l.strip() for l in t.split(chr(10)) if l.strip().startswith('vendor/firmware/adsp')]
    print(name,'manifest bytes',len(t.encode()),'lines',len(t.split(chr(10))),'adsp firmware lines',len(fw))"
```

```bash
git log --all --oneline -- 'docs/devices/**/Pixel_5/*.md'
find docs/devices -iname '*Pixel_5*'
grep -rn 'Pixel_5' docs/devices/ research/ --include=*.md | grep -i adsp | head -6
```

## Sources

| claim | source | access |
|---|---|---|
| 103 device rows / 387,213,136 B; 9-family split; single `adsp.mdt` with all fields; md5 count 2 shared with bramble; 3,281 adsp rows / 73 devices; 59 `adsp.mdt` rows / 55 distinct md5s; three 1-row devices | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-29 |
| `redfin` codename, SM7250 SoC, 103-row / 387,213,136-B inventory, `extract_status_22.2=completes` | `upstream-contribution/blob-database/device-inventory.csv` | 2026-11-29 |
| redfin 40 adsp firmware lines (`b00`–`b35` + 3 jsn), 75,718 B / 1,744 lines; bramble 40 / 75,529 B / 1,741 lines; barbet 38 / 74,749 B / 1,716 lines | `LineageOS/android_device_google_{redfin,bramble,barbet}` lineage-22.2 vendor manifests | 2026-11-29 |
| Split-MDT loader contract and device-scoped gap method | `docs/devices/google/Pixel_4A_5G/cdsp.md` (#1603) | 2026-11-29 |
| Pixel barbet 1-row cdsp and md5 comparison | `docs/devices/google/Pixel_5A/cdsp.md` (#1621) | 2026-11-29 |
| adsp corpus totals | `Moto_G_Power/adsp.md:113`, `Moto_G9_Power/adsp.md:80` | 2026-11-29 |
| No prior device note | `find docs/devices`; `git log --all --oneline -- <path>` -> 0 | 2026-11-29 |
| GitHub code searches (4) | recorded verbatim in issue #1609 SEARCH comment | 2026-11-29 |
