# samsung Galaxy_Tab_A7_Wifi — `wifi` family status (2 rows / 45,676 B — 26,328-B `bdwlan.bin` plus 19,348-B `regdb.bin`, both shared only with the LTE sibling, at two fleet-common sizes)

Analysis date: 2026-11-30. Analyst: OC-2 / 100milionseek-2 (issue #505, device package).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 rows),
`device-inventory.csv`. Container grammars come from
`research/fleet/wifi-family-spec.md` (QCA-ATH10K/ATH11K board-data TLV chain,
checksum verified 170/170), `research/fleet/bdwlan-format.md` (WCN3990 FAT16
extraction and 26,328-B body), `research/fleet/gpu-bdwlan.md` and
`research/fleet/bm2n-isa-bt.md` §3 (regdb record table). All are cited,
not re-derived. No payload was fetched or read.

**Verdict: PRESENT — 2 rows / 45,676 B, 0.0136% of the device census.** Both
files sit at `vendor/firmware/wlan/qca_cld`; both md5s are shared with exactly
one other device, `Galaxy_Tab_A7_LTE`. The sizes (26,328 B and 19,348 B) are
the fleet's common WCN3990 board-data and regulatory-DB sizes. This is a
two-file wifi slice with no alias pair and no local payload verification.

## 1. Scope and rows

| fact | value |
|---|---|
| device / codename | Galaxy Tab A7 Wifi / `gta4lwifi` |
| device census | 38 rows / 336,002,819 B in 6 families |
| `wifi` share | **2 rows / 45,676 B = 0.0136%** |
| path | `vendor/firmware/wlan/qca_cld` (both) |
| `db_type` | `WIFI` 1, `WIFI_BLUETOOTH` 1 |
| distinct md5 | 2 of 2 |

| filename | bytes | `db_type` | md5 prefix | md5 share | path |
|---|---:|---|---|---:|---|
| `bdwlan.bin` | **26,328** | WIFI | `9a25e8e49d` | 2 | `vendor/firmware/wlan/qca_cld` |
| `regdb.bin` | **19,348** | WIFI_BLUETOOTH | `84cfa2befb` | 2 | `vendor/firmware/wlan/qca_cld` |

Both md5s are shared only with `Galaxy_Tab_A7_LTE` [F]. They are not shared
with the Sony devices that carry other copies of these sizes:
`Xperia_10_IV/wifi.md` and `Xperia_10_V/wifi.md` record a 26,328-B
`bdwlan.bin`/`bdwlanu.bin` alias with a different md5, and a 19,348-B
`regdb.bin` shared between those two Sony devices [F, via prior]. So the sizes
are fleet-common; the builds here are Tab-A7-specific.

## 2. Applying the owning grammars

`wifi-family-spec.md` §2 sets out the `QCA-ATH10K-BOARD` / `QCA-ATH11K-BOARD`
TLV chain and §5 verifies the checksum at `0x0a` on 170/170 measured payloads
`[F, via prior]`. `bdwlan-format.md` documents WCN3990 `BDWLAN.*` extraction
from a FAT16 modem partition and records 26,328 B as a common body size
`[F, via prior]`. `bm2n-isa-bt.md` §3 decodes `regdb.bin`'s 14-byte record table
(199 records, `0xA028` marker) and records 19,348 B for larry's copy
`[F, via prior]`.

Applying those sizes to this device: **26,328 + 19,348 = 45,676 B** [F].
Neither file was read, so no magic, TLV tag, checksum or record count is
verified for these two rows. The `WIFI_BLUETOOTH` label on `regdb.bin` is a
corpus classification, not a claim that the file serves Bluetooth.

## 3. No alias pair

Unlike `Xperia_10_IV/wifi.md` (which has both `bdwlan.bin` and `bdwlanu.bin` at
26,328 B with the same md5), this device has **one** `bdwlan.bin` row and **0
`bdwlanu.bin` rows** [F]. I do not infer an alias from the filename. There are
also zero `bdwlan_*.bin` regional variants in this slice [F].

## 4. Verdict table

| question | answer | class |
|---|---|---|
| rows / bytes | 2 / 45,676 B | [F] |
| share of device bytes | 0.0136% | [F] |
| distinct md5 | 2 of 2 | [F] |
| md5 share | 2 devices each (LTE + Wifi) | [F] |
| `bdwlan.bin` size | 26,328 B (fleet-common) | [F]/[F, via prior] |
| `regdb.bin` size | 19,348 B (fleet-common) | [F]/[F, via prior] |
| alias/variant rows | 0 | [F] |
| container internals | `[N]` — no payload read | [N] |

## 5. Honest negatives

1. No payload read — no board magic, TLV tag, checksum or regdb record verified.
2. No claim that these exact board-data bytes are correct for this device's
   radio; only their presence and fleet identity are established.
3. No alias inferred from a single `bdwlan.bin` name.
4. No hardware/wifi capability claim.

## 6. Rule 1 pass

| file | before | after |
|---|---|---|
| `wifi.md` | absent | created |
| `research/fleet/wifi-family-spec.md`, `bdwlan-format.md`, `gpu-bdwlan.md`, `bm2n-isa-bt.md` | own grammars | unchanged |
| `Xperia_10_IV/wifi.md`, `Xperia_10_V/wifi.md` | own Sony size/md5 variants | unchanged |
| `docs/REPO-STATE-MAP.md` | no tab-A7-Wifi row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row.

## 7. Reproduce

```bash
python3 -I -c "
import csv
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Galaxy_Tab_A7_Wifi']
w=[r for r in d if r['blob_family']=='wifi']
t=sum(int(r['size_bytes']) for r in d)
print('device rows',len(d),'bytes',t)
print('wifi rows',len(w),'bytes',sum(int(r['size_bytes']) for r in w),'pct %.4f'%(100*sum(int(r['size_bytes']) for r in w)/t))
print('paths', sorted({r['db_path'].replace('samsung/gta4lwifi/','') for r in w}))
for r in sorted(w,key=lambda r:r['filename']):
    sh=sorted({x['device'] for x in rows if x['md5_db']==r['md5_db']})
    print(' ',r['filename'],r['size_bytes'],r['db_type'],r['md5_db'][:10],'share',len(sh),sh)
print('bdwlanu rows',sum(1 for r in d if 'bdwlanu' in r['filename']))
print('regional bdwlan rows',sum(1 for r in d if 'bdwlan_' in r['filename']))
print('CSV rows',len(rows))"
```

## Sources

| claim | source | access |
|---|---|---|
| 2 wifi rows, sizes, md5s, shares, path, zero aliases | `coverage-matrix.csv` | 2026-11-30 |
| Device census total | `device-inventory.csv` | 2026-11-30 |
| Board-data TLV grammar, checksum law, WCN3990 26,328-B bodies, regdb 19,348-B record table | `research/fleet/wifi-family-spec.md`, `bdwlan-format.md`, `gpu-bdwlan.md`, `bm2n-isa-bt.md` §3 | 2026-11-30 |
| Sony size-cohort contrast | `Xperia_10_IV/wifi.md`, `Xperia_10_V/wifi.md` | 2026-11-30 |
