# samsung Galaxy_Tab_A7_Wifi — `cdsp` family status (0 rows — VERIFIED CENSUS GAP, not structural absence: the gta4l-common vendor manifest ships the CDSP userspace stack, five `.mdt` rows are all non-cdsp)

Analysis date: 2026-11-30. Analyst: OC-2 / 100milionseek-2 (issue #1117).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 rows),
`device-inventory.csv`. The SM6115 CDSP verdict comes from
`docs/devices/samsung/Galaxy_Tab_A7_LTE/cdsp.md` (#1108, which fetched mainline
`sm6115.dtsi:2914-2915`); the device census from this device's device-package
notes (#505); the `.mdt` guard from `research/fleet/pil-metadata-sweep.md` and
the Sony cdsp notes. All cited, not re-derived. The gta4l-common vendor
manifest was fetched this session. No payload was read.

**Verdict: `cdsp` is VERIFIED ABSENT from the census (0 rows) but is a CENSUS
GAP `[I]`, not structural absence.** The public `gta4l-common` vendor makefile
(68,228 B / 813 lines, fetched 2026-11-30) ships CDSP **userspace** —
`libcdsprpc`, `cdsprpcd`, `libcdsp_default_listener`, `libsysmon_cdsp_skel`,
plus the `vendor.qti.cdsprpc-service.rc` init entry — proving a CDSP stack for
this device family, while shipping **zero `cdsp*.mdt`/`cdsp.bNN` payloads**.
The five `.mdt` rows in the census are all non-cdsp. Manufacturing packaging,
not silicon, explains the zero.

## 1. Device and census scope

| fact | value | source |
|---|---|---|
| device / codename | Galaxy Tab A7 Wifi / `gta4lwifi` | `device-inventory.csv` [F] |
| inventory `soc` | **blank** — SM6115 identification via #1108/#1114 | [S, via prior] |
| device census | **38 rows / 336,002,819 B** in 6 families | `coverage-matrix.csv` [F] |
| family split | other 21, gpu 7, boot 6, wifi 2, bt 1, modem 1, **`cdsp` 0** | `coverage-matrix.csv` [F] |
| `extract_status_22.2` | `fails`; `count_csv_total=33` vs 38 rows (delta 5) | `device-inventory.csv` [F]/[U] |
| prior device notes | `boot/bt/gpu/modem/wifi` (#505), `adsp` (#1114), `other` (#1120) | no cdsp note |

Same-generation control: the LTE twin has **47 rows / 336,045,815 B** and also
0 cdsp rows ([#1108]) [F]. Two SM6115 Samsung packagings, same zero — not a
wifi-variant-specific extract failure.

## 2. The three negatives and the five `.mdt` guards

**(a)** 0 `blob_family=cdsp` rows; zero filenames containing `cdsp` [F].
**(b)** 0 `db_type=COMPUTE` rows [F]. (**Note:** cdsp is the corpus's only
COMPUTE-labelled family — 880/880 — but the primary verdict here does not
rest on that label alone [F, via prior].)
**(c)** No `modem/image/` path at all — the corpus's 63 cdsp devices use that
directory; this device's paths are `radio`, `vendor/etc`, `vendor/firmware`,
`vendor/firmware/wlan/qca_cld` [F].

Five `.mdt` rows could be misread as CDSP by a substring or ELF search. All
five are other families [F]/[I, via prior]:

| filename | bytes | family | md5 prefix | role |
|---|---:|---|---|---|
| `a620_zap.mdt` | 6,860 | gpu | `a99d8d3e89` | Adreno ZAP shader header |
| `a650_zap.mdt` | 6,860 | gpu | `91c1429b09` | Adreno ZAP shader header |
| `a702_zap.mdt` | 6,708 | gpu | `ba56226929` | Adreno ZAP wrapper (SM6115) |
| `ipa_fws.mdt` | 7,020 | modem | `50b4741bbb` | IPA firmware header |
| `scuba_ipa_fws.mdt` | 6,868 | other | `67adcd142d` | SM6115 IPA header |

The first three are assigned by `research/fleet/gpu-bdwlan.md` and
`research/laptop/qualcomm-adreno-a650-fleet.md` §4; the last two by
`other.md` (#1120) and `modem.md` (#505) on this device. None carries a
`cdsp` name. **5 of 5 false positives eliminated.**

## 3. The new manifest evidence [F]

`TheMuppets/proprietary_vendor_samsung_gta4l-common` lineage-22.2
`gta4l-common-vendor.mk` — fetched 2026-11-30, **68,228 B / 813 lines** —
contains **5 cdsp lines** [F]:

- `vendor/samsung/gta4l-common/proprietary/vendor/etc/init/vendor.qti.cdsprpc-service.rc`
- userspace entries: `libcdsp_default_listener`, `libcdsprpc`,
  `libsysmon_cdsp_skel`, `cdsprpcd`

That is the CDSP RPC daemon, its listener, the system-monitor skeleton and an
init rc — a shipped compute-DSP software stack [F]/[I]. The same manifest has
**0 `cdsp.mdt`, 0 `cdsp.bNN`, 0 `cdspr.jsn`** entries [F]. So the firmware
payloads are not exposed as separate vendor files, exactly the packaging
mechanism #1108 documented for the LTE twin. This is the wifi-specific proof
that was not in #1108 and is the new contribution here.

Search also found the same `cdsp` naming in `crdroidandroid`,
`quickman1001`, `NRanjan-17` gta4l-common vendor manifests and in three public
device-tree `Android.mk` files (4 + 3 hits); I fetched one representative
manifest rather than all seven.

## 4. Class: census gap, not structural absence

| discriminator | Tensor devices (#1639/#1657) | **gta4lwifi (this note)** |
|---|---|---|
| SoC | Google Tensor, no Qualcomm CDSP DT | Qualcomm SM6115, `qcom,sm6115-cdsp-pas` [S, via prior] |
| userspace stack in vendor manifest | none found | **CDSP RPC libs + rc shipped** [F] |
| cdsp firmware in vendor manifest | n/a | **0 payload entries** [F] |
| corpus cdsp rows | 0 of 14 | 0, but sibling family ships userspace |
| verdict | structural absence | **census gap `[I]`** |

This is the opposite class from the Tensor notes: there the absence was the
whole DSP ecosystem; here the ecosystem is present in public vendor sources
and only the firmware payloads are missing from the census. I do **not** apply
Tensor-style structural reasoning.

## 5. Verdict table

| question | answer | class |
|---|---|---|
| cdsp rows | **0** | [F] |
| cdsp-named filenames | **0** | [F] |
| `db_type=COMPUTE` rows | 0 | [F] |
| `.mdt` false positives | **5, all non-cdsp** | [F]/[I] |
| `modem/image` path | 0 | [F] |
| CDSP userspace in public manifest | **5 lines** (4 libs + rc) | [F] |
| CDSP firmware payloads in manifest | **0** | [F] |
| verdict | **census gap**, not structural absence | [I] |
| firmware location in Samsung modem image | `[OPEN]` — needs payload | [U] |
| board-level CDSP enablement on gta4lwifi | `[OPEN]` — #1108 leaves it open | [U] |

## 6. Honest negatives

1. No payload read — no ELF, phdr, segment or container claim.
2. No claim that this specific board enables the SoC-level CDSP node;
   #1108 explicitly leaves variant enablement `[OPEN]`.
3. No claim about firmware bytes inside Samsung's modem.bin; the "integrated
   in modem partition" account is inherited from #1108 `[I, via prior]`.
4. Only one of the four public vendor manifests and three device-tree files
   was fetched; the others are recorded as search hits.
5. Manifest presence proves names, not byte identity with any payload.
6. `extract_status=fails` and the 38-vs-33 count delta remain unexplained `[U]`.
7. Web coverage: 4 queries; all content-level hits were public gta4l-common
   manifests/trees or our own repo — no third-party cdsp analysis for this
   variant.

## 7. Rule 1 pass

| file | before | after |
|---|---|---|
| `cdsp.md` | absent | created (this note) |
| `Galaxy_Tab_A7_LTE/cdsp.md` (#1108) | owns SM6115 census-gap verdict | unchanged (cited) |
| `boot/bt/gpu/modem/wifi.md` (#505), `adsp.md` (#1114), `other.md` (#1120) | present | unchanged |
| `research/fleet/pil-metadata-sweep.md`, Sony cdsp notes | own `.mdt` guard | unchanged |
| `docs/REPO-STATE-MAP.md` | no wifi-cdsp row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
#1108's verdict is confirmed and extended to the wifi variant.

## 8. Reproduce

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Galaxy_Tab_A7_Wifi']
print('rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d))
print('families',dict(Counter(r['blob_family'] for r in d)))
print('cdsp rows',sum(1 for r in d if r['blob_family']=='cdsp'))
print('cdsp filenames',[r['filename'] for r in d if 'cdsp' in r['filename'].lower()])
print('COMPUTE rows',sum(1 for r in d if r['db_type']=='COMPUTE'))
print('mdt rows',[(r['filename'],r['size_bytes'],r['blob_family']) for r in sorted(d,key=lambda r:r['filename']) if '.mdt' in r['filename']])
print('modem/image paths',sum(1 for r in d if 'modem/image' in r['db_path']))
l=[r for r in rows if r['device']=='Galaxy_Tab_A7_LTE']
print('LTE rows',len(l),'bytes',sum(int(r['size_bytes']) for r in l),'cdsp',sum(1 for r in l if r['blob_family']=='cdsp'))
cd={r['device'] for r in rows if r['blob_family']=='cdsp'}
print('corpus cdsp devices',len(cd))
print('SM6115 cdsp devices',[m for m in ('Defy_2021','Moto_G30','Pro_1X') if m in cd])
allc=[r for r in rows if r['db_type']=='COMPUTE']
print('corpus COMPUTE',len(allc),'cdsp among them',sum(1 for r in allc if r['blob_family']=='cdsp'))
print('CSV rows',len(rows))"
```

```bash
python3 -I -c "
import urllib.request
u='https://raw.githubusercontent.com/TheMuppets/proprietary_vendor_samsung_gta4l-common/lineage-22.2/gta4l-common-vendor.mk'
t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('bytes',len(t.encode()),'lines',len(t.split(chr(10))))
ls=[l.strip() for l in t.split(chr(10)) if 'cdsp' in l.lower()]
print('cdsp lines',len(ls))
for l in ls: print(' ',l[:120])
print('firmware payload entries',sum(1 for l in ls if '.mdt' in l or '.b' in l.split('/')[-1]))"
```

## Sources

| claim | source | access |
|---|---|---|
| 38 device rows, 0 cdsp, 5 non-cdsp `.mdt`, zero COMPUTE/modem-image; LTE twin 47/0; 63 corpus cdsp devices; 880/880 COMPUTE=cdsp | `coverage-matrix.csv` | 2026-11-30 |
| Codename, blank `soc`, `extract_status`, count delta | `device-inventory.csv` | 2026-11-30 |
| SM6115 CDSP DT, Samsung packaging, census-gap verdict | `Galaxy_Tab_A7_LTE/cdsp.md` (#1108) | 2026-11-30 |
| Device family notes | `boot/bt/gpu/modem/wifi.md` (#505), `adsp.md` (#1114), `other.md` (#1120) | 2026-11-30 |
| 5 cdsp userspace/init lines, 0 payload entries, 68,228 B / 813 lines | TheMuppets `proprietary_vendor_samsung_gta4l-common` lineage-22.2 `gta4l-common-vendor.mk` | 2026-11-30 |
| GitHub code searches (4) | recorded verbatim in issue #1117 SEARCH comment | 2026-11-30 |
