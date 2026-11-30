# google Pixel_7 — `cdsp` family status (0 rows — VERIFIED ABSENT across GS201; the Tensor structural law holds from GS101 to GS201)

Analysis date: 2026-11-30. Analyst: OC-2 / 100milionseek-2 (issue #1657).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), `device-inventory.csv`. The Tensor structural-absence law and 14-device
set come from `docs/devices/google/Pixel_6A/cdsp.md` (#1639, same session); the
absence method from `docs/devices/sony/Xperia_10_IV/cdsp.md` (#1909); the
same-device sibling from `docs/devices/google/Pixel_7/gpu.md` (#1658, OC-3); the
opposite capture-gap verdict from `docs/devices/oneplus/Nord_200/cdsp.md`
(#1387). All are cited, not re-derived. No payload was fetched or read; every
number is command output.

**Verdict: `cdsp` is VERIFIED ABSENT — 0 rows in a 44-row / 218,744,333-B
GS201 device slice, structurally.** This is the cross-generation confirmation
of #1639's law: all **5** GS201 devices and all **14** Tensor devices have zero
cdsp rows. Pixel_7 has **no modem image directory at all** — neither singular
`modem/image/` nor plural `modem/images/` — which removes even the ambiguity
#1639 had to resolve for bluejay's `modem.bin`.

## 1. Device and census scope

| fact | value | source (access date) |
|---|---|---|
| device | Pixel 7; codename **`panther`** | `device-inventory.csv` (`build_codename=panther`) |
| SoC | **Google Tensor GS201** | `device-inventory.csv` (`soc`) |
| device census | **44 rows / 218,744,333 B** in 6 families | `coverage-matrix.csv`; `device-inventory.csv` (`blob_rows_devices_sql=44`, `total_bytes_devices_sql=218744333`) |
| family split | `other` 27, `boot` 9, `gpu` 5, `tz` 1, `modem` 1, `wifi` 1, **`cdsp` 0** | `coverage-matrix.csv` |
| extract status | `extract_status_22.2=completes` | `device-inventory.csv` |
| prior device note | `gpu.md` (#1658) only; **no cdsp note** | `git log --all -- <path>` -> 0 |
| prior Pixel_7 cdsp mentions | 5 hits, all in `Pixel_6A/cdsp.md` (#1639) as context | `grep Pixel_7 ... | grep -i cdsp` |

The `gpu.md` sibling records **5 GPU rows** on this device and a complete
65/65 Pixel GPU census (#1658). That matters here: the device is well captured
in other families, so a cdsp zero is not a general extraction failure.

## 2. The three negatives

**(a) No cdsp rows.** `cdsp` = **0**; no `cdsp.mdt`, `cdsp.bNN`, `cdspr.jsn`,
and no filename containing `cdsp` or `turing` [F].

**(b) No `COMPUTE` rows.** The corpus has **880** `db_type=COMPUTE` rows and
**all 880 are cdsp** [F]. Pixel_7's `db_type` set is `UNKNOWN` 12, `AUDIOAMP`
6, `GPU` 5, `BOOT` 5, `ESIM` 4, `TOUCHSCREEN` 4, `SECURITY` 2, and one each of
`UEFIBOOT`, `DTB`, `CELL_WIFI_GPS_BLUETOOTH`, `AVB`, `NFC`, `WIFI_BLUETOOTH` —
**zero `COMPUTE`** [F]. This is the #1909 absence signature.

**(c) No modem image directory of either spelling.** The six `db_path` trees
are `radio` 14, `vendor/firmware` 21, `system/.../EuiccSupportPixel` 4,
`vendor/firmware/dauntless` 3, `vendor/etc/chre` 1,
`vendor/firmware/google` 1 [F]. Neither `modem/image/` nor `modem/images/`
appears — unlike bluejay (#1639), whose single plural `modem/images/modem.bin`
had to be explicitly excluded as a false positive.

## 3. Cross-generation confirmation

| generation | devices | cdsp rows | source |
|---|---|---:|---|
| GS101 (`Pixel_6`, `Pixel_6A`, `Pixel_6_Pro`) | 3 | **0** | #1639 |
| **GS201** (`Pixel_7`, `Pixel_7_Pro`, `Pixel_7a`, `Pixel_Fold`, `Pixel_Tablet`) | **5** | **0** | this note [F] |
| all Tensor (GS101 + GS201 + later) | **14** | **0** | #1639 law, re-verified [F] |

The 14-device set is printed by the reproduce command from `device-inventory.csv`;
I do not hand-type it (see #1639's recorded self-correction about a 15-name
draft). The #1639 verdict is therefore not a one-generation artefact: it holds
across the GS101 → GS201 transition, with different row counts, family shapes
and path sets (37 rows / 5 families for GS101 vs 44 rows / 6 families here).

## 4. Why this is structural, not a capture gap

#1387 classified Nord_200's zero as a **capture-scope gap** because a Qualcomm
DT declared a CDSP and the device lacked `modem/image`. Pixel_7 shares the
"no `modem/image`" property but differs on every other point:

| discriminator | Nord_200 / `dre` (#1387) | Pixel_6A / `bluejay` (#1639) | **Pixel_7 / `panther`** |
|---|---|---|---|
| SoC vendor | Qualcomm SM4350 | Google Tensor GS101 | **Google Tensor GS201** |
| platform cdsp DT proof | `qcom,cdsp-loader` | n/a | n/a |
| same-class cdsp counter-example | `denver`: 12 rows | none in 14 Tensor | **none in 5 GS201 or 14 Tensor** |
| modem image dir | absent | plural `modem/images` only | **absent entirely** |
| verdict | capture gap | structural absence | **structural absence** |

The absence of a modem image directory alone is not decisive — #1387 shows it
can accompany a real CDSP. What is decisive here is the **14/14 class zero**
with no counter-example across two Tensor generations, combined with three
independent negatives (no rows, no `COMPUTE`, no cdsp filenames). The class is
labelled `[I]`, inferred from corpus uniformity rather than a vendor statement.

## 5. Verdict table

| question | answer | class |
|---|---|---|
| cdsp rows | **0** | [F] |
| cdsp/turing filenames | **0** | [F] |
| `db_type=COMPUTE` rows | **0** (880/880 corpus COMPUTE rows are cdsp) | [F] |
| modem image dir | **neither singular nor plural** | [F] |
| GS201 devices with cdsp | **0 of 5** | [F] |
| Tensor devices with cdsp | **0 of 14** | [F] |
| sibling family capture | `gpu` 5 rows; complete 65/65 Pixel census (#1658) | [F]/[S, prior] |
| extract status | `completes` | [F] |
| verdict | **structural absence** | [I] |
| Qualcomm `qcom,cdsp-loader` | `[N]` — not applicable | [N] |
| payload internals | `[N]` — no cdsp payload exists | [N] |

## 6. Honest negatives

1. **No payload was read.** No cdsp payload exists in this census slice.
2. **No DSP-of-any-kind claim.** Tensor may contain other DSP blocks; only the
   corpus `cdsp` family is absent.
3. **No Qualcomm DT proof.** #1387's loader reasoning does not apply and is
   not reused.
4. **Structural class is `[I]`** — inferred from 14/14 + three negatives, not
   from a vendor statement.
5. **No panther proprietary manifest was fetched this session.** #1658's
   TheMuppets fetch is cited as same-device context only, not as cdsp evidence.
6. **No `modem.bin` false positive to exclude** — this slice has no modem image
   directory at all; the singular/plural distinction from #1639 does not arise.
7. **Web coverage empty.** All four GitHub code queries returned 0; no
   third-party panther cdsp analysis. Recorded in SEARCH.

## 7. Rule 1 pass

| file | before | after |
|---|---|---|
| `docs/devices/google/Pixel_7/cdsp.md` | absent | created (this note) |
| `docs/devices/google/Pixel_7/gpu.md` | #1658 | unchanged (cited) |
| `docs/devices/google/Pixel_6A/cdsp.md` | #1639 | unchanged (Tensor law cited) |
| `docs/devices/oneplus/Nord_200/cdsp.md` | #1387 | unchanged (contrasted) |
| `sony/Xperia_10_IV/cdsp.md` | #1909 | unchanged (method cited) |
| `docs/REPO-STATE-MAP.md` | no Pixel_7 cdsp row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
the Tensor law is confirmed and extended, not contradicted.

## 8. Reproduce

Every command below was run on 2026-11-30 and exits 0.

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
inv=list(csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv')))
d=[r for r in rows if r['device']=='Pixel_7']
print('rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d))
print('families',dict(Counter(r['blob_family'] for r in d)))
print('cdsp rows',sum(1 for r in d if r['blob_family']=='cdsp'))
print('cdsp/turing filenames',[r['filename'] for r in d if 'cdsp' in r['filename'].lower() or 'turing' in r['filename'].lower()])
print('COMPUTE rows',sum(1 for r in d if r['db_type']=='COMPUTE'))
print('db_types',dict(Counter(r['db_type'] for r in d)))
print('paths',dict(Counter(r['db_path'] for r in d)))
print('modem/image',sum(1 for r in d if 'modem/image' in r['db_path']),'modem/images',sum(1 for r in d if 'modem/images' in r['db_path']))
allc=[r for r in rows if r['db_type']=='COMPUTE']
print('corpus COMPUTE',len(allc),'cdsp among them',sum(1 for r in allc if r['blob_family']=='cdsp'))
tensor=sorted({x['model'] for x in inv if 'Tensor' in (x.get('soc') or '')})
gs201=sorted({x['model'] for x in inv if 'GS201' in (x.get('soc') or '')})
cdsp_devs={r['device'] for r in rows if r['blob_family']=='cdsp'}
print('GS201 devices',len(gs201),'with cdsp',sorted(set(gs201)&cdsp_devs))
print('Tensor devices',len(tensor),'with cdsp',sorted(set(tensor)&cdsp_devs))
for x in inv:
    if x.get('model')=='Pixel_7':
        print('inv',x['vendor'],x['model'],x['build_codename'],x['soc'],x['blob_rows_devices_sql'],x['total_bytes_devices_sql'],x['extract_status_22.2'])
print('CSV rows',len(rows))"
```

```bash
git log --all --oneline -- 'docs/devices/**/Pixel_7/cdsp.md'
grep -rn 'Pixel_7' docs/devices/ research/ --include=*.md | grep -i cdsp | wc -l
```

The final `grep` returns **nonzero after this note is written**, because this
note names cdsp for this device. The **pre-edit** result was **0 for Pixel_7
cdsp analysis** (the 5 hits were in #1639's note, as recorded in SEARCH); the
difference is this note, not new prior art.

## Sources

| claim | source | access |
|---|---|---|
| 44 device rows / 218,744,333 B; 6-family split with cdsp 0; zero cdsp/turing filenames; zero COMPUTE; 6 `db_path` trees with no modem image dir; 880/880 COMPUTE rows are cdsp; 5 GS201 devices and 14 Tensor devices all with 0 cdsp; 33,917-row CSV | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-30 |
| `panther` codename, GS201 SoC, 44-row / 218,744,333-B inventory, `extract_status_22.2=completes` | `upstream-contribution/blob-database/device-inventory.csv` | 2026-11-30 |
| Tensor structural-absence law and 14-device set | `docs/devices/google/Pixel_6A/cdsp.md` (#1639) | 2026-11-30 |
| Absence method and COMPUTE label meaning | `docs/devices/sony/Xperia_10_IV/cdsp.md` (#1909), `research/fleet/other-gpu-compute.md` | 2026-11-30 |
| Same-device sibling and complete Pixel GPU census | `docs/devices/google/Pixel_7/gpu.md` (#1658) | 2026-11-30 |
| Opposite capture-gap verdict | `docs/devices/oneplus/Nord_200/cdsp.md` (#1387) | 2026-11-30 |
| GitHub code searches (4) | recorded verbatim in issue #1657 SEARCH comment | 2026-11-30 |
