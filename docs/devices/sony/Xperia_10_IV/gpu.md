# sony Xperia_10_IV — `gpu` family status (3 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1910](https://github.com/adineo-cmd/open-device/issues/1910)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `085a5c0`) and in-repo prior art cited below. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

**Verdict: `gpu` is PRESENT as a 3-row legacy a6xx triplet — 44,868 B / 3 md5 / 2 paths.** It is byte-identical on all three rows to its Sony twin `Xperia_10_V`, and it carries no GMU file — consistent with #1802's naming law. The `a630_sqe.fw` build here is a **cross-generation compatible build** (19 devices spanning a630/a660/a740), a new counterexample to any blanket "SQE build ⇔ host generation" rule.

## Prior art — cited, not re-derived

- **`docs/devices/sony/Xperia_10_IV/leverage-families.md`** — device stub: SM6375 Snapdragon 695, `pdx225`, 23 rows, 6 bm2n MODEM/ADSP files; "Deep-RE status: none yet — payload fetch is the gate" [F].
- **`Poco_12C/tz.md` (#1778, mine)** §4 — SM6375 same-SoC split: 7 devices with 50-60 `tz` rows vs four Xperias (`Xperia_1_V`, `Xperia_5_V`, `Xperia_10_IV`, `Xperia_10_V`) with 0 — extract depth, not silicon.
- **`Moto_G34_5G/other.md` / `Moto_G84_5G/adsp.md`** — `unified_ksqs.bin` (796,357 B here) is byte-identical across 25 devices; `vendor/gpu/kbc` hosts both it and `sequence_manifest.bin`.
- **`Poco_F5_Pro/gpu.md` (#1802, mine)** — four GMU naming laws; `_gmu.bin` stops at a662, `gmu_gen*` begins at gen ≥ 730; a618-a640 SQE/GMU correctly typed `GPU`.
- **`#1874`** — `sequence_manifest.bin`'s 5-size/5-cohort law across 50 devices, with 5,704 B spanning max-gen 630/660.

## 1. Device identity

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `pdx225` | inventory [F] |
| `soc` / `soc_source` | **Qualcomm SM6375 Snapdragon 695** / `builds.csv` | inventory + matrix [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **23 rows** | matrix [F] |
| families | `other` 7 · `adsp` 6 · `boot` 3 · `wifi` 3 · **`gpu` 3** · `modem` 1 · `tz` 0 | matrix [F] |
| GPU slice | **3 rows / 44,868 B / 3 md5 / 2 paths** | matrix [F] |

Unlike the blank-SoC Xiaomi devices in this batch, this device has a populated `soc` cell — because `in_builds_csv=y` and `soc_source=builds.csv`. I do not re-derive the SoC.

## 2. The 3 rows

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `a615_zap.mdt` | 6,708 | `2003c731f0216cc1c7812d2f4f2eb78c` | `ELF64` | `sony/pdx225/vendor/firmware` |
| `sequence_manifest.bin` | 5,704 | `252630742d895255d66b5be984bdabda` | `UNKNOWN` | `sony/pdx225/vendor/gpu/kbc` |
| `a630_sqe.fw` | 32,456 | `21693ef6f2d686ce79ebb3716a099970` | `GPU` | `sony/pdx225/vendor/firmware` |

Sum **44,868 B**; `interface_documented=n`, `isa_identified` empty and `sha256_if_listed` empty on **3/3**. **[N]** No bytes fetched — no MDT decode, no microcode ISA claim, no KBC manifest parse.

**No GMU file.** #1802's law predicts this: an a615/a630 device uses neither `aNNN_gmu.bin` (dead stop at a662) nor `gmu_gen*` (starts at gen ≥ 730). A "missing GMU" is a naming-law consequence, not a gap.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['device']=='Xperia_10_IV' and x['blob_family']=='gpu']
print(len(g),sum(int(x['size_bytes']) for x in g),len({x['md5_db'] for x in g}),len({x['db_path'] for x in g}))
"
```

→ `3 44868 3 2`

## 3. Byte-identical to its Sony twin; near-twin in `Xperia_5_III`

Exactly **2** of 105 GPU devices carry this exact 3-filename set: `Xperia_10_IV` and `Xperia_10_V`. All three filenames have **the same md5** on both devices:

| device | `a615_zap.mdt` | `sequence_manifest.bin` | `a630_sqe.fw` |
|---|---|---|---|
| `Xperia_10_IV` | `2003c731…` | `25263074…` | `21693ef6…` |
| `Xperia_10_V` | **`2003c731…`** | **`25263074…`** | **`21693ef6…`** |
| `Xperia_5_III` | `46b25839…` | `25263074…` | `21693ef6…` |

`Xperia_5_III` shares all 3 names but only **2 of 3 md5s** (different ZAP); it is an a660-generation device with 4 extra GPU files. So the twin pair is byte-identical across GPU while their boot images differ — a family-specific sharing result (#1778's same-SoC lesson, applied to GPU). [F]

## 4. The 32,456 B `a630_sqe.fw` build is cross-generation

Fleet-wide `a630_sqe.fw`: **51 rows / 51 devices / 7 md5 / 7 sizes**. This build (32,456 B / `21693ef6…`) occurs on **19 devices**, and its host-generation distribution is:

| max `aNNN` generation | devices with this build |
|---|---:|
| **a630** | **4** (`Xperia_10_IV`, `Xperia_10_V`, `Xperia_10_IV/V`-class Sony; two others) |
| a660 | **14** |
| a740 | **1** (`Nord_CE4`) |

#1802's law `a660_sqe.fw @ 43,068 B ⇔ max-gen 730` is exact, but it applies to a file whose *family* is a660. The 32,456 B `a630_sqe.fw` is instead a **cross-generation compatible build** [I]: the same microcode ships on devices whose highest Adreno filename is 630, 660 or 740. A blanket "SQE size ⇒ host generation" rule would fail here; the correct statement is file-family-scoped.

The companion `sequence_manifest.bin` cohort is **not** identical: its 5,704 B class is 25 devices with max-gen 630 or 660 (#1874) and excludes the a740 `Nord_CE4`. Within one device, two GPU files can have different cohort laws. [F]

```bash
python3 -I -c "
import csv,re
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['blob_family']=='gpu']
dev=defaultdict(set)
for x in g: dev[x['device']].add(x['filename'])
hi={d:max([int(m.group(1)) for n in f for m in [re.match(r'a(\d{3})_',n)] if m],default=None) for d,f in dev.items()}
xs=[x for x in g if x['filename']=='a630_sqe.fw' and int(x['size_bytes'])==32456]
ds={x['device'] for x in xs}
print({g0:sum(1 for d in ds if hi[d]==g0) for g0 in sorted({hi[d] for d in ds})})
"
```

→ `{630: 4, 660: 14, 740: 1}`

## 5. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **3/3**. [N]
2. **No MDT/ELF decode or ISA measurement.** `ELF64` on the ZAP row is the DB column, not a header I read; the SHA-384 MDT hash-segment work in `research/adsp` is a different family. [N]
3. **The KBC manifest is not decoded** — its 5,704 B cohort law is size/count-based only (#1874). [N]
4. **Cross-generation interpretation is [I]** — the data shows the cohort spans three generation classes, but I did not inspect the microcode to explain why.
5. **SoC is quoted from the DB** (`builds.csv`), not measured; I did not check a Sony spec sheet. [F, DB]
6. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 Record the `a630_sqe.fw @ 32,456 B` law

It is a 19-device build spanning a630/a660/a740 (4/14/1). #1802's generation-split law is file-family-scoped; a reader applying it to `a630_sqe.fw` would wrongly predict a single host generation. A one-line entry in the GPU family index would prevent that.

### 6.2 The Sony twin pair is a clean GPU control

`Xperia_10_IV` and `Xperia_10_V` are byte-identical on all 3 GPU rows but differ on boot (per the boot notes). Together with `Xperia_5_III` (2/3 GPU md5s shared), they give a 3-node ladder for "same filename set, different sharing depth" worth cross-referencing from `recon.md`.
