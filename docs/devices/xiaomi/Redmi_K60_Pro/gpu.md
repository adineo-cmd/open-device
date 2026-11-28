# xiaomi Redmi_K60_Pro — `gpu` family status (5 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1874](https://github.com/adineo-cmd/open-device/issues/1874)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `0694ee8`), `device-inventory.csv` (249 rows), plus **live first-party fetches on 2026-11-28**: torvalds/linux `drivers/gpu/drm/msm/adreno/a7xx_catalog.c` and the linux-firmware `qcom/` tree/WHENCE. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

**Verdict: the `gpu` family is PRESENT as a 5-row slice of one mainline-documented A740 GPU generation — 152,184 B / 5 md5 / 3 `db_path`s.** Three of its four filenames (`a740_sqe.fw`, `gmu_gen70200.bin`, `a740_zap.mdt`) are bound together in **one** `a7xx_catalog.c` entry (chip `0x43050a01`), and the fourth (`sequence_manifest.bin`) is a 1,872 B build that is an exact a740 marker fleet-wide.

## Prior art — cited, not re-derived

- **`Poco_F5_Pro/gpu.md` (#1802, mine)** — four Adreno GMU naming laws (no `a7\d\d_gmu.bin`; `gmu_gen*` only for gen ≥ 730; `AUDIO` mislabel = contiguous {650,660}; `a660_sqe.fw` size splits by host generation). It lists `gmu_gen70200.bin` in passing but does not analyse a740 or the KBC manifest.
- **`research/drivers/audio.md` (#865)** — the 110-row `db_type=AUDIO` bucket is 71.8% GPU microcode; SQE/GMU loader contract from `a6xx_catalog.c`.
- **`research/qualcomm/results/census.md:681-690`** — FP6's `gen70900_*` + `gmu_gen70900.bin` decoded from a payload: SQE 85,364 B, GMU 78,588 B, ZAP `gen70900_zap.mbn` 12,088 B ELF/Hexagon. Closest byte-level analogue, different generation.
- **`research/fleet/gpu-bdwlan.md` / `gpu-mali-csffw.md`** — fleet filename counts only. No a740 note existed; `grep -rn 'a740\|socrates\|gen70200\|sequence_manifest' docs/ research/` returned **0** matches.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Redmi_K60_Pro` | inventory [F] |
| vendor | `xiaomi` | inventory [F] |
| codename | `socrates` | inventory [F] |
| `soc` / `soc_source` | **blank / blank** | inventory + matrix [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **630 rows** | matrix [F] |
| families | `other` 324 · `tz` 100 · `adsp` 64 · `wifi` 57 · `modem` 43 · `cdsp` 21 · `boot` 15 · **`gpu` 5** · `bt` 1 | matrix [F] |
| `gpu` slice | **5 rows / 152,184 B / 5 md5 / 3 paths** | matrix [F] |

This is a deeply extracted device (630 rows, 9 families) — unlike the shallow Xiaomi devices in #1850/#1862/#1868.

## 2. The 5 rows

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `a740_sqe.fw` | 75,380 | `c56bb7d450e40a8bde3e54c8499bbf06` | `UNKNOWN` | `xiaomi/socrates/vendor/firmware` |
| `gmu_gen70200.bin` | 66,844 | `e7b1bad8c1b24f941e563f2c50ff03bc` | `UNKNOWN` | `xiaomi/socrates/vendor/firmware` |
| `sequence_manifest.bin` | 1,872 | `b55e3177412bdc498ff49884ee1603a4` | `UNKNOWN` | `xiaomi/socrates/vendor/gpu/kbc` |
| `a740_zap.mdt` | 4,044 | `25a7c5dfd6fde308801706c39209445c` | `ELF64` | `xiaomi/socrates/odm/firmware` |
| `a740_zap.mdt` | 4,044 | `b984b922f475884090a4282face58bee` | `ELF64` | `xiaomi/socrates/vendor/firmware` |

Sum 152,184 B; `interface_documented=n` and `sha256_if_listed` empty on **5/5**; `isa_identified` empty on 5/5. The two `a740_zap.mdt` rows are **equal size (4,044 B) with different md5s** — a #1790 `size → md5` failure *within one device*, caused by the dual `odm/` vs `vendor/` extraction path. Same dual-path pattern is on `Mi_13`, `Mi_13_Pro` and `Poco_F6_PRo` (§3).

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['device']=='Redmi_K60_Pro' and x['blob_family']=='gpu']
print(len(g),sum(int(x['size_bytes']) for x in g),len({x['md5_db'] for x in g}),len({x['db_path'] for x in g}))
"
```

→ `5 152184 5 3`

## 3. Mainline binds three of the four filenames in a single entry — [F] live fetch

`torvalds/linux` `drivers/gpu/drm/msm/adreno/a7xx_catalog.c:341-356` (fetched 2026-11-28):

```c
}, {
    .chip_ids = ADRENO_CHIP_IDS(0x43050a01), /* "C510v2" */
    .family = ADRENO_7XX_GEN2,
    .fw = {
        [ADRENO_FW_SQE] = "a740_sqe.fw",
        [ADRENO_FW_GMU] = "gmu_gen70200.bin",
    },
    .gmem = 3 * SZ_1M,
    ...
    .zapfw = "a740_zap.mdt",
    ... .gmu_chipid = 0x7020100,
```

All three names in this entry match this device's rows **exactly**. The `qcom/` directory of linux-firmware contains `a740_sqe.fw` and `gmu_gen70200.bin` as real upstream files (fetched 2026-11-28); WHENCE (11,958 lines) has **no** `a740`/`gen70200` text entry — a catalogue omission, not an absent file. `sequence_manifest.bin` has neither a mainline loader reference nor a WHENCE entry found — **[OPEN]**, likely a vendor-only KBC artifact.

**Consequence:** three of the five DB rows are not a loose set of similarly-named blobs; they are the documented firmware triplet of one GPU generation. `db_type=UNKNOWN` on SQE and GMU is consistent with #1802's finding that `db_type` is an unreliable format classifier (the two ZAP MDT rows are typed `ELF64`, which *is* the real MDT header).

## 4. Cohort structure: 10 a740 devices, 6 exact 4-file shapes

Fleet-wide `gmu_gen70200.bin`: **10 rows / 10 devices / 1 md5**, and every one of those 10 devices has max `aNNN` name **740** (applying #1802's naming law). **All 10** carry all four of `a740_sqe.fw`, `a740_zap.mdt`, `gmu_gen70200.bin`, `sequence_manifest.bin` — **zero partial sets**. **Exactly 6** have that 4-name set and nothing else in `gpu`:

```
Mi_13 · Mi_13_Pro · Poco_F6_PRo · Redmi_K60_Pro · Xperia_1_V · Xperia_5_V
```

The other four add either `gen70e00_*` files (`Nord_CE4`, `OnePlus_11_5G`, `OnePlus_12R`, `Edge_40_Pro`) or `a740_zap.b00/b01/b02` MDT hash segments (`Edge_40_Pro` only). The 4-file shape is thus shared across three vendors, and `Redmi_K60_Pro` is a canonical member.

md5 cohorts for this device's four names:

| filename | md5 cohort size | devices |
|---|---:|---|
| `a740_sqe.fw` (`c56bb7d4…`) | **4** | `Redmi_K60_Pro`, `Mi_13`, `Mi_13_Pro`, `Poco_F6_PRo` (all Xiaomi) |
| `gmu_gen70200.bin` (`e7b1bad8…`) | **10** | the full a740 cohort |
| `sequence_manifest.bin` (`b55e3177…`) | **10** | the full a740 cohort |
| `a740_zap.mdt` (`25a7c5df…` / `b984b922…`) | **4** each | the same four Xiaomi devices, split by `odm/` vs `vendor/` path |

So the Xiaomi four share all four builds; the Sony/OnePlus/Motorola devices share GMU and manifest but use different SQE/ZAP builds. This is the same path-derived two-ZAP pattern seen in #1772's Poco notes, here quantified as a 4-device cohort.

```bash
python3 -I -c "
import csv,re
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['blob_family']=='gpu']
dev=defaultdict(set)
for x in g: dev[x['device']].add(x['filename'])
hi={d:max([int(m.group(1)) for n in f for m in [re.match(r'a(\d{3})_',n)] if m],default=None) for d,f in dev.items()}
ten={d for d,f in dev.items() if 'gmu_gen70200.bin' in f}
core={'a740_sqe.fw','a740_zap.mdt','gmu_gen70200.bin','sequence_manifest.bin'}
print(len(ten),sum(1 for d in ten if core<=dev[d]),sorted({hi[d] for d in ten}))
print(sorted(d for d,f in dev.items() if f==core))
"
```

→ `10 10 [740]`, then the six-device list above

## 5. `sequence_manifest.bin`: an exact GPU-generation marker

The KBC manifest was not previously analysed. Fleet-wide it has **50 rows / 50 devices / 5 md5 / 5 sizes**, and size partitions the fleet by maximum Adreno generation with **zero mixing**:

| bytes | devices | max `aNNN` name on those devices |
|---:|---:|---|
| 1,860 | 9 | **730** |
| **1,872** | **10** | **740** — exactly the `gmu_gen70200` cohort |
| 2,280 | 3 | none (Mali-only devices) |
| 2,692 | 3 | none (Mali-only devices) |
| 5,704 | 25 | 630 or 660 |

The 1,872 B build is therefore an **exact a740 marker**: 10/10 a740 devices carry it, and 0 non-a740 devices do. This extends #1802's generation-partition law (shown there for `a660_sqe.fw`) to a file with no mainline loader, and gives a DB-only way to name the GPU generation on devices whose `soc` cell is blank — including `Redmi_K60_Pro`. **[I]** I do not claim to know the manifest's byte layout; only the size↔cohort law.

```bash
python3 -I -c "
import csv,re
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['blob_family']=='gpu']
dev=defaultdict(set)
for x in g: dev[x['device']].add(x['filename'])
hi={d:max([int(m.group(1)) for n in f for m in [re.match(r'a(\d{3})_',n)] if m],default=None) for d,f in dev.items()}
for s in sorted({int(x['size_bytes']) for x in g if x['filename']=='sequence_manifest.bin'}):
    ds={x['device'] for x in g if x['filename']=='sequence_manifest.bin' and int(x['size_bytes'])==s}
    print(s,len(ds),sorted({hi[d] for d in ds},key=lambda v:(v is None,v)))
"
```

→ the five rows in the table above

## 6. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **5/5**. No ZAP MDT hash-segment decode (contrast the newer `research/adsp` SHA-384 work on MDTs — a different family).
2. **No ISA measurement.** The mainline catalog names the files; it does not establish the instruction set of the SQE microcode. No disassembler was run.
3. **`sequence_manifest.bin` format is unknown** — no mainline loader or WHENCE entry found; the generation law is a size/cohort observation, not a decode. [OPEN]
4. **Why WHENCE omits `a740_*`/`gen70200` while the `qcom/` tree contains them is unresolved** — catalogue lag or an intentional omission. [OPEN]
5. **The two equal-size ZAP rows are unexplained beyond the dual path** — I did not compare their bytes; a path-derived dual extraction is the prior-art pattern (#1772/#1802) but not verified here. [I]
6. **SoC not stated.** `soc` blank; the GPU generation is established from mainline file binding and DB cohorts, not from a device spec. I do not write "Snapdragon 8 Gen 2" or similar.
7. **Web search unavailable** (HTTP 402); all external facts came from direct first-party fetches.

## 7. Corrections for the lead (Rule 1 — not applied)

### 7.1 Register the a740 triplet in the GPU family index

`a740_sqe.fw` + `gmu_gen70200.bin` + `a740_zap.mdt` are documented **together** in one `a7xx_catalog.c` entry. The corpus's per-filename counts obscure that; a family index row noting the triplet would make blind `tz`-style filename searches unnecessary.

### 7.2 `sequence_manifest.bin` deserves a fleet row

It is the only 50-device GPU filename besides SQE/ZAP cohorts, and its five size classes partition the fleet by GPU generation with zero violations. It is currently absent from `gpu-bdwlan.md` and `recon.md`. A one-line entry would also give the lead a DB-only generation classifier for blank-`soc` devices.
