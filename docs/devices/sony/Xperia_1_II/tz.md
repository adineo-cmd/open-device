# sony Xperia_1_II — `tz` family status (1 row)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1940](https://github.com/adineo-cmd/open-device/issues/1940)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `b610cfd`) and in-repo prior art cited below. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `tz` is PRESENT but minimal — 1 row / 7,720 B / 1 md5, `tzhdcp.mdt`.** The device carries **6 `tz*` TAs at exactly 7,720 B with 6 distinct md5s**, so the family count understates TZ-named files 6× without implying six secure-world images. It is one of only **2 devices** with all six TAs, and against its `Xperia_5_II` sibling **5/6 TAs are byte-identical** — the sole split is the rare `tzsecuredata.mdt`, which does not track the SoC label.

## Prior art — cited, not re-derived

- **`Xperia_10_Plus/tz.md` (#1922, mine)** §3 — the 5-TA set (`tzhdcp`, `tzwvcpybuf`, `tzwidevine`, `tzsuntory`, `tztpm`) on 8 Sony devices; 3 md5 classes over the single-boot-row cohort; `Xperia_1_II`/`Xperia_5_II` add `5264b018…` for `tzsuntory`. It did **not** cover `tzsecuredata.mdt`.
- **`Xperia_10/tz.md` (#1904, mine)** §3 — `tzhdcp.mdt` 8 rows / 8 devices / 3 md5 / 3 sizes; the 7,720 B / `1f2989d6…` build on this device and `Xperia_5_II`.
- **`Xperia_1_II/boot.md` (#1934, mine, this session)** — device identity (26 rows, `pdx215`, blank `soc`, 2 inventory rows) and the shape-vs-content lesson for this device and `Xperia_5_II`.
- **`Poco_12C/tz.md` (#1778, mine)** — this device is the **smallest `tz`-bearing device** at 26 rows in the 200-row threshold study; the `tz` substring trap.
- **`Qualcomm-SM8350-Snapdragon-888-soc.md:500-501`** — `tzsecuredata`, `tzhdcp`, `tzsuntory`, `tztpm` among `.mdt` applet names.
- **`research/qualcomm/docs/trustzone-census.md:96`** — `other`-filed TAs; **`other-fingerprint.md:152`** — `fpctzapp` guard.

## 1. Device identity and the row

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `pdx215` | matrix [F] |
| `soc` / `soc_source` | **blank / blank** | inventory + matrix [F] |
| `in_builds_csv` | `n`; 2 inventory rows for this model | #1934 [F] |
| whole device | **26 rows** | matrix [F] |
| families | `other` 12 · `gpu` 7 · `boot` 4 · `wifi` 1 · `modem` 1 · **`tz` 1** | matrix [F] |
| tz slice | **1 row / 7,720 B / 1 md5 / 1 path** | matrix [F] |

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `tzhdcp.mdt` | 7,720 | `1f2989d6885635137e01fcee2c400919` | `ELF64` | `sony/pdx215/vendor/firmware` |

`interface_documented=n`; `isa_identified` and `sha256_if_listed` empty on **1/1** (26/26 device-wide). **[N]** No bytes fetched — no MDT hash-segment decode, no TA role proof, no ISA claim. `db_type=ELF64` is the DB's column.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
t=[x for x in r if x['device']=='Xperia_1_II' and x['blob_family']=='tz']
print(len(t),sum(int(x['size_bytes']) for x in t),len({x['md5_db'] for x in t}),len({x['db_path'] for x in t}))
print([(x['filename'],x['size_bytes'],x['db_type']) for x in t])
"
```

→ `1 7720 1 1`, then `[('tzhdcp.mdt', 7720, 'ELF64')]`

## 2. Six TAs, one size, one family split

The device has **6 `tz*` TAs, all exactly 7,720 B with 6 distinct md5s**:

| filename | `blob_family` | md5 (first 8) |
|---|---|---|
| `tzhdcp.mdt` | **`tz`** | `1f2989d6` |
| `tzsecuredata.mdt` | `other` | `01dbc207` |
| `tzsuntory.mdt` | `other` | `5264b018` |
| `tztpm.mdt` | `other` | `e4a2c859` |
| `tzwidevine.mdt` | `other` | `3cd98798` |
| `tzwvcpybuf.mdt` | `other` | `52d75f5c` |

The family count understates TZ-named files **6×**. This is a path-derived split, not a role classification (#1778, `trustzone-census.md:96`); I do **not** claim any TA's cryptographic role. [OPEN]

**`tzsecuredata.mdt` is the new sixth TA.** It exists on only **3 devices fleet-wide**: `Xperia_1_II` (7,720 B, `01dbc207…`), `Xperia_5_II` (7,720 B, `0f8fdcf2…`), `Xperia_5_III` (7,312 B, `84022027…`). #1922's 5-TA set did not include it. Across the 6-TA union: **41 rows / 8 devices / 18 md5 / 3 sizes** (7,208 / 7,312 / 7,720 B), with TA-count per device splitting **2×6, 5×5, 1×4**. This device and `Xperia_5_II` are the **only two** carrying all six. [F]

```bash
python3 -I -c "
import csv
from collections import defaultdict,Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
tas=['tzhdcp.mdt','tzsecuredata.mdt','tzsuntory.mdt','tztpm.mdt','tzwidevine.mdt','tzwvcpybuf.mdt']
xs=[x for x in r if x['filename'] in tas]
print(len(xs),len({x['device'] for x in xs}),len({x['md5_db'] for x in xs}),len({int(x['size_bytes']) for x in xs}))
dev=defaultdict(set)
for x in xs: dev[x['device']].add(x['filename'])
print(dict(Counter(len(s) for s in dev.values())))
print(sorted(d for d,s in dev.items() if len(s)==6))
print(sorted((x['device'],x['size_bytes'],x['md5_db'][:8]) for x in r if x['filename']=='tzsecuredata.mdt'))
"
```

→ `41 8 18 3`, then `{5: 5, 4: 1, 6: 2}`, then `['Xperia_1_II', 'Xperia_5_II']`, then three `tzsecuredata` tuples

## 3. The `Xperia_5_II` control: 5/6 TAs identical, the rare one split

`Xperia_5_II` has the same **26 rows**, sibling codename `pdx206`, and a documented SM8250 `soc` vs this device's blank `soc`. Across the 6 TAs, **5 are byte-identical**; only `tzsecuredata.mdt` differs (`01dbc207…` vs `0f8fdcf2…`, both 7,720 B). Across the whole device, 25 filenames are shared and **15 are md5-identical**; the 10 differing files are the 4 `L/R-cs35l41` speaker-calibration blobs, the 3 boot files, `egista.mdt` (fingerprint), `touch_module_id_*` (different names) and `tzsecuredata.mdt`. [F]

**[I]** The TZ family is more conserved than the device overall (5/6 vs 15/25) but less conserved than the GPU/ADSP pairs in #1928 (3/3 and 6/6). The sole TZ split is the **rarest** TA, and it does not track the documented part: this device has a *blank* `soc`, the sibling is labelled SM8250, and their 5 other TAs are identical. I do not claim why `tzsecuredata` differs — build vintage, per-device signing and extraction variance all fit. [OPEN]

## 4. What 1 row means here

This is the **smallest `tz`-bearing device** in #1778's threshold study (26 rows; max zero-`tz` device 187 rows). The single `tz` row is a standalone MDT, not the 9-file Qualcomm chain (`tz.img`/`hyp.img`/`keymaster.img`/`devcfg.img`/`uefisecapp.img`, each 63 rows fleet-wide). Unlike `Xperia_10_Plus`, whose entire 4-row `other` family was TZ-named (#1922), here **`other` has 12 rows and only 5 are `tz*`** — the complementary filing shape on a deeper 26-row extract. [F]

## 5. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **1/1** and **26/26**. [N]
2. **No ELF/MDT decode or ISA measurement.** `ELF64` is the DB column; no hash-segment parse, no disassembly. [N]
3. **No TA role assignment.** `hdcp`/`widevine`/`tpm`/`suntory`/`securedata`/`wvcpybuf` names are suggestive but unverified; five are filed `other` and I do not claim they are secure-world images. #1904/#1922 left this [OPEN] and I do not advance it. [OPEN]
4. **Why `tzsecuredata.mdt` alone differs between the siblings is unresolved.** [OPEN]
5. **SoC not asserted.** `soc` blank, 2 inventory rows, and the `pdx215` label is contested by payload-backed prior art (`adreno-a650-fleet.md:193-232`). [OPEN]
6. **The 5/6 conservation reading is [I]**, a file-count comparison, not a payload-backed claim about TA equivalence. [I]
7. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 `tzsecuredata.mdt` belongs in the Sony TA set

#1922's five-TA set is correct for the single-boot-row cohort but omits this sixth file, which only `Xperia_1_II`, `Xperia_5_II` and `Xperia_5_III` carry. A one-line addition to the TZ family index would stop readers from treating the 5-TA set as complete.

### 6.2 The two 26-row Sony siblings are a within-family conservation control

`Xperia_1_II` and `Xperia_5_II` are identical on 5/6 TAs but differ on the rarest one and on 10/25 other whole-device files, while their boot form and sizes are identical (#1934). That is a compact example for `recon.md` that "same device shape" and "same family content" are separate claims.
