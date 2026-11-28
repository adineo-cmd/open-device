# sony Xperia_1_V — `gpu` family status (4 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1946](https://github.com/adineo-cmd/open-device/issues/1946)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `28281e2`) and in-repo prior art cited below. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `gpu` is PRESENT as a mainline-coherent a740 (gen7) set — 4 rows / 149,484 B / 4 md5 / 2 paths.** The `soc` cell says SM6375, but public-spec prior art flags both Xperia `*_V` devices as SM8550-AB; I quote the DB cell, flag the contradiction, and identify the GPU generation from the filenames and cohort laws instead of `soc`. Against `Xperia_5_V` **3/4 md5s match** — the sole difference is a device-unique 4,044 B ZAP at the *same size and path*, giving a 10 → 10 → 6 → 1 sharing ladder across the four files.

## Prior art — cited, not re-derived

- **`Redmi_K60_Pro/gpu.md` (#1874, mine)** §4-5 — `gmu_gen70200.bin` 10 rows / 10 devices / 1 md5, all max-gen 740; all 10 carry the 4-name core, **6** have exactly that shape (including this device and `Xperia_5_V`); 1,872 B `sequence_manifest.bin` is an exact a740 marker (10/10 a740, 0 non-a740); mainline `a7xx_catalog.c` binds `a740_sqe.fw` + `gmu_gen70200.bin` + `a740_zap.mdt` in one chip entry.
- **`Poco_F5_Pro/gpu.md` (#1802, mine)** — four GMU naming laws: no `a7\d\d_gmu.bin`, `gmu_gen*` only for gen ≥ 730.
- **`Edge_40_Pro/gpu.md`** — gen7 mainline coherence; two gen7 SQE builds coexist (76,724 B on 6 devices vs 75,380 B on 4 Xiaomi devices).
- **`Mi_13/adsp.md:19,232`, `Mi_13/other.md:19`** — public-spec flag: `Xperia_1_V`/`Xperia_5_V` carry `SM6375` in the matrix but are **SM8550-AB** phones; all eight bm3 share-set members are SM8550 devices. I cite the flag; I did not check a spec sheet myself.
- **`Poco_F6_PRo/boot.md:182`** — `6ac52d8d…`/`c2c264ef…` ZAP pair for this device and `Xperia_5_V`.
- **`Poco_12C/tz.md` (#1778, mine)** — this device has 69 rows and is a zero-`tz` SM6375-labelled Xperia.

## 1. Device identity

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `pdx234` | inventory + matrix [F] |
| `soc` / `soc_source` (DB) | **Qualcomm SM6375 Snapdragon 695** / `builds.csv` | inventory [F] |
| public-spec flag | actually **SM8550-AB** per `Mi_13/adsp.md:19,232` | cited prior art [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **69 rows** | matrix [F] |
| families | `adsp` 45 · `other` 14 · `boot` 5 · **`gpu` 4** · `wifi` 1 · `tz` 0 | matrix [F] |
| GPU slice | **4 rows / 149,484 B / 4 md5 / 2 paths** | matrix [F] |

The SoC cell is **not** used as evidence for the GPU generation. All four filenames obey #1802's gen7 law and #1874's exact-a740 marker, which is the independent DB-side proof. [I] The contradiction is flagged, not resolved. [OPEN]

## 2. The four rows

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `a740_zap.mdt` | 4,044 | `6ac52d8dbb633160517ff7edaeeca7d7` | `ELF64` | `sony/pdx234/vendor/firmware` |
| `a740_sqe.fw` | 76,724 | `0211fdf6aa6f523e9d392f31ffbf10a1` | `UNKNOWN` | `sony/pdx234/vendor/firmware` |
| `gmu_gen70200.bin` | 66,844 | `e7b1bad8c1b24f941e563f2c50ff03bc` | `UNKNOWN` | `sony/pdx234/vendor/firmware` |
| `sequence_manifest.bin` | 1,872 | `b55e3177412bdc498ff49884ee1603a4` | `UNKNOWN` | `sony/pdx234/vendor/gpu/kbc` |

Sum **149,484 B**; `interface_documented=n`, `isa_identified` and `sha256_if_listed` empty on **4/4** (69/69 device-wide). **[N]** No bytes fetched — `ELF64`/`UNKNOWN` are DB columns, not header reads; no ISA measurement. #1874 already established from mainline `a7xx_catalog.c` and linux-firmware that these three names (ZAP/SQE/GMU) form one chip entry; I cite that binding rather than re-deriving it.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['device']=='Xperia_1_V' and x['blob_family']=='gpu']
print(len(g),sum(int(x['size_bytes']) for x in g),len({x['md5_db'] for x in g}),len({x['db_path'] for x in g}))
"
```

→ `4 149484 4 2`

## 3. A 10 → 10 → 6 → 1 sharing ladder

Exactly **6 of 105 GPU devices** carry this exact 4-name set (`Mi_13`, `Mi_13_Pro`, `Poco_F6_PRo`, `Redmi_K60_Pro`, `Xperia_1_V`, `Xperia_5_V`) — #1874's cohort. The four files have very different fleet widths:

| file | fleet rows / devices / md5 / sizes | this build's cohort |
|---|---|---|
| `gmu_gen70200.bin` | 10 / 10 / **1** / 1 (66,844 B) | **10 devices** — full a740 cohort |
| `sequence_manifest.bin` @ 1,872 B | 50 / 50 / 5 / 5 | **10 devices** — exact a740 marker (#1874) |
| `a740_sqe.fw` | 10 / 10 / **2** / **2** (75,380 / 76,724 B) | **6 devices** — the non-Xiaomi 76,724 B build |
| `a740_zap.mdt` | **14 / 10 / 7** / 1 (all 4,044 B) | **1 device** — `Xperia_1_V` alone |

[F] The ZAP filename has **more rows than devices** (14 vs 10) because the four Xiaomi devices carry two path variants each (#1874); all rows are 4,044 B across 7 md5s. This device's ZAP build `6ac52d8d…` is **corpus-unique**, consistent with `Poco_F6_PRo/boot.md:182`. [I] The ladder shows that "same GPU generation" does not imply "same build on all four files": the GMU and manifest are fleet-shared, the SQE is vendor-split, and the ZAP is per-device.

## 4. Sony twin control: 3/4 identical, ZAP differs at the same size and path

`Xperia_5_V` has the same 4 filenames and the same 2 paths; **3 of 4 md5s are identical** (`a740_sqe.fw` `0211fdf6…`, `gmu_gen70200.bin` `e7b1bad8…`, `sequence_manifest.bin` `b55e3177…`). The sole difference is `a740_zap.mdt`: `6ac52d8d…` here vs `c2c264ef…` there — **both 4,044 B at `sony/pdx23x/vendor/firmware`**. [F] So neither size nor path discriminates the two builds; only the md5 does. This is the sharpest instance of #1874's per-device ZAP result and a concrete case where a size-only census would call two distinct builds identical.

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['blob_family']=='gpu']
a={x['filename']:x['md5_db'] for x in g if x['device']=='Xperia_1_V'}
b={x['filename']:x['md5_db'] for x in g if x['device']=='Xperia_5_V'}
print(len(a),len(b),len(set(a)&set(b)),sum(1 for f in set(a)&set(b) if a[f]==b[f]),sorted(f for f in a if a[f]!=b[f]))
xs=[x for x in g if x['filename']=='a740_zap.mdt']
print(len(xs),len({x['device'] for x in xs}),len({x['md5_db'] for x in xs}),len({int(x['size_bytes']) for x in xs}))
"
```

→ `4 4 4 3 ['a740_zap.mdt']`, then `14 10 7 1`

## 5. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **4/4** and **69/69**. [N]
2. **No MDT/ELF decode or ISA measurement.** The `a7xx_catalog.c` binding and linux-firmware presence are cited from #1874/`Edge_40_Pro/gpu.md`; I did not read this device's bytes. [N]
3. **KBC manifest not decoded.** Its 1,872 B exact-a740 marker is #1874's size↔cohort law; no byte layout claim. [N]
4. **SoC contradiction unresolved.** The DB says SM6375, public-spec prior art says SM8550-AB; I did not check a spec sheet or resolve which is right. [OPEN]
5. **Why the ZAP build is per-device is unresolved** — 7 md5s at one size across 10 devices; signing vintage and per-device shader config both fit; not tested. [OPEN]
6. **The sharing ladder is [F] counts and [I] interpretation**, not a payload-backed similarity claim. [I]
7. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 The `soc` cell on both Xperia `*_V` devices is wrong

`Xperia_1_V` and `Xperia_5_V` are labelled SM6375 in the DB but carry a740 gen7 GPU files and are SM8550-AB per public specs flagged in `Mi_13/adsp.md`/`other.md`. This is not a per-device curiosity: the a740 marker and the bm3 share set both corroborate the SM8550 mapping. Worth a standing correction flag wherever these devices appear in SoC counts.

### 6.2 Record the four-file sharing ladder

`gmu` 10 → `manifest` 10 → `sqe` 6 → `zap` 1 on one device, with the Sony twins splitting only at ZAP at identical size and path. That is a compact demonstration that "shared generation" is not "shared build", and that size-only censuses miss the narrowest tier entirely.
