# xiaomi Redmi_8 — `boot` family status (10 rows = 5 files doubled)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1862](https://github.com/adineo-cmd/open-device/issues/1862)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `4ab52cf`), `upstream-contribution/blob-database/device-inventory.csv` (249 rows / 245 distinct `model` keys), plus in-repo prior art cited below. No payload fetched; every md5 is a DB column value. `websearch` HTTP 402.

**Verdict: the `boot` family is PRESENT but double-counted — 10 rows, 285,238,600 B, but only 5 distinct files / 142,619,300 B / 5 md5.** All 10 rows carry identical `(filename, size, md5, db_path)` to their twin, and all 10 sit at `xiaomi/Mi439/radio`. Every build is corpus-unique to this device.

**Two headline results.** (1) `Redmi_8` is the **only one of the 123 matrix devices whose entire presence is a single `blob_family`** — no `other`, `wifi`, `tz`, `gpu`, `adsp`, `modem`, `bt` or `cdsp` rows at all. (2) Its `unsparse_super_empty.img` is **4,772 B**, a distinct Xiaomi size class (the decoded Samsung class is 4,644 B); the 128 B gap is exactly one metadata-table block.

## Prior art — cited, not re-derived

- **`OnePlus_7T_Pro/boot.md` (#1466, mine)** §4.2-4.3 already established the duplicate taxonomy: 27 `(device,filename)` pairs with 2–4 identical rows, `Redmi_8` duplicating 5 filenames at one path, and the `boot==recovery` size result surviving because sizes agree and md5s differ.
- **`Poco_F5/boot.md` (#1790, mine)** §7: `Redmi_8` accounts for 5 of the 27 exact duplicate pairs; the Mi439 case is a "straight double-extraction".
- **`Galaxy_Tab_S6_Wifi/boot.md`** — byte-level decode of `unsparse_super_empty.img`: **not** Android sparse; `LP_METADATA_GEOMETRY_MAGIC` `0x616c4467`, struct_size 52, metadata_max 65,536, slot count 2, logical block 4096; header at 4096 with 5 empty partitions; 4096 + 128 + 420 = **4,644 B** exactly [F, payload decoded on a Samsung device].
- **`Galaxy_S10/boot.md`** — the 4,644 B placeholder is shared across 4 S10 devices; `Galaxy_A21S/boot.md` — the same 2× doubling pathology.
- **`Poco_12C/tz.md` (#1778, mine)** §4 — `Redmi_8` (10 rows) is one of the 34 extract-depth-limited zero-`tz` devices.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Redmi_8` | inventory [F] |
| vendor | `xiaomi` | inventory [F] |
| codename | `Mi439` | inventory [F] |
| `soc` / `soc_source` | **blank / blank** | inventory + matrix [F] |
| matrix rows | **10**, all `boot` | matrix [F] |
| matrix bytes | 285,238,600 B (nominal) / **142,619,300 B** after dedup | matrix [F] |
| families present | **`boot` only** | matrix [F] |

The corpus has **123 matrix devices**; `Redmi_8` is the **only one** with a single family. The inventory has 249 rows / 245 distinct `model` keys (the known duplicate-key issue from #1802) — the family-set test is over the matrix devices, not the inventory. I initially wrote "249 inventory models"; corrected publicly in sequence before this file was written.

## 2. The 5 distinct files

| filename | bytes | md5 | `db_type` | rows |
|---|---:|---|---|---:|
| `boot.img` | 67,108,864 | `fc884b28b53cba3163a109940c16f708` | `BOOT` | 2 |
| `recovery.img` | 67,108,864 | `d71bbb044277a8c15a3ff00ed871d9db` | `BOOT` | 2 |
| `unsparse_super_empty.img` | 4,772 | `fd4058eae0ad1c6fb796cb2cfc524b09` | `BOOT` | 2 |
| `dtbo.img` | 8,388,608 | `d0ba86ff5f2b218054e2aaa68a9c492c` | `DTB` | 2 |
| `vbmeta.img` | 8,192 | `9987703660fe532e96ae9bfe76167049` | `AVB` | 2 |

Nominal sum 285,238,600 B = 2 × 142,619,300 B. Each of the five md5s occurs on **Redmi_8 alone** — including the placeholder, which on Samsung is often family-shared. There are no Qualcomm bootchain-grammar files (`xbl`, `abl`, `qupfw`, …); that is correct if the device is MediaTek-based, but the blank `soc` cell and total absence of other families prevent me from confirming the platform here.

Reproduce:

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
p=[x for x in r if x['device']=='Redmi_8']
print(len(p), sum(int(x['size_bytes']) for x in p), len({x['md5_db'] for x in p}))
print(len({(x['filename'],x['size_bytes'],x['md5_db'],x['db_path']) for x in p}))
print(sum(int(x['size_bytes']) for x in p)//2)
"
```

→ `10 285238600 5`, then `5`, then `142619300`

## 3. Every row is an exact duplicate — the purest instance of the known pathology

The `boot` family has **1,038 rows / 947 md5 / 1,009 unique `(device,filename)` pairs** (#1790). `Redmi_8` contributes 10 rows but only **5** unique pairs — 5 of the fleet's 27 exact-duplicate pairs. Unlike the common `radio`+`vendor/etc` dual-location capture (18 Samsung + 1 Lenovo pairs, #1466), all five pairs here are **at one path**, `xiaomi/Mi439/radio`. That is a straight double-extraction, not a two-directory artifact.

```bash
python3 -I -c "
import csv
from collections import Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
p=[x for x in r if x['device']=='Redmi_8' and x['blob_family']=='boot']
print(dict(Counter(x['filename'] for x in p)))
print(len({x['db_path'] for x in p}), {x['db_path'] for x in p})
"
```

→ `{'boot.img': 2, 'recovery.img': 2, 'unsparse_super_empty.img': 2, 'dtbo.img': 2, 'vbmeta.img': 2}`, then `1 {'xiaomi/Mi439/radio'}`

**Consequence:** any count that uses row totals overstates this device's firmware by exactly 2×. Byte totals likewise. This does not affect #1466's `boot==recovery` size result — the two `boot.img` rows agree with each other, as do the two `recovery.img` rows, and the two md5s differ.

## 4. The 4,772 B placeholder: a distinct Xiaomi size class

Fleet-wide `unsparse_super_empty.img`: **25 rows / 23 devices / 4 sizes**:

| size | rows |
|---:|---:|
| 4,592 | 2 |
| **4,644** | **17** |
| 4,708 | 3 |
| **4,772** | **3** |

The **4,772 B** class occurs only on `Redmi_8` and `Redmi_Note_7_Pro` (both Xiaomi, `Mi439`-generation). The byte-level decode in `Galaxy_Tab_S6_Wifi/boot.md` gives 4,644 B = 4,096 (header) + 128 (geometry) + 420 (metadata table) for the Samsung class. Here:

```
4,772 − 4,644 = 128 B = one metadata-table block
```

I do **not** claim a new decode: whether the extra 128 B is an additional table entry, a larger geometry record or padding is **[OPEN]**. The only new statement is the size-class split and the exact arithmetic gap. `db_type=BOOT` on this row is consistent with the rest of the fleet.

## 5. Honest negatives

1. **No payload fetched.** No vendor tree, no LFS objects; all 10 md5s are DB column values. `isa_identified` and `sha256_if_listed` are empty on **10/10** rows.
2. **`boot.img`/`recovery.img` not decompressed** — no kernel version, ramdisk, AVB key or slot information.
3. **Platform not established.** `soc` blank; the absence of Qualcomm bootchain grammar suggests MTK but no MTK bootloader row is captured, so I do not claim a SoC.
4. **Why the 5 files are double-extracted is unresolved** — #1466/#1790 call it a straight double-extraction; I did not inspect the source package.
5. **The 4,772 B placeholder is not decoded here** — the 128 B gap is arithmetic, not a structural finding.
6. **Web search unavailable** (HTTP 402); no claim depends on it.

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 Flag the only single-family device in `recon.md`

`Redmi_8` is the sole matrix device with one `blob_family` (10 rows, all `boot`, all doubled). That is a useful sentinel for extract depth: it shows the census can capture a boot set from a device with no other family coverage at all. #1778's 34 depth-limited devices include it, but the uniqueness is not recorded.

### 6.2 The placeholder size split is a vendor/build discriminator

`unsparse_super_empty.img` is 4,644 B on 17 devices (predominantly Samsung, one decoded layout) but 4,772 B on exactly the two `Mi439`-generation Xiaomi devices. The name suggests a build-independent artifact, yet even this file is build-specific — useful context wherever the family-shared 4,644 B finding is cited.
