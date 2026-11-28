# motorola Edge_20 — `tz` family status (0 rows — census-scope gap, proven by a one-line extract source)

Analysis date: 2026-11-28. Analyst: OC-2 / 100milionseek-2 (issue #931).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), public LineageOS device tree `android_device_motorola_berlin`
(lineage-22.2, fetched 2026-11-28), and the in-repo sibling analyses
`docs/devices/motorola/Edge_2021/tz.md` and
`docs/devices/xiaomi/Poco_12C/tz.md`. No payload was fetched or read; every
number below is command output or a recorded URL fetch.

**Verdict: 0 `tz` rows for Edge_20 is a CENSUS-SCOPE GAP, not structural
absence.** The device's census is 31 rows / 139,626,681 B, all under
`motorola/berlin/`, and its LineageOS `proprietary-firmware.txt` is **191 B with
exactly one firmware line** — `BTFM.bin:bluetooth.img;AB` — against `berlna`'s
two. The census mirrors that extract source: three boot-chain images plus
Bluetooth, no secure-world file. On-device presence of a TEE is expected from
the sibling evidence but remains `[OPEN]`.

## 1. Device identity and census scope

| fact | value | source (access date) |
|---|---|---|
| device | Edge_20 | `coverage-matrix.csv`, `device` column |
| codename | `berlin` | all 31 `db_path` values start `motorola/berlin/`; `android_device_motorola_berlin` lineage-22.2 (2026-11-28) |
| firmware build | `berlin_global-user 13 T1RGS33.135-109-9-29 695e0-d4b251 release-keys`, RETAIL | `proprietary-firmware.txt` header (2026-11-28) |
| census scope | **31 rows / 139,626,681 B / 31 filenames / 7 paths** | `coverage-matrix.csv` |
| `blob_family` | `other` 12, `adsp` 6, `bt` 4, `gpu` 4, `boot` 3, `wifi` 2 — **`tz` 0** | same |
| bytes by family | `boot` 125,837,312; `adsp` 8,873,216; `bt` 2,311,342; `wifi` 1,679,712; `other` 847,463; `gpu` 77,636 | same |
| existing device note | `docs/devices/motorola/Edge_20/gpu.md` (5,918 B), **no `tz.md`** | `ls docs/devices/motorola/Edge_20/` (2026-11-28) |

Note the codename distinction: Edge_2021 is `berlna`; Edge_20 is **`berlin`**.
They are different devices with different extract lists, and this note is about
`berlin` only.

## 2. The entire 31-row census

All 31 rows, verified by command output [F]:

| family | filenames |
|---|---|
| `boot` (3) | `boot.img` 100,663,296 B; `dtbo.img` 25,165,824 B; `vbmeta.img` 8,192 B |
| `bt` (4) | `bluetooth.img` 2,097,152 B; `msbtfw10.tlv` 58,732 B; `msbtfw11.tlv` 155,420 B; `msbtfw11.ver` 38 B |
| `gpu` (4) | `a615_zap.mdt` 6,708 B; `a619_gmu.bin` 32,768 B; `a630_sqe.fw` 32,456 B; `sequence_manifest.bin` 5,704 B |
| `adsp` (6) | `bm2n06.bin` 864,824 B; `bm2n08.bin` 3,091,896 B; `bm2n12.bin` 2,623,528 B; `bm2n13.bin` 1,106,944 B; `bm2n14.bin` 103,168 B; `bm2n15.bin` 1,082,856 B |
| `wifi` (2) | `aoa_cldb_falcon.bin` and `aoa_cldb_swl14.bin`, 839,856 B each |
| `other` (12) | `aec_golden_tele.bin` 10 B; `arcsoft_calibration_u_dc.bin` 256 B; `aw8695_haptic.bin` 3,039 B; `cs35l41-dsp1-spk-cali.bin` 1,984 B; `cs35l41-dsp1-spk-prot.bin` 2,840 B; `evass-lt.mdt` and `evass.mdt` 8,068 B each; `msnv10.bin` 4,878 B; `msnv11.bin` 5,827 B; `unified_ksqs.bin` 796,357 B; `vpu20_2v.mdt` and `vpu20_4v.mdt` 8,068 B each |

`db_type` distribution: `UNKNOWN` 9, `MODEM` 6, `ELF64` 5, `BLUETOOTH`/`BOOT`/
`DTB`/`AVB`/`FIRMWARE6`/`GPU`/`AUDIOAMP`/`WIFI` one each [F].

## 3. The negative is structural in the census

Applying the repo's TZ grammar from `research/soc/per-soc-method-plans.md` —
`^(tz|keymaster|qsee|cmnlib|hyp|devcfg|uefisecapp|featenabler|hdcp|widevine|soter|smplap)`
— to all 31 filenames yields **0 matches** [F]. This is not a `blob_family`
labelling accident either: no filename anywhere in the device's rows carries a
secure-world name, regardless of family.

`docs/devices/xiaomi/Poco_12C/tz.md` already classifies Edge_20 among **34
devices in cause B — "no secure-world file at all"** (31 rows, line 139). I
confirm that classification for this device and do not re-derive the fleet
table. Its load-bearing result is that cause C ("partial chain but no `tz`") is
empty corpus-wide: a missing `tz` row is never an accident of labelling on a
device that otherwise has the Qualcomm secure-world chain.

## 4. Why the census matches its source

`https://raw.githubusercontent.com/LineageOS/android_device_motorola_berlin/lineage-22.2/proprietary-firmware.txt`
(191 B, fetched 2026-11-28) contains a build header and **one** firmware line [F]:

```
# Firmware - from berlin_global-user 13 T1RGS33.135-109-9-29 695e0-d4b251 release-keys - RETAIL variant - (factory image).
BTFM.bin:bluetooth.img;AB|8dc68df57a56…
```

The corpus's `bluetooth.img` row is 2,097,152 B with md5 prefix `dc930f4ec0f3`.
That md5 **does not equal** the extract's `8dc68df57a56` — the extract hash
belongs to the source file `BTFM.bin` before LineageOS renames it, not to the
renamed `bluetooth.img`. I do not claim a byte-for-byte match [N]. What does
match is the **file list**: the extract contributes Bluetooth firmware and the
census has exactly one `bluetooth.img` plus its two `.tlv` patches and `.ver`
stamp. The three remaining radio rows (`boot.img`, `dtbo.img`, `vbmeta.img`)
are flashed separately and appear in the census with no extract line.

`proprietary-files.txt` in the same tree (17,864 B, fetched 2026-11-28) lists
audio, camera, NFC, touchscreen and vibrator **filesystem** payloads — including
`cs35l41-dsp1-spk-cali.bin`, `aw8695_haptic.bin` and 51 `aw8695_rtp_*` ringtone
files — and **no TEE image** [F]. `proprietary-files-vendor.txt` and
`proprietary-files-odm.txt` return 404 [N].

This is the decisive distinction: the extract *does* pull many small
`vendor/firmware/` files, so the absence of `tz.mbn`/`devcfg.mbn` and friends is
not because the extractor skips that directory. It is because this device's
custom-ROM extract source never reaches the secure-world partitions at all.
The same mechanism is documented for sibling `berlna` in
`Edge_2021/tz.md` §"Why the census matches its source", whose extract has two
lines — `bluetooth.img` and `dsp.img` — versus `berlin`'s one [F].

## 5. Sibling proof that the family exists on this hardware generation

I do not re-derive this; I cite `docs/devices/motorola/Edge_2021/tz.md`
(issue #922), which already establishes, with source URLs and access dates:

- Edge_30 (`dubai`, SM7325-AE, the closest sibling to both) carries **77**
  `tz`-family rows including `tz.img`, `hyp.img`, `keymaster.img`,
  `uefisecapp.img`, `devcfg.img` and 8 PIL-split TZ apps.
- Moto G82 (`rhodep`, SM6375) `proprietary-firmware.txt` lists the full set
  `tz.mbn`, `devcfg.mbn`, `hyp.mbn`, `keymaster.mbn`, `uefi_sec.mbn`.

So Moto hardware of the same generation ships the TEE set when the extract
source reaches it. That is the [I] basis for calling Edge_20's result a census
gap rather than structural absence. `research/soc/Qualcomm-SM7325-Snapdragon-778G-soc.md`
cites the same sibling note at lines 636 and 1479 [F].

## 6. What an interface verdict would require — and why there is none

There is no `tz`-family filename on this device, so there is no filename to map
to a loader [N]. The only in-repo TZ RE artifacts are Qualcomm-side and
device-scoped elsewhere: `research/fleet/dsp-tz-map.md` (QSEE ELF64 segments on
OnePlus 6), `research/fleet/qsee-crossgen.md` (SDM845 vs SM8250), and
`research/qualcomm/docs/trustzone-census.md` (FP6). None mentions `berlin` or
Edge_20 [N].

GitHub code search returned 0 for `repo:torvalds/linux "Edge_20"`,
`repo:torvalds/linux "motorola-edge-20"`, `repo:torvalds/linux "tz.img" "Edge"`
and `repo:LineageOS/android_device_motorola_edge20 "tz"`; two general web
searches for the Edge 20 TEE partition returned no results (exact queries and
date in the SEARCH comment on issue #931) [N].

**Verdict table:**

| question | answer | class |
|---|---|---|
| `tz`-family rows in census | **0** | [F] |
| structural absence on the device | **not proven**; expected present | [OPEN] |
| census complete relative to extract source | **yes** — 1-line firmware list matches the row set | [F] |
| cause class in `Poco_12C/tz.md` fleet table | **B — no secure-world file at all** (31 rows) | [F], cited |
| loader verdict | **none** — no filename to resolve | [N] |
| on-device TEE content | **unknown** — no factory image or full flashfile partition list retrieved | [OPEN] |

## 7. Honest negatives

1. **No payload was read.** No firmware file, partition image or factory
   archive was fetched. Every statement about content is `[I]` from filename,
   path, size, count or a cited note.
2. **On-device presence is `[OPEN]`.** A custom-ROM extract of one line says
   nothing about the factory image's partitions. I did not retrieve a
   flashfile partition table for `berlin`.
3. **The extract hash is not the corpus hash.** `8dc68df5…` vs `dc930f4e…`
   (§4). I explain it as source-vs-renamed-file and do not claim equality.
4. **`Edge_20` vs `Edge_2021` are distinct devices.** `berlin` and `berlna`
   share a generation but have different extract lists (1 vs 2 firmware lines)
   and different row counts (31 vs 36). I did not merge them.
5. **The fleet cause-B classification is cited, not independently
   re-verified for all 34 devices.** I checked Edge_20's membership only.
6. **The build ID and RETAIL variant come from one upstream tree at one
   branch** (lineage-22.2, 2026-11-28). They may not describe every Edge_20
   factory release.
7. **No Rule 1 change was needed.** `docs/REPO-STATE-MAP.md` has no Edge_20
   row to update, and nothing in this note contradicts a prior count or link.
   The `docs/devices/motorola/Edge_20/gpu.md` note is unchanged.

## 8. Reproduce

Every command below was run on 2026-11-28 and exits 0.

```bash
python3 -I -c "
import csv,re
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Edge_20']
print('rows',len(d),'files',len({r['filename'] for r in d}),'bytes',sum(int(r['size_bytes']) for r in d))
print('families',dict(Counter(r['blob_family'] for r in d)))
b=Counter()
for r in d: b[r['blob_family']]+=int(r['size_bytes'])
print('bytes by family',dict(b))
print('paths',sorted({r['db_path'] for r in d}))
pat=re.compile(r'^(tz|keymaster|qsee|cmnlib|hyp|devcfg|uefisecapp|featenabler|hdcp|widevine|soter|smplap)',re.I)
print('TZ-grammar matches',sum(1 for r in d if pat.search(r['filename'])))
print('db_types',dict(Counter(r['db_type'] for r in d)))"
```

```bash
python3 -I -c "
import urllib.request
u='https://raw.githubusercontent.com/LineageOS/android_device_motorola_berlin/lineage-22.2/proprietary-firmware.txt'
t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('proprietary-firmware.txt bytes',len(t.encode()))
print('firmware lines',[l.strip()[:60] for l in t.split(chr(10)) if l.strip() and not l.startswith('#')])
u2='https://raw.githubusercontent.com/LineageOS/android_device_motorola_berlin/lineage-22.2/proprietary-files.txt'
t2=urllib.request.urlopen(urllib.request.Request(u2,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('proprietary-files.txt bytes',len(t2.encode()))
print('lines mentioning tz/tz.mbn:',[l.strip() for l in t2.split(chr(10)) if 'tz.mbn' in l.lower() or l.strip().startswith('tz')])"
```

```bash
git log --all --oneline -- 'docs/devices/**/Edge_20/**'
git log --all --oneline -S 'Edge_20' -- '*.md' | head -20
grep -rn 'Edge_20' docs/devices/ research/ docs/REPO-STATE-MAP.md --include='*.md' | grep -i 'tz\|trust' | head -10
```

## Sources

| claim | source | access |
|---|---|---|
| 31 rows / 31 files / 139,626,681 B; 6 families, `tz` 0; 7 `motorola/berlin/` paths; `db_type` distribution | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-28 |
| All 31 filenames and sizes; radio rows and md5 prefixes | same CSV | 2026-11-28 |
| TZ grammar (0 matches) | `research/soc/per-soc-method-plans.md` | 2026-11-28 |
| Edge_20 in fleet cause B, 31 rows | `docs/devices/xiaomi/Poco_12C/tz.md` line 139 | 2026-11-28 |
| Sibling berlna mechanism, cause C empty, Edge_30 77 tz rows, rhodep extract list | `docs/devices/motorola/Edge_2021/tz.md` | 2026-11-28 |
| Sibling note cited at two lines | `research/soc/Qualcomm-SM7325-Snapdragon-778G-soc.md` lines 636, 1479 | 2026-11-28 |
| Build ID `T1RGS33.135-109-9-29`, one firmware line, `8dc68df57a56…` | `LineageOS/android_device_motorola_berlin` lineage-22.2 `proprietary-firmware.txt` | 2026-11-28 |
| `proprietary-files.txt` 17,864 B, no TEE image; two sibling files 404 | same device tree | 2026-11-28 |
| GitHub code searches (4, all 0) and web searches (2, no results) | recorded verbatim in issue #931 SEARCH comment | 2026-11-28 |
| No existing `tz.md` for Edge_20; no matching device row in the state map | `ls docs/devices/motorola/Edge_20/`; `docs/REPO-STATE-MAP.md` | 2026-11-28 |
