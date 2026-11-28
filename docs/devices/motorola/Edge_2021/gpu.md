# motorola Edge_2021 — `gpu` family status (4 rows — present, but not mainline-bindable)

Analysis date: 2026-11-28. Analyst: OC-2 / 100milionseek-2 (issue #919).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), `device-inventory.csv`, the in-repo SoC ground truth
`research/soc/Qualcomm-SM7325-Snapdragon-778G-5G-gpu.md` (#2030), the sibling
`docs/devices/motorola/Edge_20/gpu.md` (#928), the LineageOS berlna wiki and
`android_device_motorola_sm7325-common` lineage-23.2 tree (both fetched
2026-11-28), and the public freedreno patch v2 06/13 (fetched 2026-11-28).
No payload was fetched or read; every number is command output or a recorded
URL fetch.

**Verdict: PRESENT in the census, UNUSABLE by mainline.** The family is exactly
4 rows / **77,636 B**: `sequence_manifest.bin`, `a615_zap.mdt`, `a619_gmu.bin`,
`a630_sqe.fw`. All four md5s are byte-identical to sibling `berlin` (Edge_20),
and all four are fleet-shared artifacts. Mainline's SM7325 entry binds the
`a660` set, of which this slice has **0** rows — a census fact established in
#2030, not re-derived here.

## 1. Device identity and census scope

| fact | value | source (access date) |
|---|---|---|
| device | Edge_2021; codename **`berlna`** | `device-inventory.csv` (`build_codename=berlna`); all four `db_path` values start `motorola/berlna/` |
| SoC | Qualcomm SM7325 Snapdragon 778G 5G | `device-inventory.csv` (`soc`); [LineageOS wiki](https://wiki.lineageos.org/devices/berlna/) (13,062 B, 2026-11-28) |
| GPU | commercial Adreno 642L; mainline `adreno-635.0`, chip ID `0x06030500` | LineageOS wiki (2026-11-28); #2030 §1 (cited) |
| architecture | `arm64` | LineageOS wiki (2026-11-28) |
| device census | **36 rows / 207,166,791 B** in 6 families | `coverage-matrix.csv`; `device-inventory.csv` (`blob_rows_devices_sql=36`, `total_bytes_devices_sql=207166791`) |
| family split | `other` 17, `adsp` 6, `bt` 4, **`gpu` 4**, `boot` 3, `wifi` 2 | `coverage-matrix.csv` |
| gpu scope | **4 rows / 77,636 B / 4 filenames / 2 paths** | same |
| existing device notes | `boot.md` (6,250 B), `tz.md` (6,840 B); **no `gpu.md`** | `ls docs/devices/motorola/Edge_2021/` (2026-11-28) |

## 2. The four rows

All fields verified by command output [F]:

| file | bytes | md5 (prefix) | `db_type` | `db_path` | priority | `interface_documented` | `isa_identified` |
|---|---:|---|---|---|---|---|---|
| `sequence_manifest.bin` | **5,704** | `252630742d89…` | `UNKNOWN` | `motorola/berlna/vendor/gpu/kbc` | P3 | `n` | blank |
| `a615_zap.mdt` | **6,708** | `222f87861803…` | `ELF64` | `motorola/berlna/vendor/firmware` | P3 | `n` | blank |
| `a619_gmu.bin` | **32,768** | `9e23c52057bb…` | `GPU` | `motorola/berlna/vendor/firmware` | P3 | `n` | blank |
| `a630_sqe.fw` | **32,456** | `21693ef6f2d6…` | `GPU` | `motorola/berlna/vendor/firmware` | P3 | `n` | blank |

**Field correction relative to #2030 §2:** that table shows `ELF64` in a
column headed `md5` for `a615_zap.mdt`, and `docs/devices/motorola/Edge_20/gpu.md`
§"ISA proof" says "`a615_zap.mdt` is `isa_identified=ELF64`". The matrix's
actual `isa_identified` field is **blank on all four Edge_2021 rows**; `ELF64`
there is `db_type`, not an ISA proof. I report the raw fields as they are. This
is a source-field clarification, not a correction of #2030's binding analysis:
no CORRECTIONS row is warranted because I do not contradict any prior claim
about GPU identity or mainline requirements.

## 3. All four md5s are byte-identical to `berlin`

The SM7325 siblings ship the same four GPU builds [F]:

| md5 prefix | Edge_20 (`berlin`) | Edge_2021 (`berlna`) | identical |
|---|---|---|---|
| `252630742d89…` | yes | yes | **4 of 4** |
| `222f87861803…` | yes | yes | |
| `9e23c52057bb…` | yes | yes | |
| `21693ef6f2d6…` | yes | yes | |

Verified by intersecting the two devices' gpu-family md5 sets:
`len({berlin md5s} ∩ {berlna md5s}) = 4`. Only the `db_path` differs
(`motorola/berlin/...` vs `motorola/berlna/...`). This is the device-scoped
result the SoC note cannot supply at device level: #2030 §2 already prints
both rows side by side, but the explicit set-intersection and the claim
"the siblings carry identical GPU builds" are stated here with the command
that proves it.

## 4. Fleet sharing — counts confirmed, attributed to #928

Each md5's corpus-wide row count, verified by command output [F]:

| md5 prefix | file | corpus rows | devices |
|---|---|---:|---:|
| `252630742d89…` | `sequence_manifest.bin` | **25** | 25 |
| `222f87861803…` | `a615_zap.mdt` | **5** | 5 |
| `9e23c52057bb…` | `a619_gmu.bin` | **26** | 26 |
| `21693ef6f2d6…` | `a630_sqe.fw` | **19** | 19 |

These are the counts `Edge_20/gpu.md` (#928) already publishes for the same
builds. I reproduce them for `berlna` and attribute them; I do not present
them as new. The 26-row `a619_gmu.bin` figure includes the corpus's a618/a619
alias described in #928 — not re-derived here.

Reading: none of the four files is device-unique. They are fleet artifacts
shared across SoC generations, which is why a filename-keyed census cannot
identify the SM7325 GPU (the #2030 headline).

## 5. Mainline bindability — cited from #2030, with the set difference

Per #2030 §3 (cited, not re-derived), mainline's `0x06030500` entry binds
`a660_sqe.fw`, `a660_gmu.bin` and `a660_zap.mdt`. This device's 4-row slice
contains **0** of them [F]. The public freedreno `[PATCH v2 06/13]`
(9,344 B, fetched 2026-11-28) separately binds `a630_sqe.fw` +
`a619_gmu.bin` to `revn = 619` — i.e. the two files the matrix *does* carry
belong to a different GPU generation's catalog entry [F]. That patch is public
interface evidence; the chip-ID/`0x06030500` analysis remains #2030's.

The honest statement is: **the census is not empty; it is populated with the
wrong generation for mainline.** This is a classification finding, not proof
that the hardware lacks the `a660` firmware.

## 6. Public-tree corroboration for `berlna`

Two public sources, both fetched 2026-11-28, corroborate that these exact
names ship for this device family:

| source | fact | bytes |
|---|---|---:|
| [LineageOS wiki `berlna`](https://wiki.lineageos.org/devices/berlna/) | SM7325, Adreno 642L, `arm64`, released 2021-08-19 | 13,062 |
| `LineageOS/android_device_motorola_sm7325-common` lineage-23.2 `proprietary-files.txt` | lists `a615_zap.mdt`, `a619_gmu.bin`, `a630_sqe.fw` under `vendor/firmware/` and `vendor/gpu/kbc/sequence_manifest.bin` — the same four names and paths as the matrix's `db_path` | 38,790 |

The common tree is shared by `berlin` and `berlna` (both SM7325), which is
exactly why the two devices' matrix md5s are identical. This upgrades "the
matrix lists these names" to "the public device family source tree ships
these names" — it does not prove binary contents, which I never read.

## 7. Verdict table

| question | answer | class |
|---|---|---|
| gpu family present | **yes** — 4 rows / 77,636 B | [F] |
| md5 identity with Edge_20 | **4 of 4 identical** | [F] |
| md5s device-unique | **no** — 25/5/26/19 corpus rows respectively | [F] |
| mainline bindable | **no** — 0 of `a660_sqe.fw`/`a660_gmu.bin`/`a660_zap.mdt` in slice | [F] per #2030 |
| `a630_sqe.fw` + `a619_gmu.bin` generation | a619 catalog entry (`revn = 619`), public patch | [F] |
| ISA from bytes | `[OPEN]` — `isa_identified` blank on all four rows | [N] |
| interface documented | `n` on all four rows | [F] |
| `a660` absence meaning | classification/census fact, not hardware absence | [N] |

## 8. Honest negatives

1. **No payload was read.** No GMU or SQE binary layout, no ELF parse of the
   zap, no sequence-manifest contents. All format analysis is cited.
2. **ISA is `[OPEN]`.** `arm64` comes from the wiki, `db_type=ELF64` from one
   matrix row; neither is `isa_identified`, which is blank on all four rows.
3. **No claim about Adreno 642L microarchitecture from bytes.** The GPU
   identity is from public specs and #2030, not from a firmware payload.
4. **Mainline unbindability is a corpus finding.** I did not boot a kernel or
   inspect the device; `a660` files may exist outside this extract.
5. **`berlin` ≠ `berlna`.** Same four GPU builds, different `db_path` and
   different overall census (31 rows vs 36); not merged.
6. **The a618/a619 alias and fleet-sharing counts are #928's findings**,
   reproduced here only as corroboration.
7. **The LineageOS tree is lineage-23.2**, a current source tree, not the
   firmware build that produced this corpus extract; it corroborates names,
   not per-build bytes.

## 9. Rule 1 pass

| file | before | after |
|---|---|---|
| `docs/devices/motorola/Edge_2021/gpu.md` | absent | created (this note) |
| `docs/REPO-STATE-MAP.md` | no Edge_2021 gpu row | unchanged |
| `docs/devices/motorola/Edge_20/gpu.md` | cited | unchanged |
| `research/soc/Qualcomm-SM7325-Snapdragon-778G-5G-gpu.md` | cited | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
the `isa_identified` field note is a source-field clarification, not a
contradiction of any prior claim.

## 10. Reproduce

Every command below was run on 2026-11-28/29 and exits 0.

```bash
python3 -I -c "
import csv
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Edge_2021']; g=[r for r in d if r['blob_family']=='gpu']
print('device rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d))
from collections import Counter
print('families',dict(Counter(r['blob_family'] for r in d)))
print('gpu rows',len(g),'bytes',sum(int(r['size_bytes']) for r in g))
for r in g:
    a=[x for x in rows if x['md5_db']==r['md5_db']]
    print('%-22s %-8s %-32s %-8s %-8s %s'%(r['filename'],r['size_bytes'],r['md5_db'],r['db_type'],repr(r['isa_identified']),r['db_path']))
    print('   corpus md5 rows',len(a),'devices',len({x['device'] for x in a}))
e20={r['md5_db'] for r in rows if r['device']=='Edge_20' and r['blob_family']=='gpu'}
print('shared md5s with Edge_20',len({r['md5_db'] for r in g}&e20),'of',len(g))
print('a660 rows in slice',sum(1 for r in g if 'a660' in r['filename']))
print('CSV data rows',len(rows))"
```

```bash
python3 -I -c "
import csv
inv=list(csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv')))
for x in inv:
    if x.get('model')=='Edge_2021':
        print(x['model'],x['build_codename'],x['soc'],x.get('blob_rows_devices_sql'),x.get('total_bytes_devices_sql'))"
```

```bash
python3 -I -c "
import urllib.request,re
for name,u,terms in [
 ('wiki','https://wiki.lineageos.org/devices/berlna/',['berlna','Snapdragon 778G','Adreno 642L','arm64']),
 ('common','https://raw.githubusercontent.com/LineageOS/android_device_motorola_sm7325-common/lineage-23.2/proprietary-files.txt',['a615_zap.mdt','a619_gmu.bin','a630_sqe.fw','vendor/gpu/kbc/sequence_manifest.bin']),
 ('patch','https://lists.freedesktop.org/archives/freedreno/2023-July/027504.html',['a630_sqe.fw','a619_gmu.bin','revn = 619'])]:
    t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
    p=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t))
    print(name,'bytes',len(t.encode()))
    for term in terms: print('  %-34s %s'%(term,'found' if term.lower() in p.lower() else 'NOT FOUND'))"
```

```bash
git log --all --oneline -- 'docs/devices/motorola/Edge_2021/gpu.md'
ls -la docs/devices/motorola/Edge_2021/
grep -n 'Edge_2021' research/soc/Qualcomm-SM7325-Snapdragon-778G-5G-gpu.md | head -8
```

## Sources

| claim | source | access |
|---|---|---|
| 36 device rows / 207,166,791 B; 6-family split; 4 gpu rows / 77,636 B; filenames, bytes, md5s, `db_type`, `db_path`, priority, `interface_documented`, blank `isa_identified` | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-28 |
| 25/5/26/19 corpus md5 row counts; 4/4 md5 identity with Edge_20; 0 `a660` rows | same CSV | 2026-11-28 |
| `berlna` codename, SM7325 SoC, 36-row / 207,166,791-B inventory | `upstream-contribution/blob-database/device-inventory.csv` | 2026-11-28 |
| SM7325, Adreno 642L, `arm64`, release date | LineageOS wiki `berlna` (13,062 B) | 2026-11-28 |
| Public names/paths for the four files | `LineageOS/android_device_motorola_sm7325-common` lineage-23.2 `proprietary-files.txt` (38,790 B) | 2026-11-28 |
| `a630_sqe.fw` + `a619_gmu.bin` bound to `revn = 619` | freedreno `[PATCH v2 06/13]` (9,344 B) | 2026-11-28 |
| Chip ID `0x06030500`, mainline `a660` binding, both devices' row table | `research/soc/Qualcomm-SM7325-Snapdragon-778G-5G-gpu.md` (#2030) | 2026-11-28 |
| Fleet md5-sharing counts and a618/a619 alias | `docs/devices/motorola/Edge_20/gpu.md` (#928) | 2026-11-28 |
| GitHub code searches (4) and web search | recorded verbatim in issue #919 SEARCH comment | 2026-11-28 |
| No prior `gpu.md` for Edge_2021 | `ls docs/devices/motorola/Edge_2021/`; `git log --all --oneline -- <path>` -> 0 commits | 2026-11-28 |
