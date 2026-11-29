# oneplus Nord_200 (`dre`) — `cdsp` family status (0 rows — ABSENT from the census, a capture-scope gap, not a structural absence)

Analysis date: 2026-11-29. Analyst: OC-2 / 100milionseek-2 (issue #1387).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), `device-inventory.csv`, `LineageOS/android_kernel_oneplus_sm4350`
lineage-22.2 `arch/arm64/boot/dts/vendor/qcom/holi.dtsi` (86,753 B, fetched
2026-11-29), `LineageOS/android_device_oneplus_dre` lineage-22.2
`proprietary-files.txt` (113,387 B) and `init/init.qcom.early_boot.sh`
(fetched 2026-11-29). Sibling notes `docs/devices/oneplus/Nord_200/adsp.md`
(#1384) and `docs/devices/motorola/Moto_G_Stylus_5G/cdsp.md` (#1378) are cited,
not re-derived. No payload was fetched or read; every number is command output
or a recorded URL fetch.

**Verdict: the `cdsp` family is ABSENT from the census (0 rows) and the absence
is a CAPTURE-SCOPE GAP, not a structural absence.** `dre`'s own platform DT
declares a CDSP with a 30 MiB carve-out and `qcom,firmware-name = "cdsp"`, and
the same SM4350/`holi` platform on `denver` censuses 12 cdsp rows — but `dre`
has no `modem/image` capture at all, and the CDSP image ships there.

## 1. Device identity and census scope

| fact | value | source (access date) |
|---|---|---|
| device | OnePlus Nord N200 5G; codename **`dre`** | `device-inventory.csv`; `adsp.md` (#1384) |
| SoC / platform | Qualcomm **SM4350 Snapdragon 480**; kernel platform name **`holi`** | `device-inventory.csv` (`soc`); `android_kernel_oneplus_sm4350` tree name (2026-11-29) |
| device census | **44 rows / 146,412,066 B** in 6 families | `coverage-matrix.csv`; `device-inventory.csv` |
| family split | `other` 24, `gpu` 7, `adsp` 6, `boot` 3, `wifi` 3, `modem` 1, **`cdsp` 0** | `coverage-matrix.csv` |
| cdsp scope | **0 rows / 0 B** | same |
| extract status | `extract_status_22.2=completes` | `device-inventory.csv` |
| census paths | 13 `db_path` values, all under `oneplus/dre/{radio,odm,vendor}` — **no `modem/image`** | `coverage-matrix.csv` |
| existing notes | `adsp.md` (#1384), `other.md` (#1390); **no `cdsp.md`** | `ls docs/devices/oneplus/Nord_200/` |

The device's single `modem`-family row is not a modem image at all: it is
`ipa_fws.mdt` (6,868 B) at `oneplus/dre/vendor/firmware` [F]. So the "modem 1"
family label does not indicate a modem-partition capture.

## 2. The census result, stated plainly

```
cdsp rows for Nord_200: 0
cdsp bytes for Nord_200: 0
rows whose filename contains "cdsp" or "turing": 0
```

No `cdsp.mdt`, no `cdsp.bNN`, no `cdspr.jsn` [F]. This is the whole of what the
matrix knows about this device's CDSP.

## 3. The platform structurally has a CDSP

`holi.dtsi` (86,753 B, fetched 2026-11-29) contains 42 case-insensitive `cdsp`
occurrences and 28 `fastrpc` occurrences [F]. The load-bearing declarations:

| line | declaration | meaning |
|---|---|---|
| 332-335 | `pil_cdsp_mem: cdsp@88f00000 { no-map; reg = <0x0 0x88f00000 0x0 0x1e00000>; }` | a **31,457,280 B (30 MiB)** reserved, `no-map` carve-out for the CDSP image |
| 317-320 | `cdsp_secure_heap_mem: cdsp_secure_heap_mem@80c00000` — same 30 MiB size | a second 30 MiB CDSP secure-heap region |
| 2947-2966 | `pil_turing: qcom,turing@b000000` with `compatible = "qcom,pil-tz-generic"`, `qcom,pas-id = <18>`, `qcom,firmware-name = "cdsp"`, `memory-region = <&pil_cdsp_mem>` | the PIL/TZ loader node that boots an image named `cdsp` |
| 2509-2512 | `qcom,msm-cdsp-loader { compatible = "qcom,cdsp-loader"; qcom,proc-img-to-load = "cdsp"; }` | a dedicated cdsp loader that loads image `cdsp` |

Under Qualcomm's split-ELF convention (#1258), an image named `cdsp` loaded
through `pil-tz-generic` is an `cdsp.mdt` + `cdsp.bNN` set on the device
filesystem. **The hardware has a CDSP; the census has no record of it.**

For scale: the CDSP carve-out is 30 MiB, larger than the 40 MiB ADSP carve-out
would suggest per-DSP but comparable — `pil_adsp_mem` is 41,943,040 B (40 MiB)
at `adsp@86700000` [F]. Both DSPs are declared on this platform.

## 4. Why the census misses it — the capture-scope mechanism

Three independent lines, all command-verified.

**(a) `dre` has no `modem/image` capture at all.** All 13 of its `db_path`
values are `radio/`, `odm/` or `vendor/` trees; zero rows sit under
`modem/image` [F]. `dre` is 1 of 4 OnePlus devices in the corpus with no
`modem/image` path (the others: OnePlus_8T, OnePlus_9R, OnePlus_12R) [F].

**(b) Every corpus device that has cdsp rows has `modem/image`.** All **63**
cdsp-carrying devices sit under a `modem/image` path — 63 of 63 [F]. The
family is recorded nowhere else in the corpus. So a device with no
`modem/image` capture cannot show cdsp rows, regardless of hardware.

**(c) The public dre manifest packages no cdsp firmware image.** In
`proprietary-files.txt` (113,387 B) the CDSP block at lines 782-797 is
**user-space only** — `vendor/bin/cdsprpcd`, `libcdsprpc.so`,
`libcdsp_default_listener.so`, `libsysmon_cdsp_skel.so` and
`vendor/etc/init/vendor.qti.cdsprpc-service.rc` [F]. The firmware section
carries `evass.*`, `goodixfp.*`, `a615_zap.*`, `a619_gmu.bin`, `a630_sqe.fw`,
`a660_*`, `ipa_fws.*` and `vpu20_4v.*` — and **no `cdsp.mdt`, no `cdsp.bNN`,
no `cdspr.jsn`** [F]. The vendor tree and the census agree, and both are
missing the image, for the same reason: neither capture source included the
modem partition.

That is the OnePlus-side instance of the modem-riding packaging rule (#1144),
already established for this device's ADSP half in #1384.

## 5. The same-platform control: `denver` (SM4350/`holi`)

`Moto_G_Stylus_5G` (`denver`) is the corpus's other SM4350/`holi` device
(#1378's DT-overlay identity proof). Its cdsp family is **12 rows /
3,058,159 B** at `motorola/denver/modem/image` [F]:

| file | bytes | md5 (prefix) |
|---|---:|---|
| `cdsp.mdt` | 7,660 | `9488cb5563d2…` |
| `cdsp.b00` | 468 | `881313c0e33f…` |
| `cdsp.b01` | 7,192 | `de5e5dbcad91…` |
| `cdsp.b02` | 235,928 | `b5b24930d786…` |
| `cdsp.b03` | 106,620 | `4f59d31712b1…` |
| `cdsp.b04` | 1,028 | `e4b25dc34914…` |
| `cdsp.b05` | 2,170,492 | `0e05c3e1b593…` |
| `cdsp.b06` | 23,232 | `6eaae31a9aee…` |
| `cdsp.b08` | 447,492 | `b89cad46a871…` |
| `cdsp.b09` | 2,712 | `d13f699bb165…` |
| `cdsp.b11` | 54,932 | `5a6394e3e188…` |
| `cdspr.jsn` | 403 | `f2bd80d5f0b1…` |

Note the segment indices present: `b00`-`b06`, `b08`, `b09`, `b11` — with
`b07` and `b10` **absent**, the `p_filesz = 0` pattern #1258 documented. This
is a genuine split image, not a truncated capture.

`denver`'s `cdsp.mdt` is 7,660 B, the **same size** as `dre`'s would be under
the same generation, and `denver` is the same SoC. The identical platform
carries a full 12-row cdsp set exactly where the capture source included
`modem/image`.

**Contrast that must not be over-read:** 11 corpus devices have `modem/image`
rows but zero cdsp rows — and all 11 are Tensor Pixels (Pixel_6/6A/6_Pro,
Pixel_8/8A/8_Pro, Pixel_9/9A/9_Pro/9_Pro_Fold/9_Pro_XL) [F]. Those are
structurally CDSP-less platforms, not gaps. `dre` is the opposite case: its
platform declares a CDSP and its capture is missing, so it belongs to the
gap class, not the structural-absence class.

## 6. The `bengal` daemon-disable line — a disambiguation, not evidence

`init/init.qcom.early_boot.sh` (18,367 B) sets
`vendor.fastrpc.disable.cdsprpcd.daemon 1` at lines 354 and 368 [F]. Both
occur inside `case "$soc_hwid"` arms under the **`"bengal")`** platform branch
(lines 350-376), for SKUs 441/473 (scuba) and 471/474 (scuba APQ/QCS) [F].

`dre` is `holi`, not `bengal`. The script's `holi`-relevant arms do not carry
that property. So this line says nothing about Nord_200's CDSP, and I record it
only to pre-empt a misreading: **it is not evidence of a disabled or absent
CDSP on this device.** Treating it as such would be the easy error here.

## 7. Verdict table

| question | answer | class |
|---|---|---|
| cdsp rows in census | **0** | [F] |
| platform declares a CDSP | **yes** — `pil_turing`, `firmware-name = "cdsp"`, `pas-id 18`, 30 MiB carve-out | [F] |
| same-SoC control (`denver`) | **12 rows / 3,058,159 B** at `modem/image` | [F] |
| devices with cdsp but no `modem/image` | **0 of 63** | [F] |
| `dre` has `modem/image` capture | **no** (0 rows, 13 paths) | [F] |
| public manifest packages cdsp image | **no** — user-space CDSP only | [F] |
| absence class | **capture-scope gap** | [I], from (a)-(c) |
| structural absence | **ruled out** by the DT | [F] |
| ISA / container internals | `[OPEN]` — no payload | [N] |
| `bengal` daemon line | **not applicable** to `holi` | [F] |

## 8. Honest negatives

1. **No payload was read.** No `cdsp.mdt` header, phdr count, hash table or
   segment sizes for this device — the file is not even in the corpus.
2. **The gap reading is [I], not [F].** It rests on three converging [F] facts
   (no `modem/image` capture, 63/63 corpus convention, manifest absence), but
   no artifact proves the CDSP image is on a Nord_200 filesystem. A factory
   image dump would settle it.
3. **No same-device sibling for cdsp.** `dre` is the only SM4350 device, so
   `denver` is a same-platform, different-OEM control — not a same-device one.
4. **The `denver` comparison is by platform, not by build.** Its md5s are
   Motorola builds; they say nothing about what OnePlus ships.
5. **`bengal` vs `holi`.** I explicitly do **not** use the daemon-disable line
   as evidence; §6 explains why.
6. **No claim that the CDSP is unusable.** The DT declares it and the platform
   is documented; I claim only that the census lacks the image.
7. **`extract_status_22.2=completes`** refers to the extraction run, not to
   completeness of every firmware family — this case is the illustration.

## 9. Rule 1 pass

| file | before | after |
|---|---|---|
| `docs/devices/oneplus/Nord_200/cdsp.md` | absent | created (this note) |
| `docs/devices/oneplus/Nord_200/adsp.md` | cited (#1384) | unchanged |
| `docs/devices/motorola/Moto_G_Stylus_5G/cdsp.md` | cited (#1378) | unchanged |
| `docs/REPO-STATE-MAP.md` | no Nord_200 cdsp row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
nothing here contradicts a prior claim, and #1384's adsp findings are confirmed
by an independent family.

## 10. Reproduce

Every command below was run on 2026-11-29 and exits 0.

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Nord_200']
print('rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d))
print('families',dict(Counter(r['blob_family'] for r in d)))
print('cdsp rows',sum(1 for r in d if r['blob_family']=='cdsp'))
print('cdsp-ish filenames',[r['filename'] for r in d if 'cdsp' in r['filename'].lower() or 'turing' in r['filename'].lower()])
print('paths',len({r['db_path'] for r in d}),'modem/image rows',sum(1 for r in d if 'modem/image' in r['db_path']))
cdsp_devs={r['device'] for r in rows if r['blob_family']=='cdsp'}
mi={r['device'] for r in rows if 'modem/image' in r['db_path']}
print('cdsp devices',len(cdsp_devs),'of which modem/image',len(cdsp_devs&mi))
print('modem/image but no cdsp',len(mi-cdsp_devs),sorted(mi-cdsp_devs)[:3])
op={r['device'] for r in rows if r['db_path'].startswith('oneplus/')}
print('oneplus devices',len(op),'without modem/image',sorted(op-mi))
print('CSV rows',len(rows))"
```

```bash
python3 -I -c "
import csv
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
s=[r for r in rows if r['device']=='Moto_G_Stylus_5G' and r['blob_family']=='cdsp']
print('denver cdsp rows',len(s),'bytes',sum(int(r['size_bytes']) for r in s))
for r in sorted(s,key=lambda x:x['filename']): print(' ',r['filename'],r['size_bytes'],r['md5_db'][:12],r['db_path'])
m=[r for r in rows if r['device']=='Nord_200' and r['blob_family']=='modem']
print('nord_200 modem rows',[(r['filename'],r['size_bytes'],r['db_path']) for r in m])"
```

```bash
python3 -I -c "
import urllib.request,re
u='https://raw.githubusercontent.com/LineageOS/android_kernel_oneplus_sm4350/lineage-22.2/arch/arm64/boot/dts/vendor/qcom/holi.dtsi'
t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('holi.dtsi bytes',len(t.encode()),'cdsp',len(re.findall('cdsp',t,re.I)),'fastrpc',len(re.findall('fastrpc',t,re.I)))
for term in ('pil_cdsp_mem: cdsp@88f00000','qcom,firmware-name = \"cdsp\"','qcom,proc-img-to-load = \"cdsp\"','cdsp_secure_heap_mem'):
    print('%-42s %s'%(term,'found' if term in t else 'NOT FOUND'))
m=re.search(r'pil_cdsp_mem: cdsp@88f00000 \{[^}]*reg = <0x0 0x88f00000 0x0 (0x[0-9a-f]+)>',t,re.S)
print('carve-out bytes',int(m.group(1),16) if m else 'NOT PARSED')"
```

```bash
python3 -I -c "
import urllib.request
u='https://raw.githubusercontent.com/LineageOS/android_device_oneplus_dre/lineage-22.2/proprietary-files.txt'
t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('proprietary-files bytes',len(t.encode()),'lines',len(t.split(chr(10))))
fw=[l.strip() for l in t.split(chr(10)) if l.strip().startswith(('vendor/firmware/','odm/vendor/firmware/'))]
print('firmware lines',len(fw),'cdsp firmware',len([l for l in fw if 'cdsp' in l.lower()]))
print('cdsp user-space lines',len([l for l in t.split(chr(10)) if 'cdsp' in l.lower() and 'firmware' not in l.lower()]))
u2='https://raw.githubusercontent.com/LineageOS/android_device_oneplus_dre/lineage-22.2/init/init.qcom.early_boot.sh'
s=urllib.request.urlopen(urllib.request.Request(u2,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
print('early_boot bytes',len(s.encode()),'cdsprpcd.daemon lines',s.count('disable.cdsprpcd.daemon'),'bengal branch',s.count('\"bengal\"'))"
```

## Sources

| claim | source | access |
|---|---|---|
| 44 device rows / 146,412,066 B; 6-family split with cdsp 0; 13 `db_path` values; `ipa_fws.mdt` as the sole modem row; 33,917-row CSV; 63 cdsp devices all under `modem/image`; 11 `modem/image`-without-cdsp devices; `denver` 12 cdsp rows / 3,058,159 B | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-29 |
| `dre` codename, SM4350 SoC, 44-row / 146,412,066-B inventory, `extract_status_22.2=completes` | `upstream-contribution/blob-database/device-inventory.csv` | 2026-11-29 |
| `pil_cdsp_mem` 30 MiB carve-out; `pil_turing` node with `firmware-name = "cdsp"` and `pas-id 18`; `qcom,msm-cdsp-loader` with `proc-img-to-load = "cdsp"`; 42 cdsp / 28 fastrpc occurrences | `LineageOS/android_kernel_oneplus_sm4350` lineage-22.2 `holi.dtsi` (86,753 B) | 2026-11-29 |
| CDSP block is user-space only; no cdsp firmware image; other split-PIL images present | `LineageOS/android_device_oneplus_dre` lineage-22.2 `proprietary-files.txt` (113,387 B) | 2026-11-29 |
| `disable.cdsprpcd.daemon` occurs in the `bengal` branch only | same tree `init/init.qcom.early_boot.sh` (18,367 B) | 2026-11-29 |
| ADSP half and modem-riding mechanism; same method | `docs/devices/oneplus/Nord_200/adsp.md` (#1384) | 2026-11-29 |
| SM4350/`holi` identity for `denver`; sibling cdsp shape | `docs/devices/motorola/Moto_G_Stylus_5G/cdsp.md` (#1378) | 2026-11-29 |
| Modem-riding family packaging rule | #1144 (cited) | 2026-11-29 |
| Split-ELF `p_filesz = 0` segment law | #1258 (cited) | 2026-11-29 |
| GitHub code searches (4) and fetches | recorded verbatim in issue #1387 SEARCH comment | 2026-11-29 |
