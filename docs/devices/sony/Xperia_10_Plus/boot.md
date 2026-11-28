# sony Xperia_10_Plus — `boot` family status (1 row)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1916](https://github.com/adineo-cmd/open-device/issues/1916)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` and `device-inventory.csv` (33,917 matrix rows, `feat/open-device-site` @ `8ad820b`) and in-repo prior art cited below. No payload fetched; the md5 is a DB column value. `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `boot` is PRESENT as a single unaccompanied `boot.img` — 1 row / 35,954,688 B / 1 md5 / 1 path (`sony/mermaid/radio`).** Both the md5 and the size are unique to this device fleet-wide. It is the one member of the 5-device Sony single-boot-row cohort whose documented SoC differs (SDM636), and its `boot.img` sits **outside** the tight 12 KiB SDM845 cluster — in the direction the lower-tier part predicts. The same device is byte-identical to `Xperia_10` on **9/9 GPU files** but differs on both `bdwlan` wifi files, so "twin" is family-scoped, not device-level.

## Prior art — cited, not re-derived

- **`Xperia_10/boot.md` (#1898, mine)** §3 — the 5-device single-boot-row Sony cohort and its family-shape table (this device: 29 rows, `wifi` 13 · `gpu` 10 · `other` 4 · `boot` 1 · `tz` 1); the `has dtbo ⇔ boot % 1 MiB == 0` relation with 7 counterexamples.
- **`OnePlus_7T_Pro/boot.md` (#1466, mine)** §3.2 — this device's 35,954,688 B (34.289 MiB) row in the non-MiB table.
- **`research/fleet/boot-family-spec.md:220-240`** — 16 distinct sizes for 125 `boot.img` rows, 118 exact MiB; partition-capacity vs image-length reading [I]. I do not re-derive it.
- **`Poco_3S/gpu.md` (mine)** §4 — `Xperia_10_Plus` is the **only** fleet device carrying two a5xx `zap` files (`a508_zap.mdt` + `a512_zap.mdt`) and the only one of six a5xx devices not labelled SDM845/blank (SDM636); `:226` states both facts are unexplained there.
- **`Xperia_10/tz.md` (#1904, mine)** §3 — this device is in the 7,208 B / `03426637…` `tzhdcp.mdt` cohort.
- **`research/laptop/wifi-cpp-firmware-family.md:86`** — `mermaid` is one of the 9 `cpp_firmware_*` devices.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Xperia_10_Plus` | inventory [F] |
| vendor / codename | `sony` / `mermaid` | inventory [F] |
| `soc` / `soc_source` | **Qualcomm SDM636 Snapdragon 636** / `builds.csv` | inventory [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **29 rows** | matrix [F] |
| families | `wifi` 13 · `gpu` 10 · `other` 4 · `boot` 1 · `tz` 1 | matrix [F] |
| boot slice | **1 row / 35,954,688 B / 1 md5 / 1 path** | matrix [F] |

## 2. The row

| filename | bytes | md5 | `db_type` | `db_path` | `isa_identified` |
|---|---:|---|---|---|---|
| `boot.img` | 35,954,688 | `d823570b676dd5d38a26fe964c73f931` | `BOOT` | `sony/mermaid/radio` | empty |

`interface_documented=n`; `sha256_if_listed` empty on **1/1** (and `isa_identified`/`sha256_if_listed` empty on **29/29** device rows). No `dtbo.img`, `recovery.img`, `vbmeta.img` or any other boot-family filename. The size is **303,104 B above a whole MiB** (34.2891 MiB) — one of the 7 non-aligned rows in #1466's table.

**[N]** No bytes were fetched: no boot-header parse, no kernel version, ramdisk, AVB key or slot information. `db_type=BOOT` is the DB's own column.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['device']=='Xperia_10_Plus' and x['blob_family']=='boot']
print(len(b),sum(int(x['size_bytes']) for x in b),len({x['md5_db'] for x in b}),len({x['db_path'] for x in b}))
print(int(b[0]['size_bytes'])%1048576)
"
```

→ `1 35954688 1 1`, then `303104`

## 3. Unique boot md5 and size — against a fully shared GPU set

Fleet-wide, both the md5 `d823570b…` and the size 35,954,688 B occur on **exactly one device**: this one.

The same device's other families point the opposite way. Compared with `Xperia_10` (its nearest sibling, same codename family, blank `soc`):

| family | shared filenames | shared md5s | differing files |
|---|---:|---:|---|
| `gpu` | **9 of 9** (plus `a512_zap.mdt` unique to this device) | **9 / 9** | none |
| `wifi` | **13 of 13** | **11 / 13** | `bdwlan.bin`, `bdwlanb1.bin` |
| `boot` | 1 of 1 | **0 / 1** | `boot.img` |

The two `bdwlan` files differ at **identical 19,152 B sizes** (`8d8b52a0…` / `43e9d58f…` here vs `3e1dc560…` / `a4e3c7ee…` on `Xperia_10`), so the wifi difference is content, not extraction scope. [F] Three families, three sharing behaviours, one device pair — the same lesson #1904 recorded for the five-device TZ/GPU/boot triple, now with a different pair and a different family mix. `Poco_3S/gpu.md:226` already noted the dual-`zap` oddity here; this note supplies the boot and wifi counterparts but does not explain either. [OPEN]

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
for fam in ['gpu','wifi','boot']:
    a={x['filename']:x['md5_db'] for x in r if x['device']=='Xperia_10_Plus' and x['blob_family']==fam}
    b={x['filename']:x['md5_db'] for x in r if x['device']=='Xperia_10' and x['blob_family']==fam}
    print(fam,len(a),len(b),len(set(a)&set(b)),sum(1 for f in set(a)&set(b) if a[f]==b[f]))
boot=[x for x in r if x['blob_family']=='boot' and x['filename']=='boot.img']
print(len({x['device'] for x in boot if x['size_bytes']=='35954688'}),len({x['device'] for x in boot if x['md5_db']=='d823570b676dd5d38a26fe964c73f931'}))
"
```

→ `gpu 10 9 9 9` · `wifi 13 13 13 11` · `boot 1 1 1 0` · then `1 1`

## 4. The SDM636 device sits outside the SDM845 cluster

The 5-device single-boot-row cohort (#1898), ordered by boot size, with the DB's `soc` cell:

| device | SoC (DB) | `boot.img` bytes | MiB |
|---|---|---:|---:|
| `Xperia_10` | *(blank)* | 35,610,624 | 33.9609 |
| `Xperia_XA2_Plus` | SDM845 | 35,905,536 | 34.2422 |
| `Xperia_XA2` | SDM845 | 35,913,728 | 34.2500 |
| `Xperia_XA2_Ultra` | SDM845 | 35,917,824 | 34.2539 |
| **`Xperia_10_Plus`** | **SDM636** | **35,954,688** | **34.2891** |

The three SDM845 devices span only **12,288 B (12 KiB)**. `Xperia_10_Plus` is **36,864 B above** the largest of them and the blank-SoC `Xperia_10` is **294,912 B below** the smallest. [I] The one device with a *different documented SoC* is also the one outside the tight cluster, in the direction a lower-tier part would predict. This strengthens #1466/`boot-family-spec`'s "real built image, not padded capacity" reading: the 7 non-aligned sizes are not noise — 3 of them cluster to 12 KiB, and the outlier tracks the SoC. I do not claim the mechanism (kernel size, DTB count, vendor blobs) — only that size tracks the documented part, not the packaging path. [OPEN] on cause.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
inv={x['model']:x for x in csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv'))}
b={x['device']:int(x['size_bytes']) for x in r if x['blob_family']=='boot' and x['filename']=='boot.img'}
five=['Xperia_10','Xperia_10_Plus','Xperia_XA2','Xperia_XA2_Plus','Xperia_XA2_Ultra']
for d in five: print(d,b[d],inv[d]['soc'])
q=[b[d] for d in five if 'SDM845' in inv[d]['soc']]
print('845 spread',max(q)-min(q),'plus-max845',b['Xperia_10_Plus']-max(q),'min845-x10',min(q)-b['Xperia_10'])
"
```

→ five `device bytes soc` lines; `845 spread 12288 plus-max845 36864 min845-x10 294912`

## 5. Honest negatives

1. **No payload fetched.** Size and md5 are DB column values; `isa_identified` and `sha256_if_listed` empty on **1/1** boot row and **29/29** device rows. [N]
2. **No container/ISA/interface facts.** No boot-header parse, kernel/ramdisk/AVB/slot statement, no decompression. [N]
3. **The 35,954,688 B length is not explained.** The SoC-tracking correlation in §4 is [I]; the actual cause (kernel, DTB, appended vendor data) is untested. [OPEN]
4. **The `bdwlan` divergence is not explained.** Identical sizes with different md5s is [F]; whether it is per-device calibration, build vintage or a regional variant is unresolved. [OPEN]
5. **The dual-`zap` oddity is prior art, not explained here** — `Poco_3S/gpu.md:226` already records it as [OPEN]; I add nothing to its cause. [OPEN]
6. **SoC is quoted from the DB** (`soc_source=builds.csv`), not measured; I did not check a Sony spec sheet. [F, DB]
7. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 State the Sony boot-size ladder by SoC, not as "7 irregular rows"

#1466 and `boot-family-spec.md` list the 7 non-MiB rows as a flat set. The three SDM845 Xperias differ by only 12 KiB, and the one SDM636 device sits 36,864 B above them while the blank-SoC device sits 294,912 B below. Recording the ladder turns "irregular" into "SoC-correlated", which is the more useful statement for anyone deciding whether these lengths are real images.

### 6.2 Note that the `Xperia_10` / `Xperia_10_Plus` pair is family-scoped, not a twin

`Poco_3S/gpu.md` and #1898 both treat these two as near-identical because 9/9 GPU md5s match. The boot md5 and both `bdwlan` files differ. A one-line qualifier at each citation would stop readers from generalising "shared GPU ⇒ shared device".
