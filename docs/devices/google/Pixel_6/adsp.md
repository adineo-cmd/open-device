# google Pixel_6 — `adsp` family status (0 rows — VERIFIED ABSENT, structurally: all 14 Tensor devices have zero adsp rows, and the corpus's adsp label is `MODEM`, not `COMPUTE`)

Analysis date: 2026-11-30. Analyst: OC-2 / 100milionseek-2 (issue #1627).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), `device-inventory.csv`. The 0-row adsp absence method comes from
`docs/devices/sony/Xperia_10/adsp.md` (#1897); the `bm2n` fleet grammar from
`research/laptop/qualcomm-adsp-bm2n-fleet.md` and
`qualcomm-adsp-bm2n-container-header.md`; the `.mdt` false-positive guard from
`Redmi_Note_8/adsp.md` (#1888). The Tensor class law for **cdsp** comes from
`Pixel_6A/cdsp.md` (#1639) and `Pixel_7/cdsp.md` (#1657); the device slice from
`Pixel_6/other.md` (#1633). All are cited, not re-derived. No payload was
fetched or read; every number is command output.

**Verdict: `adsp` is VERIFIED ABSENT — 0 rows in a 37-row / 321,519,223-B
GS101 device slice, structurally.** All **14** Tensor devices and all **3**
GS101 devices have zero adsp rows, while **73** non-Tensor devices carry adsp.
The three adsp-specific negatives hold: zero `adsp`/`dsp`/`bm2n`/`misound`
filenames, zero `.mdt` rows, and zero `db_type=MODEM` rows — and `MODEM`, not
`COMPUTE`, is the corpus's adsp label (3,281/3,281 adsp rows). I explicitly do
**not** transfer the #1909 `COMPUTE` test from cdsp to adsp.

## 1. Device and census scope

| fact | value | source (access date) |
|---|---|---|
| device | Pixel 6; codename **`oriole`** | `device-inventory.csv` (`build_codename=oriole`) |
| SoC | **Google Tensor GS101** | `device-inventory.csv` (`soc`) |
| device census | **37 rows / 321,519,223 B** in 5 families | `coverage-matrix.csv`; `device-inventory.csv` (`blob_rows_devices_sql=37`, `total_bytes_devices_sql=321519223`) |
| family split | `other` 25, `boot` 8, `modem` 2, `tz` 1, `wifi` 1, **`adsp` 0** | `coverage-matrix.csv` |
| extract status | `extract_status_22.2=completes` | `device-inventory.csv` |
| prior device note | `other.md` (#1633) only; **no adsp note** | `git log --all -- <path>` -> 0 |
| prior Pixel_6 adsp mentions | **0** | `grep 'Pixel_6\|oriole' docs research \| grep -i adsp` -> 0 |

The device is well captured: #1633 decomposed all 25 `other` rows into ten
exact groups with zero unclassified, including `aoc.bin`, dauntless EC and
Edge TPU. This is not a device whose firmware capture is broadly missing.

## 2. The adsp-correct absence signature

**(a) No adsp-named files.** Zero filenames contain `adsp`, `bm2n` or
`misound`, and zero have `dsp` as a standalone name component [F]. In
particular no `adsp.mdt`, `adsp.bNN`, `adsp2.mdt`, `adspr.jsn` or `bm2n*.bin`
row exists [F]. A naive substring search for `dsp` returns **6 files**, all
`cs35l41-dsp1-spk-{cali,diag,prot}.bin` and their `R-` prefixed twins —
**cs35l41 speaker-amplifier calibration rows** (`db_type=AUDIOAMP`,
`db_path=.../vendor/firmware`), not ADSP payloads [F]/[I]. The `dsp1` token is
a Cirrus Logic amplifier DSP-channel label, not Qualcomm ADSP; I exclude them
by requiring `dsp` to be a standalone component. The #1888 `.mdt` guard is
relevant only as a negative here: this slice has **0 `.mdt` files of any
family** [F], so there is no MDT false-positive set to filter.

**(b) No `db_type=MODEM` rows.** Corpus-wide, **all 3,281 `adsp` rows carry
`db_type=MODEM`** at **73 devices**, with 78 `.mdt` rows among them [F]. That
is the family's actual label. Pixel_6's `db_type` set is `UNKNOWN` 10,
`AUDIOAMP` 10, `boot` 4, `ESIM` 4, `SECURITY` 2, and one each of `UEFIBOOT`,
`DTB`, `CELL_WIFI_GPS_BLUETOOTH`, `AVB`, `TOUCHSCREEN`, `NFC`,
`WIFI_BLUETOOTH` — **zero `MODEM`** [F]. Note the family `modem` is a separate
axis: Pixel_6 has 2 `blob_family=modem` rows, but neither is `adsp`.

**(c) `COMPUTE` does not apply.** The corpus has **880** `db_type=COMPUTE`
rows and **all 880 are cdsp, 0 are adsp** [F]. #1909's Xperia absence note used
the zero-COMPUTE signature for cdsp; applying that test here to "prove" adsp
absence would be a methodology error. I record it and do not use it. The
adsp verdict rests on (a) and (b), not on a borrowed cdsp label.

## 3. Structural absence, not #1897's coverage artefact

| fact | count | class |
|---|---:|---|
| adsp rows on Pixel_6 | **0** | [F] |
| Tensor devices with adsp | **0 of 14** | [F] |
| GS101 devices with adsp | **0 of 3** | [F] |
| non-Tensor devices with adsp | **73** | [F] |
| corpus adsp rows / devices | 3,281 / 73, all `MODEM` | [F] |
| `extract_status_22.2` | `completes` | [F] |
| verdict | **structural absence** | [I] |

#1897 classified Xperia_10's 0-row adsp family as a **coverage artefact** —
but that device's `soc` cell was blank and `in_builds_csv=n`, so no silicon
argument was available. Here the SoC is known and the entire class is zero:
all 14 Tensor devices (GS101, GS201 and later) have 0 adsp rows, while 73
Qualcomm/other devices carry it. Combined with the complete #1633 capture and
`extract_status_22.2=completes`, the appropriate classification is a
platform-class absence in the corpus, `[I]` inferred from class uniformity —
not a capture failure on this device.

The cdsp class law (#1639/#1657) and this adsp result are **independent
observations that agree**: both DSP-family labels are empty across all 14
Tensor devices, but via different corpus labels (`cdsp`/`COMPUTE` vs
`MODEM`), so neither result is derived from the other.

## 4. Verdict table

| question | answer | class |
|---|---|---|
| adsp rows | **0** | [F] |
| adsp/bm2n/misound filenames or standalone `dsp` | **0** (6 naive `dsp1` amp files excluded) | [F]/[I] |
| `.mdt` files of any family | **0** (no false-positive set) | [F] |
| `db_type=MODEM` rows | **0** (3,281/3,281 corpus adsp rows are MODEM) | [F] |
| `db_type=COMPUTE` rows | 0 — **not used** as evidence (880/880 are cdsp) | [F]/[N] |
| Tensor devices with adsp | **0 of 14** | [F] |
| GS101 devices with adsp | **0 of 3** | [F] |
| extract status | `completes` | [F] |
| verdict | **structural absence** | [I] |
| audio DSP hardware claim | `[N]` — not made | [N] |
| bm2n container internals | `[N]` — no payload read | [N] |

## 5. Honest negatives

1. **No payload was read.** No adsp payload exists in this census slice; no
   ELF header, phdr count, segment sizes or container grammar are claimed.
2. **No hardware claim.** Tensor SoCs may contain audio DSP blocks; this note
   concerns only the corpus `adsp` family. #1897's "no on-device ADSP claim"
   is followed for the same reason.
3. **`COMPUTE` is not an adsp label.** 880/880 COMPUTE rows are cdsp; I do not
   reuse #1909's test.
4. **Structural class is `[I]`** — inferred from 14/14 plus three negatives,
   not from a vendor statement.
5. **No Qualcomm-specific reasoning.** The `qcom,cdsp-loader`, `mdt_loader`
   and bm2n container notes (#1888, `research/laptop/qualcomm-adsp-*`) are
   Qualcomm-platform material; cited for method only, not applied to Tensor.
6. **The oriole manifest from #1633 is context only** — not re-fetched this
   session, and no adsp-named entry was recorded there.
7. **Web coverage empty.** All four GitHub code queries returned 0; no
   third-party oriole adsp analysis. Recorded in SEARCH.

## 6. Rule 1 pass

| file | before | after |
|---|---|---|
| `docs/devices/google/Pixel_6/adsp.md` | absent | created (this note) |
| `docs/devices/google/Pixel_6/other.md` | #1633 | unchanged (device slice cited) |
| `docs/devices/google/Pixel_6A/cdsp.md`, `Pixel_7/cdsp.md` | #1639/#1657 | unchanged (class law cited) |
| `docs/devices/sony/Xperia_10/adsp.md` | #1897 | unchanged (absence method cited) |
| `Redmi_Note_8/adsp.md` | #1888 | unchanged (.mdt guard cited) |
| `research/laptop/qualcomm-adsp-*.md` | own bm2n grammar | unchanged |
| `docs/REPO-STATE-MAP.md` | no Pixel_6 adsp row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
all cited claims are confirmed; the adsp-in-Tensor observation is an addition.

## 7. Reproduce

Every command below was run on 2026-11-30 and exits 0.

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
inv=list(csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv')))
d=[r for r in rows if r['device']=='Pixel_6']
print('rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d))
print('families',dict(Counter(r['blob_family'] for r in d)))
print('adsp rows',sum(1 for r in d if r['blob_family']=='adsp'))
import re
print('naive dsp substring',[r['filename'] for r in d if 'dsp' in r['filename'].lower()])
print('strict adsp names',[r['filename'] for r in d if 'adsp' in r['filename'].lower() or 'bm2n' in r['filename'].lower() or 'misound' in r['filename'].lower() or re.search(r'(^|[^a-z0-9])dsp([^a-z0-9]|$)',r['filename'].lower())])
print('mdt files',[r['filename'] for r in d if '.mdt' in r['filename'].lower()])
print('MODEM rows',sum(1 for r in d if r['db_type']=='MODEM'))
print('COMPUTE rows',sum(1 for r in d if r['db_type']=='COMPUTE'))
print('db_types',dict(Counter(r['db_type'] for r in d)))
a=[r for r in rows if r['blob_family']=='adsp']
print('corpus adsp rows',len(a),'devices',len({r['device'] for r in a}))
print('corpus adsp db_types',dict(Counter(r['db_type'] for r in a)))
print('corpus adsp mdt',sum(1 for r in a if '.mdt' in r['filename'].lower()))
allc=[r for r in rows if r['db_type']=='COMPUTE']
print('corpus COMPUTE',len(allc),'adsp among them',sum(1 for r in allc if r['blob_family']=='adsp'),'cdsp among them',sum(1 for r in allc if r['blob_family']=='cdsp'))
adsp_devs={r['device'] for r in a}
tensor=sorted({x['model'] for x in inv if 'Tensor' in (x.get('soc') or '')})
gs101=sorted({x['model'] for x in inv if 'GS101' in (x.get('soc') or '')})
print('Tensor devices',len(tensor),'with adsp',sorted(set(tensor)&adsp_devs))
print('GS101 devices',len(gs101),'with adsp',sorted(set(gs101)&adsp_devs))
for x in inv:
    if x['model']=='Pixel_6':
        print('inv',x['vendor'],x['model'],x['build_codename'],x['soc'],x['blob_rows_devices_sql'],x['total_bytes_devices_sql'],x['extract_status_22.2'])
print('CSV rows',len(rows))"
```

```bash
git log --all --oneline -- 'docs/devices/**/Pixel_6/adsp.md'
grep -rn 'Pixel_6\|oriole' docs/devices/ research/ --include=*.md | grep -i adsp | wc -l
```

The final `grep` returns **nonzero after this note is written**, because this
note names adsp for this device. The **pre-edit** result was **0**, recorded in
the SEARCH comment; the difference is this note, not new prior art.

## Sources

| claim | source | access |
|---|---|---|
| 37 device rows / 321,519,223 B; 5-family split with adsp 0; zero strict adsp/bm2n/misound/standalone-dsp filenames (6 naive `dsp1` amp files excluded); zero .mdt; zero MODEM; 3,281 corpus adsp rows all MODEM at 73 devices with 78 .mdt; 880/880 COMPUTE rows are cdsp, 0 adsp; 14 Tensor and 3 GS101 devices with 0 adsp; 33,917-row CSV | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-30 |
| `oriole` codename, Tensor GS101 SoC, 37-row / 321,519,223-B inventory, `extract_status_22.2=completes` | `upstream-contribution/blob-database/device-inventory.csv` | 2026-11-30 |
| 0-row adsp absence method and coverage-artefact caveat | `docs/devices/sony/Xperia_10/adsp.md` (#1897), `Xperia_10_Plus/adsp.md`, `Xperia_1_II/adsp.md` | 2026-11-30 |
| bm2n fleet grammar and `.mdt` false-positive guard | `research/laptop/qualcomm-adsp-bm2n-fleet.md`, `qualcomm-adsp-bm2n-container-header.md`, `Redmi_Note_8/adsp.md` (#1888) | 2026-11-30 |
| Tensor class law (cdsp) and complete device slice | `Pixel_6A/cdsp.md` (#1639), `Pixel_7/cdsp.md` (#1657), `Pixel_6/other.md` (#1633) | 2026-11-30 |
| GitHub code searches (4) | recorded verbatim in issue #1627 SEARCH comment | 2026-11-30 |
