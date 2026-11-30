# samsung Galaxy_Tab_A7_Wifi — `bt` family status (1 row / 4,875 B — one `apnv11.bin` NVM, 7-device fleet share, no patch file captured)

Analysis date: 2026-11-30. Analyst: OC-2 / 100milionseek-2 (issue #505, device package).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 rows),
`device-inventory.csv`. The BT container grammar comes from
`research/fleet/qca-bt-format.md` (147 lines, decoded from public GPL parser
code and a 29-device fleet) and `research/fleet/qca-bt-trailer.md`; both are
cited, not re-derived. No payload was fetched or read.

**Verdict: PRESENT — 1 row / 4,875 B, 0.0015% of the device census.** It is a
single `apnv11.bin` NVM at `vendor/firmware`, `db_type=UNKNOWN`, with a
**7-device** md5 share spanning both gta4l tablet variants and five OnePlus
devices. No `*.tlv` patch file sits in this device's census slice.

## 1. Scope and row

| fact | value |
|---|---|
| device / codename | Galaxy Tab A7 Wifi / `gta4lwifi` |
| device census | 38 rows / 336,002,819 B in 6 families |
| `bt` share | **1 row / 4,875 B = 0.0015%** |
| path | `vendor/firmware` |
| `db_type` | `UNKNOWN` (corpus label) |
| distinct md5 | 1 of 1 |

| filename | bytes | `db_type` | md5 prefix | md5 share | path |
|---|---:|---|---|---:|---|
| `apnv11.bin` | 4,875 | UNKNOWN | `4ea3383d76` | **7** | `vendor/firmware` |

## 2. Fleet identity [F]

The md5 is shared by **7 devices**: `Galaxy_Tab_A7_LTE`, `Galaxy_Tab_A7_Wifi`,
`OnePlus_7`, `OnePlus_7T`, `OnePlus_7T_Pro`, `OnePlus_7_Pro` and
`Moto_E7_Plus` [F]. This is a cross-vendor platform NVM, neither
device-unique nor Samsung-only.

Prior art records the same name with different builds elsewhere:
`Realme_10_Pro/bt.md` and `Realme_9_Pro/bt.md` each carry two `apnv11.bin`
rows at **4,903 B** with two different md5s, and `Moto_G52/other.md:85`
records public `apnv11.bin` md5 `d90fd872…` differing from that device's copy
[F, via prior]. This tablet's copy is **4,875 B**, a third size — so the name
alone does not establish byte identity or generation [F]/[I].

## 3. Applying the owning grammar

`research/fleet/qca-bt-format.md` establishes that the QCA bring-up set is a
patch (`.tlv`) plus an NVM (`.bin`) pair, with a trailer carrying board
identity, and that the fleet blobs are byte-identical to files in a public
OnePlus 6 `bluetooth` partition `[F, via prior]`. On this device only the NVM
half is present: **0 `.tlv` rows** in the 38-row slice [F]. Per the owning
note, an NVM without its patch is a capture-scope observation, not evidence
that the device lacks a Bluetooth controller.

The `db_type=UNKNOWN` label is a corpus classification; the fleet note's
format assignment is `[F, via prior]`, not verified on this device's bytes.

## 4. Verdict table

| question | answer | class |
|---|---|---|
| rows / bytes | 1 / 4,875 B | [F] |
| share of device bytes | 0.0015% | [F] |
| md5 share | 7 devices | [F] |
| `.tlv` patch rows | 0 | [F] |
| container internals | `[N]` — no payload read | [N] |
| hardware claim | none | [N] |

## 5. Honest negatives

1. No payload read — no trailer record, patch header or ISA claim.
2. No claim that the missing `.tlv` is absent on hardware; it is absent from
   this census slice only.
3. The 4,875-B build is not matched to a public tree this session.
4. No Bluetooth hardware presence claim is made.

## 6. Rule 1 pass

| file | before | after |
|---|---|---|
| `bt.md` | absent | created |
| `research/fleet/qca-bt-format.md`, `qca-bt-trailer.md` | own grammar | unchanged |
| `Realme_10_Pro/bt.md`, `Realme_9_Pro/bt.md`, `Moto_G52/other.md` | own size/md5 variants | unchanged |
| `docs/REPO-STATE-MAP.md` | no tab-A7-Wifi row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row.

## 7. Reproduce

```bash
python3 -I -c "
import csv
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Galaxy_Tab_A7_Wifi']
b=[r for r in d if r['blob_family']=='bt']
t=sum(int(r['size_bytes']) for r in d)
print('device rows',len(d),'bytes',t)
print('bt rows',len(b),'bytes',sum(int(r['size_bytes']) for r in b),'pct %.4f'%(100*sum(int(r['size_bytes']) for r in b)/t))
for r in b:
    sh=sorted({x['device'] for x in rows if x['md5_db']==r['md5_db']})
    print(' ',r['filename'],r['size_bytes'],r['db_type'],r['md5_db'][:10],'share',len(sh),sh)
print('tlv rows on device',sum(1 for r in d if r['filename'].lower().endswith('.tlv')))
print('apnv11 sizes fleet',sorted({r['size_bytes'] for r in rows if r['filename']=='apnv11.bin'}))
print('CSV rows',len(rows))"
```

## Sources

| claim | source | access |
|---|---|---|
| 1 bt row, 4,875 B, md5, 7-device share, zero `.tlv` | `coverage-matrix.csv` | 2026-11-30 |
| Device census total | `coverage-matrix.csv`, `device-inventory.csv` | 2026-11-30 |
| BT patch/NVM grammar and identity chain | `research/fleet/qca-bt-format.md`, `qca-bt-trailer.md` | 2026-11-30 |
| Other `apnv11.bin` sizes/md5s | `Realme_10_Pro/bt.md`, `Realme_9_Pro/bt.md`, `Moto_G52/other.md:85` | 2026-11-30 |
