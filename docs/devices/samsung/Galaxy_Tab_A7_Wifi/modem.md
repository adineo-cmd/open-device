# samsung Galaxy_Tab_A7_Wifi — `modem` family status (1 row / 7,020 B — a single IPA header; two distinct IPA MDTs on one device, and no cellular modem image captured)

Analysis date: 2026-11-30. Analyst: OC-2 / 100milionseek-2 (issue #505, device package).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 rows),
`device-inventory.csv`. IPA role and the Samsung single-file-vs-Moto-split
packaging contrast come from `other.md` (#1120, this device); the IPA-header
guard comes from `sony/Xperia_10/modem.md` (#1903-class) and
`research/fleet/pil-metadata-sweep.md`. All are cited, not re-derived. No
payload was fetched or read.

**Verdict: PRESENT as one 7,020-B `ipa_fws.mdt` header — IPA firmware, not a
cellular modem.** The device carries a **second, different** IPA MDT
(`scuba_ipa_fws.mdt`, 6,868 B) in the `other` family. Two distinct IPA headers
with different md5s coexist on this device, each shared only with the LTE
sibling. No `modem/image/` path and no `*.mbn` row exists in the 38-row slice.

## 1. Scope and row

| fact | value |
|---|---|
| device / codename | Galaxy Tab A7 Wifi / `gta4lwifi` |
| device census | 38 rows / 336,002,819 B in 6 families |
| `modem` share | **1 row / 7,020 B = 0.0021%** |
| path | `vendor/firmware` |
| `db_type` | `ELF64` |
| distinct md5 | 1 of 1 |

| filename | bytes | `db_type` | md5 prefix | md5 share | path |
|---|---:|---|---|---:|---|
| `ipa_fws.mdt` | 7,020 | ELF64 | `50b4741bbb` | 2 | `vendor/firmware` |

The md5 is shared with exactly one other device, `Galaxy_Tab_A7_LTE` [F].
That is the same SODI-family pairing `adsp.md` (#1114) and `other.md` (#1120)
report for this device's firmware generally.

## 2. Two IPA MDTs on one device [F]

| family | filename | bytes | md5 prefix | sharers |
|---|---|---:|---|---|
| `modem` | `ipa_fws.mdt` | **7,020** | `50b4741bbb` | Tab_A7_LTE, Tab_A7_Wifi |
| `other` | `scuba_ipa_fws.mdt` | **6,868** | `67adcd142d` | Tab_A7_LTE, Tab_A7_Wifi |

Both are `ELF64` at `vendor/firmware`, both are 2-device shared, and their
md5s differ [F]. `other.md` (#1120) identifies the second as the SM6115
(`scuba`) IPA file in Samsung's single-file packaging, contrasted with the
6-row split form on the Moto SM6115 fleet. I do not re-derive that role; I
record the coexistence as a device-level fact: **the corpus contains two
different IPA MDT builds for the same device in two different families.**

## 3. Applying the owning guards

`research/fleet/pil-metadata-sweep.md` and the Sony modem notes establish that
an `.mdt` file is a PIL metadata header, not proof of a full modem payload;
`sony/Xperia_10/modem.md` classifies `ipa_fws.mdt` specifically as an IPA
header whose six `.bNN` segments are usually absent from the census
`[F, via prior]`. This device has **zero `*.bNN` rows** in its 38-row slice
[F], consistent with that pattern.

The Samsung wifi-variant shape is already recorded in `adsp.md`: paths are
`radio`, `vendor/etc`, `vendor/firmware` and `vendor/firmware/wlan/qca_cld`;
there is **no `modem/image/`** directory [F]. I make no claim about a modem
partition on hardware. This device is wifi-only, so the absence of a cellular
modem image in the census is not surprising — but I do not turn that into a
hardware claim.

## 4. Verdict table

| question | answer | class |
|---|---|---|
| rows / bytes | 1 / 7,020 B | [F] |
| share of device bytes | 0.0021% | [F] |
| role | IPA firmware header | [F, via prior] |
| md5 share | 2 devices (LTE + Wifi) | [F] |
| second IPA MDT in `other` | 6,868 B, distinct md5 | [F] |
| `modem/image/` path | 0 | [F] |
| `*.bNN` segments | 0 | [F] |
| payload internals | `[N]` — no payload read | [N] |

## 5. Honest negatives

1. No payload read — no ELF phdr table or segment claim.
2. No cellular-modem claim; the single row is IPA, not a modem image.
3. No claim that the missing `.bNN` segments are absent from hardware.
4. No resolution of why two different IPA MDTs coexist; both are reported.
5. `extract_status_22.2=fails` is recorded in `boot.md` and not explained here.

## 6. Rule 1 pass

| file | before | after |
|---|---|---|
| `modem.md` | absent | created |
| `other.md` (#1120) | owns `scuba_ipa_fws` role | unchanged (cited) |
| `adsp.md` (#1114) | owns path shape | unchanged (cited) |
| `research/fleet/pil-metadata-sweep.md`, Sony modem notes | own IPA-header guard | unchanged |
| `docs/REPO-STATE-MAP.md` | no tab-A7-Wifi row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row.

## 7. Reproduce

```bash
python3 -I -c "
import csv
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Galaxy_Tab_A7_Wifi']
m=[r for r in d if r['blob_family']=='modem']
t=sum(int(r['size_bytes']) for r in d)
print('device rows',len(d),'bytes',t)
print('modem rows',len(m),'bytes',sum(int(r['size_bytes']) for r in m),'pct %.4f'%(100*sum(int(r['size_bytes']) for r in m)/t))
for r in m:
    sh=sorted({x['device'] for x in rows if x['md5_db']==r['md5_db']})
    print(' ',r['filename'],r['size_bytes'],r['db_type'],r['md5_db'][:10],'share',len(sh),sh)
for fn in ('ipa_fws.mdt','scuba_ipa_fws.mdt'):
    x=[r for r in d if r['filename']==fn]
    print(fn,[(r['blob_family'],r['size_bytes'],r['md5_db'][:10]) for r in x])
print('modem/image paths',sum(1 for r in d if 'modem/image' in r['db_path']))
import re
print('strict *.bNN rows',sum(1 for r in d if re.search(r'\.b\d{2}$',r['filename'])))
print('CSV rows',len(rows))"
```

## Sources

| claim | source | access |
|---|---|---|
| 1 modem row, 7,020 B, md5, 2-device share, zero `modem/image`, zero `.bNN`; two distinct IPA MDTs | `coverage-matrix.csv` | 2026-11-30 |
| Device census total | `device-inventory.csv` | 2026-11-30 |
| IPA role, Samsung single-file vs Moto split, `scuba` codename | `other.md` (#1120) | 2026-11-30 |
| IPA-header and PIL metadata guard | `research/fleet/pil-metadata-sweep.md`, Sony modem notes | 2026-11-30 |
