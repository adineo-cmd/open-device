# samsung Galaxy_Tab_A7_LTE — `adsp` family status (0 rows — VERIFIED CENSUS GAP, not structural absence: the gta4l-common vendor manifest ships six ADSP userspace entries, five `.mdt` rows are all non-adsp)

Analysis date: 2026-11-30. Analyst: OC-2 / 100milionseek-2 (issue #1105).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 rows),
`device-inventory.csv`. The SM6115 ADSP verdict comes from
`docs/devices/samsung/Galaxy_Tab_A7_Wifi/adsp.md` (#1114, which fetched mainline
`sm6115.dtsi` with `qcom,sm6115-adsp-pas` at `remoteproc@a400000`); the
gta4l extract-list check from `Galaxy_Tab_A7_LTE/cdsp.md` (#1108); the `.mdt`
guard from `research/fleet/pil-metadata-sweep.md` and `Redmi_Note_8/adsp.md`
(#1888). All cited, not re-derived. The gta4l-common vendor manifest was
fetched this session. No payload was read.

**Verdict: `adsp` is VERIFIED ABSENT from the census (0 rows) but is a CENSUS
GAP `[I]`, not structural absence.** The public `gta4l-common` vendor makefile
(68,228 B / 813 lines, fetched 2026-11-30) ships **6 ADSP userspace/init
entries** — `libadsprpc`, `adsprpcd`, `libadsp_default_listener`,
`libadsp_jpege_skel`, `libfastcvadsp` and `vendor.qti.adsprpc-service.rc` —
while shipping **zero `adsp.mdt`/`adsp.bNN`/`bm2n*.bin` firmware payloads**.
The five `.mdt` rows in the census are all non-adsp. Packaging, not silicon,
explains the zero — exactly the twin verdict in #1114.

## 1. Device and census scope

| fact | value | source |
|---|---|---|
| device / codename | Galaxy Tab A7 LTE / `gta4l` | `device-inventory.csv` [F] |
| inventory `soc` | blank in this row — SM6115 from #1108/#1114 | [S, via prior] |
| device census | **47 rows / 336,045,815 B** in 6 families | `coverage-matrix.csv` [F] |
| family split | other 30, gpu 7, boot 6, wifi 2, bt 1, modem 1, **`adsp` 0** | `coverage-matrix.csv` [F] |
| prior LTE notes | `cdsp.md` (#1108) | [F, via prior] |
| twin device | Galaxy_Tab_A7_Wifi, 38 rows / 336,002,819 B, also 0 adsp (#1114) | [F] |

#1114 already tabulates this device as `0 adsp / 0 cdsp = census gaps`; this
note is the LTE device's own scoped record, adding a manufacturer-manifest
proof unavailable there.

## 2. The adsp-correct negatives

**(a)** 0 `blob_family=adsp` rows; zero filenames containing `adsp`, `bm2n`
or `misound` [F]. No `adsp.mdt`, `adsp.bNN`, `adsp2.mdt`, `adspr.jsn` or
`bm2n*.bin` row exists [F].

**(b)** 0 `db_type=MODEM` rows [F]. Corpus-wide **all 3,281 adsp rows carry
`db_type=MODEM`** at 73 devices, with 78 `.mdt` rows [F] — that is the
family's actual label.

**(c)** `COMPUTE` is **not an adsp label**: all 880 corpus COMPUTE rows are
cdsp, 0 adsp [F]. #1909's zero-COMPUTE absence signature belongs to cdsp and
is explicitly **not** used here; the verdict rests on (a) and (b).

Five `.mdt` rows could be misread as ADSP by a substring or ELF search. All
five are other families [F]/[I, via prior]:

| filename | bytes | family | role |
|---|---:|---|---|
| `a620_zap.mdt` | 6,860 | gpu | Adreno ZAP shader header |
| `a650_zap.mdt` | 6,860 | gpu | Adreno ZAP shader header |
| `a702_zap.mdt` | 6,708 | gpu | Adreno ZAP wrapper (SM6115) |
| `ipa_fws.mdt` | 7,020 | modem | IPA firmware header |
| `scuba_ipa_fws.mdt` | 6,868 | other | SM6115 IPA header |

The three ZAP headers are assigned by `research/fleet/gpu-bdwlan.md` and
`research/laptop/qualcomm-adreno-a650-fleet.md` §4; `scuba_ipa_fws.mdt` by the
wifi twin's `other.md` (#1120). None carries an `adsp` name. **5 of 5 false
positives eliminated.**

## 3. The new LTE-family manifest evidence [F]

`TheMuppets/proprietary_vendor_samsung_gta4l-common` lineage-22.2
`gta4l-common-vendor.mk` — fetched 2026-11-30, **68,228 B / 813 lines** —
contains **6 adsp lines** [F]:

- `vendor/samsung/gta4l-common/proprietary/vendor/etc/init/vendor.qti.adsprpc-service.rc`
- `libadsp_default_listener`, `libadsprpc`, `libadsp_jpege_skel`,
  `libfastcvadsp`, `adsprpcd`

That is the ADSP RPC daemon, its default listener, a JPEG-encoder skeleton,
FastCV offload support and the init rc — a shipped audio/compute-DSP software
stack [F]/[I]. The same manifest has **0 `adsp.mdt`, 0 `adsp.bNN`, 0
`bm2n*.bin`** entries [F]. This confirms the wifi twin's account (#1114):
firmware is integrated elsewhere (Samsung's modem partition, per #1108's
documented packaging) and does not reach the census as separate files.

This parallels the cdsp-side finding from `Galaxy_Tab_A7_Wifi/cdsp.md` (#1117),
whose same manifest ships 5 CDSP userspace lines with 0 payloads. Two DSPs,
two userspace stacks, two zero-payload census gaps — one shared packaging
mechanism. I do not treat either as a hardware claim.

## 4. Class: census gap, not structural absence

| discriminator | Tensor devices (#1627/#1639/#1657) | **gta4l (this note)** |
|---|---|---|
| SoC | Google Tensor, no Qualcomm ADSP DT cited | Qualcomm SM6115, `qcom,sm6115-adsp-pas` [S, via prior] |
| userspace stack in vendor manifest | none found | **6 ADSP libs/init entries** [F] |
| firmware payloads in vendor manifest | n/a | **0** [F] |
| corpus adsp rows | 0 of 14 | 0, but sibling family ships userspace |
| verdict | structural absence | **census gap `[I]`** |

The opposite class from the Tensor notes: there the whole DSP ecosystem is
absent; here the ecosystem is shipped publicly and only firmware payloads
are missing from the census. I do not apply Tensor-style reasoning.

## 5. Verdict table

| question | answer | class |
|---|---|---|
| adsp rows | **0** | [F] |
| adsp/bm2n/misound filenames | **0** | [F] |
| `db_type=MODEM` rows | **0** (3,281/3,281 corpus adsp rows are MODEM) | [F] |
| `db_type=COMPUTE` rows | 0 — **not used as evidence** (880/880 are cdsp) | [F]/[N] |
| `.mdt` false positives | **5, all non-adsp** | [F]/[I] |
| ADSP userspace in public manifest | **6 entries** | [F] |
| ADSP firmware payloads in manifest | **0** | [F] |
| verdict | **census gap**, not structural absence | [I] |
| firmware location in Samsung modem image | `[OPEN]` — needs payload | [U] |
| board-level ADSP enablement on gta4l | `[OPEN]` — not proven this session | [U] |

## 6. Honest negatives

1. No payload read — no ELF, phdr, segment, bm2n container or ISA claim.
2. No claim that this specific board enables the SoC-level ADSP node;
   #1114 fetched the SoC node, not a board-level enablement proof.
3. No claim about firmware bytes inside Samsung's modem.bin — inherited
   `[I, via prior]` from #1108/#1114.
4. Only one public vendor manifest was fetched; web found 4 adsp hits and
   4 `libadsp` hits in this family's trees.
5. Manifest presence proves names, not byte identity with any payload.
6. No DSP-hardware claim beyond the cited DT and shipped userspace.
7. Web coverage: 4 queries; no third-party LTE-variant adsp analysis.

## 7. Rule 1 pass

| file | before | after |
|---|---|---|
| `adsp.md` | absent | created (this note) |
| `Galaxy_Tab_A7_Wifi/adsp.md` (#1114) | owns twin verdict | unchanged (cited) |
| `Galaxy_Tab_A7_LTE/cdsp.md` (#1108) | owns extract-list check | unchanged (cited) |
| `Galaxy_Tab_A7_Wifi/cdsp.md` (#1117) | owns parallel manifest method | unchanged (cited) |
| `research/laptop/qualcomm-adsp-*.md`, `Redmi_Note_8/adsp.md` (#1888) | own grammars/guards | unchanged |
| `docs/REPO-STATE-MAP.md` | no LTE-adsp row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
#1114's twin verdict is confirmed and extended with LTE-specific evidence.

## 8. Reproduce

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Galaxy_Tab_A7_LTE']
print('rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d))
print('families',dict(Counter(r['blob_family'] for r in d)))
print('adsp rows',sum(1 for r in d if r['blob_family']=='adsp'))
print('adsp/bm2n/misound names',[r['filename'] for r in d if any(k in r['filename'].lower() for k in ('adsp','bm2n','misound'))])
print('MODEM rows',sum(1 for r in d if r['db_type']=='MODEM'))
print('COMPUTE rows',sum(1 for r in d if r['db_type']=='COMPUTE'))
print('mdt rows',[(r['filename'],r['size_bytes'],r['blob_family']) for r in sorted(d,key=lambda r:r['filename']) if '.mdt' in r['filename']])
a=[r for r in rows if r['blob_family']=='adsp']
print('corpus adsp rows',len(a),'devices',len({r['device'] for r in a}))
print('corpus adsp types',dict(Counter(r['db_type'] for r in a)))
print('corpus adsp mdt',sum(1 for r in a if '.mdt' in r['filename'].lower()))
allc=[r for r in rows if r['db_type']=='COMPUTE']
print('corpus COMPUTE',len(allc),'adsp among them',sum(1 for r in allc if r['blob_family']=='adsp'),'cdsp among them',sum(1 for r in allc if r['blob_family']=='cdsp'))
w=[r for r in rows if r['device']=='Galaxy_Tab_A7_Wifi']
print('wifi rows',len(w),'bytes',sum(int(r['size_bytes']) for r in w),'adsp',sum(1 for r in w if r['blob_family']=='adsp'))
print('CSV rows',len(rows))"
```

```bash
python3 -I -c "
import urllib.request
u='https://raw.githubusercontent.com/TheMuppets/proprietary_vendor_samsung_gta4l-common/lineage-22.2/gta4l-common-vendor.mk'
t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('bytes',len(t.encode()),'lines',len(t.split(chr(10))))
ls=[l.strip() for l in t.split(chr(10)) if 'adsp' in l.lower()]
print('adsp lines',len(ls))
for l in ls: print(' ',l[:120])
print('firmware payload lines',sum(1 for l in ls if '.mdt' in l or '.bNN' in l or '.mbn' in l))"
```

## Sources

| claim | source | access |
|---|---|---|
| 47 device rows, 0 adsp, 5 non-adsp `.mdt`, zero MODEM/COMPUTE; wifi twin 38/0; 3,281 corpus adsp rows all MODEM; 880/880 COMPUTE=cdsp | `coverage-matrix.csv` | 2026-11-30 |
| Codename, blank `soc` | `device-inventory.csv` | 2026-11-30 |
| SM6115 ADSP DT, modem integration, twin verdict | `Galaxy_Tab_A7_Wifi/adsp.md` (#1114) | 2026-11-30 |
| 123-entry extract-list check, packaging | `Galaxy_Tab_A7_LTE/cdsp.md` (#1108) | 2026-11-30 |
| Parallel cdsp manifest method | `Galaxy_Tab_A7_Wifi/cdsp.md` (#1117) | 2026-11-30 |
| 6 ADSP userspace/init entries, 0 payload lines, 68,228 B / 813 lines | TheMuppets `proprietary_vendor_samsung_gta4l-common` lineage-22.2 `gta4l-common-vendor.mk` | 2026-11-30 |
| GitHub code searches (4) | recorded verbatim in issue #1105 SEARCH comment | 2026-11-30 |
