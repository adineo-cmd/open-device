# motorola Defy_2021 — `tz` family status (5 rows — the boot-chain TEE set, census-complete)

Analysis date: 2026-11-28. Analyst: OC-2 / 100milionseek-2 (issue #913).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), `device-inventory.csv`, the public LineageOS device tree
`android_device_motorola_bathena` (lineage-22.2, fetched 2026-11-28), and the
in-repo QSEE/fingerprint notes. No payload was fetched or read; every number is
command output or a recorded URL fetch.

**Verdict: PRESENT and census-complete.** The family is exactly the five
boot-chain TEE images — `tz.img`, `devcfg.img`, `uefisecapp.img`, `hyp.img`,
`keymaster.img` — **5 rows / 7,450,624 B**, all at `motorola/bathena/radio`,
all md5s corpus-unique. LineageOS's `proprietary-firmware.txt` lists exactly
those five TEE mappings among 17 firmware lines, so the census mirrors its
source one-for-one. The family is *not* all TrustZone content on the device:
`fpctzapp`, a genuine QSEE trustlet, is filed under `blob_family=gpu`.

## 1. Device identity and census scope

| fact | value | source (access date) |
|---|---|---|
| device | Defy_2021 | `device-inventory.csv` (`model`) |
| codename | **`bathena`** | `device-inventory.csv` (`build_codename=bathena`); all `db_path` values start `motorola/bathena/` |
| SoC | Qualcomm SM6115 Snapdragon 662 | `device-inventory.csv` (`soc`, from `builds.csv`) |
| device census | **226 rows / 562,085,430 B** in 9 families | `coverage-matrix.csv`; `device-inventory.csv` (`blob_rows_devices_sql=226`, `total_bytes_devices_sql=562085430`) |
| family split | `other` 53, `modem` 43, `wifi` 41, `adsp` 39, `gpu` 14, `bt` 11, `cdsp` 11, `boot` 9, **`tz` 5** | `coverage-matrix.csv` |
| tz scope | **5 rows / 7,450,624 B / 5 filenames / 1 path** | same |
| existing device note | `docs/devices/motorola/Defy_2021/gpu.md` (7,496 B); **no `tz.md`** | `ls docs/devices/motorola/Defy_2021/` (2026-11-28) |

## 2. The five rows

All fields verified by command output [F]:

| file | bytes | md5 (prefix) | `db_type` | path | priority | `interface_documented` | `isa_identified` |
|---|---:|---|---|---|---|---|---|
| `tz.img` | **4,190,208** | `42a921ff08ac…` | `BOOT` | `motorola/bathena/radio` | P3 | `n` | blank |
| `devcfg.img` | **126,976** | `cbaec61f58ba…` | `UNKNOWN` | `motorola/bathena/radio` | P3 | `n` | blank |
| `uefisecapp.img` | **2,093,056** | `db1cb9cdf64e…` | `UNKNOWN` | `motorola/bathena/radio` | P3 | `n` | blank |
| `hyp.img` | **520,192** | `26d2053c41b6…` | `SECUREBOOT` | `motorola/bathena/radio` | P3 | `n` | blank |
| `keymaster.img` | **520,192** | `58bd95325c44…` | `SECURITY` | `motorola/bathena/radio` | P3 | `n` | blank |

`db_type` is split across five different values — `BOOT`, `UNKNOWN` (×2),
`SECUREBOOT`, `SECURITY` — even though all five files are one functional family.
That is an instance of the corpus-wide vocabulary gap named in
`research/fleet/other-tinysys.md` §8.4, demonstrated here at device scope: the
label cannot be used to collect the family, only `blob_family` can.

All five md5s occur exactly **once** across all 33,917 rows [F] — per-build
signed images, as expected for a secure boot chain.

## 3. The census matches its extract one-for-one

`https://raw.githubusercontent.com/LineageOS/android_device_motorola_bathena/lineage-22.2/proprietary-firmware.txt`
(494 B, fetched 2026-11-28) contains **17 firmware mappings**, of which exactly
these five are TEE images [F]:

```
devcfg.mbn:devcfg.img;AB
hyp.mbn:hyp.img;AB
keymaster.mbn:keymaster.img;AB
tz.mbn:tz.img;AB
uefi_sec.mbn:uefisecapp.img;AB
```

The remaining 12 lines cover `abl`, Bluetooth, DSP, `fsg`, logo, modem,
`prov`, `qupfw`, `rpm`, `storsec`, `xbl` and `xbl_config` — separate families
in the corpus. So unlike the zero-row siblings `berlna` (#922) and `berlin`
(#931), whose extracts never reach the secure-world partitions, this extract
does, and the census contains exactly what it lists. No `tz`-family row is
missing relative to the source, and no source TEE image is unrepresented [F].

This is the load-bearing contrast: **0 `tz` rows can mean a census gap; 5 `tz`
rows can mean a complete boot chain. The extract decides which, and it is
public.**

## 4. Size law and per-build content

Across the corpus these five filenames have many sizes; the corpus records
partition magnitudes, not a fixed image length [F]:

| filename | distinct sizes seen (top 5 by rows) | Defy_2021 value |
|---|---|---:|
| `tz.img` | 4,194,304 ×11; 4,190,208 ×10; 3,911,680 ×8; 3,973,120 ×5; 3,190,784 ×4 | 4,190,208 |
| `devcfg.img` | 57,344 ×22; 131,072 ×11; 126,976 ×10; 45,056 ×7; 49,152 ×5 | 126,976 |
| `uefisecapp.img` | 126,976 ×18; 2,097,152 ×11; 2,093,056 ×10; 172,032 ×7; 180,224 ×6 | 2,093,056 |
| `hyp.img` | 8,388,608 ×11; 520,192 ×10; 1,257,472 ×9; 491,520 ×4; 1,458,176 ×4 | 520,192 |
| `keymaster.img` | 524,288 ×11; 520,192 ×10; 368,640 ×7; 270,336 ×5; 266,240 ×4 | 520,192 |

Defy_2021's values are all among the common sizes, and each md5 is unique —
the same shape sibling `Edge_30/tz.md` (#940) reports for its 77-row SM7325
set. I cite that note for the general law and do not re-derive it.

## 5. The taxonomy boundary: `fpctzapp` is a TZ app filed under `gpu`

This is the device-specific finding the fleet notes cannot supply. Defy_2021
has a 9-row PIL-split QSEE trustlet `fpctzapp` (`fpctzapp.mdt` + `b00`–`b07`)
at `motorola/bathena/modem/image`, 2,965,148 B [F]. It is a TrustZone app in
structure and in the fingerprint fleet note, but the matrix files **all 9
rows under `blob_family=gpu`** (`db_type` `ELF64` ×2, `UNKNOWN` ×7), not under
`tz` [F].

`research/fleet/other-fingerprint.md` §3.2 already records Defy_2021 as one of
21 devices with fingerprint sensor firmware but zero `fingerprint` rows —
`fpctzapp` + `goodixfp`, **7,821,683 B** across 18 rows [F]. I cite that
finding. My addition is the **classification boundary**: reading `tz` as "all
TrustZone content" would undercount this device by 9 rows and ~2.95 MB, because
the taxonomy is by bucket, not by security world. `docs/devices/motorola/G_Stylus_5G-2-2022/gpu.md:33` already notes that `egtzappf`'s segment sizes match
this `fpctzapp` in five of eight segments; I cite it, not re-derive it.

So the honest scope statement is: **`tz` = 5 rows is the boot chain; TrustZone
content on the device is larger and crosses a family boundary.**

## 6. Container layout, ISA and interface — cited, not re-derived

| question | answer | class |
|---|---|---|
| `tz` family present | **yes** — five boot-chain TEE images | [F] |
| census complete vs extract | **yes** — five of 17 extract lines, matched one-for-one | [F] |
| md5s | all five corpus-unique | [F] |
| all TrustZone content | **more than 5 rows** — `fpctzapp` filed under `gpu` | [F] |
| container format | QSEE `mdt` + `bXX` PIL split, boot-chain images are ELF-bearing; contracts in `research/fleet/dsp-tz-map.md` and `research/fleet/qsee-crossgen.md` | [F], cited |
| ISA | AArch64 plausible from SM6115; **not provable from metadata** | [OPEN] |
| loader interface | partition-flashed TEE images; no device-specific loader doc in repo | [OPEN] |
| payload internals | no ELF header, phdr count or segment map read | [N] |

The repo's QSEE artifacts are Qualcomm-side and device-scoped elsewhere:
`research/fleet/dsp-tz-map.md` (OnePlus 6 ELF64 segment map),
`research/fleet/qsee-crossgen.md` (SDM845 vs SM8250), and
`research/qualcomm/docs/trustzone-census.md` (FP6). None mentions `bathena`
[N]. GitHub code search returned 0 for `Defy_2021`, `bathena tz.img` and
`fpctzapp`, and 1 for `android_device_motorola_bathena tz.mbn` (the extract
itself), recorded in the SEARCH comment on issue #913 [N].

## 7. Honest negatives

1. **No payload was read.** Every statement is from metadata or a cited note.
2. **ISA is `[OPEN]`.** AArch64 inferred from the SoC, not proven from bytes.
3. **No ELF/phdr/segment analysis.** The five boot-chain images are not
   decomposed; the `fpctzapp` segment sizes cited in §5 come from
   `G_Stylus_5G-2-2022/gpu.md`, not from my own read.
4. **"Census-complete" is relative to the LineageOS extract**, not to the
   factory image. Other TEE partitions may exist that this extract omits.
5. **The size table is a corpus distribution, not a format constant.**
   Defy_2021's values are common sizes, not proven partition capacities.
6. **`bathena` ≠ the SM7325 siblings.** Different SoC (SM6115), different
   extract (17 lines), different row count (5 vs Edge_30's 77); not merged.
7. **The `fpctzapp` 2,965,148 B figure is computed from the 9 matrix rows**,
   while `other-fingerprint.md`'s 7,821,683 B counts `fpctzapp`+`goodixfp`
   across 18 rows. They are different sets; I do not conflate them.

## 8. Rule 1 pass

| file | before | after |
|---|---|---|
| `docs/devices/motorola/Defy_2021/tz.md` | absent | created (this note) |
| `docs/REPO-STATE-MAP.md` | no Defy_2021 tz row | unchanged |
| `research/fleet/other-fingerprint.md` | §3.2 figures verified | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row is
warranted: nothing here contradicts a prior claim.

## 9. Reproduce

Every command below was run on 2026-11-28 and exits 0.

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Defy_2021']; t=[r for r in d if r['blob_family']=='tz']
print('device rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d))
print('families',dict(Counter(r['blob_family'] for r in d)))
print('tz rows',len(t),'bytes',sum(int(r['size_bytes']) for r in t))
for r in t:
    print('%-16s %-10s %-12s %-10s %s'%(r['filename'],r['size_bytes'],r['md5_db'][:12],r['db_type'],r['db_path']))
    print('   corpus md5 count',sum(1 for x in rows if x['md5_db']==r['md5_db']))
fp=[r for r in d if 'fpctzapp' in r['filename']]
print('fpctzapp rows',len(fp),'bytes',sum(int(r['size_bytes']) for r in fp),'families',dict(Counter(r['blob_family'] for r in fp)))
for f in ('tz.img','devcfg.img','uefisecapp.img','hyp.img','keymaster.img'):
    print(f,Counter(int(x['size_bytes']) for x in rows if x['filename']==f).most_common(5))"
```

```bash
stat -c '%s %n' docs/devices/motorola/Defy_2021/gpu.md docs/devices/motorola/Defy_2021/tz.md
```

```bash
python3 -I -c "
import urllib.request
u='https://raw.githubusercontent.com/LineageOS/android_device_motorola_bathena/lineage-22.2/proprietary-firmware.txt'
t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
lines=[l.strip() for l in t.split(chr(10)) if l.strip() and not l.startswith('#')]
print('extract bytes',len(t.encode()),'firmware lines',len(lines))
tee=[l for l in lines if l.startswith(('devcfg','hyp','keymaster','tz.mbn','uefi_sec'))]
print('TEE lines',len(tee))
for l in tee: print('  ',l)
u2='https://raw.githubusercontent.com/LineageOS/android_device_motorola_bathena/lineage-22.2/proprietary-files.txt'
print('proprietary-files.txt bytes',len(urllib.request.urlopen(urllib.request.Request(u2,headers={'User-Agent':'open-device'}),timeout=60).read()))"
```

```bash
git log --all --oneline -- 'docs/devices/**/Defy_2021/tz.md'
ls -la docs/devices/motorola/Defy_2021/
grep -n 'Defy_2021' research/fleet/other-fingerprint.md docs/devices/motorola/G_Stylus_5G-2-2022/gpu.md | head -8
```

## Sources

| claim | source | access |
|---|---|---|
| 226 device rows / 562,085,430 B; 9 families; 5 tz rows / 7,450,624 B; five filenames, sizes, md5 prefixes, `db_type`, paths | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-28 |
| All five md5s corpus-unique; per-filename size distributions | same CSV | 2026-11-28 |
| `fpctzapp` 9 rows filed under `gpu`, 2,965,148 B | same CSV | 2026-11-28 |
| `bathena` codename, SM6115 SoC, 226-row inventory total | `upstream-contribution/blob-database/device-inventory.csv` | 2026-11-28 |
| 17 firmware lines; exactly five TEE `.mbn`→`.img` mappings; 494 B | `LineageOS/android_device_motorola_bathena` lineage-22.2 `proprietary-firmware.txt` | 2026-11-28 |
| `proprietary-files.txt` 11,394 B | same device tree | 2026-11-28 |
| Defy_2021 = `fpctzapp`+`goodixfp`, 7,821,683 B, 21-device fleet | `research/fleet/other-fingerprint.md` §3.2 | 2026-11-28 |
| `egtzappf`/`fpctzapp` segment-size identity | `docs/devices/motorola/G_Stylus_5G-2-2022/gpu.md:33` | 2026-11-28 |
| QSEE/PIL format contracts, corpus size law | `research/fleet/dsp-tz-map.md`, `research/fleet/qsee-crossgen.md`, `docs/devices/motorola/Edge_30/tz.md` | 2026-11-28 |
| `db_type` vocabulary gap | `research/fleet/other-tinysys.md` §8.4 | 2026-11-28 |
| GitHub code searches (4) and web search | recorded verbatim in issue #913 SEARCH comment | 2026-11-28 |
| No prior `tz.md` for Defy_2021 | `ls docs/devices/motorola/Defy_2021/`; `git log --all --oneline -- <path>` -> 0 commits | 2026-11-28 |
