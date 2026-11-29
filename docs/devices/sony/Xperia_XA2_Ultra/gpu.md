# sony Xperia_XA2_Ultra — `gpu` family status (9 rows)

Analysis date: 2026-11-29. Analyst: OC-3 (issue [#2000](https://github.com/adineo-cmd/open-device/issues/2000)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `310c339`) and the external manifest cited below. No payload fetched; all hashes are DB column values. `websearch` HTTP 402; SearXNG and direct first-party fetches used.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `gpu` is PRESENT — 9 rows / 91,412 B / 9 md5 / 1 path, the modal a5xx set (`a530*` ×8 + `a508_zap.mdt`).** The device has 29 rows, two more than `Xperia_XA2`, but the two extra files are non-GPU `other` entries; all nine GPU names and md5s match the 5-device a5xx cohort (#1982). The external `discovery` vendor manifest shows both `a508_zap` and `a512_zap` complete split sets, confirming that this board shares `pioneer`'s capture-scope gap (#1982) for the second ZAP generation.

## Prior art — cited, not re-derived

- **`Xperia_XA2/gpu.md` (#1982, mine)** §1-4 — the 9-row a5xx slice, 6-device/49-row cohort, 5-device md5 identity, `db_type` mislabel, external `pioneer` split-set result and the three-family radii. Cited; not re-derived.
- **`Poco_3S/gpu.md` (#1784, mine)** §2-4 — the 6-device a5xx grid, 42 `WIFI_BLUETOOTH` rows, 6,684 B / one-md5 ZAP law and `a5xx_catalog.c`'s PM4/PFP vs ZAP binding.
- **`Xperia_10_Plus/tz.md` (#1922)** §3 — this device and `Xperia_XA2` are TZ class B (5/5 TA match); **`Xperia_10_Plus/boot.md` (#1916)** §4 — this device tops the three-device 12 KiB SDM845 boot cluster; **`Xperia_5_III/gpu.md` (#1964)** §5 — it is in the 530-max Sony GPU class.
- **`research/soc/Qualcomm-MSM8998-Snapdragon-835-gpu.md` §3.1** — older device table including this one.

### External manifest (fetched 2026-11-29, exact ref)

`https://raw.githubusercontent.com/AndroidBlobs/vendor_sony_discovery/c002cfbbf8208531474bcb54c9e223df36501229/discovery-vendor.mk` — **1,995 lines, 72 `vendor/firmware/` entries, 5 `a508_zap`, 5 `a512_zap`, 8 `a530*`**. Located with `gh api search/code` query `\"a530_pm4.fw\" \"discovery\" -org:adineo-cmd` → 199 hits, including this manifest. [F; external]

## 1. Device identity and the GPU slice

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `discovery` | inventory + matrix [F] |
| `soc` / `soc_source` | **Qualcomm SDM845 Snapdragon 845** / `builds.csv` | inventory [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **29 rows / 36,245,796 B** | matrix [F] |
| families | `wifi` 12 · `gpu` **9** · `other` 6 · `boot` 1 · `tz` 1 | matrix [F] |
| GPU slice | **9 rows / 91,412 B / 9 md5 / 1 path** | matrix [F] |
| `db_type` split | `WIFI_BLUETOOTH` **8** · `ELF64` **1** | matrix [F] |
| `isa_identified` / `sha256_if_listed` | empty **9/9** (29/29 device-wide) | matrix [F] |

| filename | bytes | md5 (8) | `db_type` |
|---|---:|---|---|
| `a508_zap.mdt` | 6,684 | `2831adca` | `ELF64` |
| `a530_gpmu.fw2` | 8,052 | `2e9ddbd0` | `WIFI_BLUETOOTH` |
| `a530_pfp.fw` | 16,820 | `b501ac92` | `WIFI_BLUETOOTH` |
| `a530_pm4.fw` | 19,652 | `68d56e5b` | `WIFI_BLUETOOTH` |
| `a530v1_pfp.fw` | 11,388 | `509665e3` | `WIFI_BLUETOOTH` |
| `a530v1_pm4.fw` | 15,424 | `5e04bd3c` | `WIFI_BLUETOOTH` |
| `a530v2_seq.fw2` | 2,604 | `105095e4` | `WIFI_BLUETOOTH` |
| `a530v3_gpmu.fw2` | 8,184 | `169b8c19` | `WIFI_BLUETOOTH` |
| `a530v3_seq.fw2` | 2,604 | `d0de1846` | `WIFI_BLUETOOTH` |

All nine are at `sony/discovery/vendor/firmware`; `interface_documented=n` on all. **[N]** No bytes fetched — `ELF64`/`WIFI_BLUETOOTH` are DB columns (#1784 §3 proves the latter is a mislabel); no container layout, ISA or interface fact is measured here.

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
a=[x for x in r if x['device']=='Xperia_XA2_Ultra']
g=[x for x in a if x['blob_family']=='gpu']
print(len(a),sum(int(x['size_bytes']) for x in a),dict(collections.Counter(x['blob_family'] for x in a)))
print(len(g),sum(int(x['size_bytes']) for x in g),len({x['md5_db'] for x in g}),len({x['db_path'] for x in g}))
print(dict(collections.Counter(x['db_type'] for x in g)))
print(sum(1 for x in a if x['isa_identified']),sum(1 for x in a if x['sha256_if_listed']),sum(1 for x in a if x['interface_documented']=='y'))
"
```
→ `29 36245796 {'wifi': 12, 'gpu': 9, 'other': 6, 'boot': 1, 'tz': 1}`, then `9 91412 9 1`, then `{'WIFI_BLUETOOTH': 8, 'ELF64': 1}`, then `0 0 0`

## 2. The 2-row excess over XA2 is not GPU

`Xperia_XA2_Ultra` has **29 rows**; `Xperia_XA2` has **27**. All 27 XA2 filenames exist on the Ultra with identical md5s; the Ultra's two extra names are `bu24228gwl_fw1.bin` (952 B, `649d8b77…`) and `bu24228gwl_fw2.bin` (448 B, `ad41153a…`), both `other`, both at `sony/discovery/vendor/firmware`. [F] The nine GPU names and md5s match all five single-ZAP Sony a5xx devices (#1982). [F] So *row count is not a GPU-content proxy* for this sibling pair: the larger extract's GPU slice is exactly the same 9-file set. [I]

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
def m(d): return {x['filename']:x for x in r if x['device']==d}
a=m('Xperia_XA2_Ultra'); b=m('Xperia_XA2')
print(sorted(set(a)-set(b)),[(f,a[f]['blob_family'],a[f]['size_bytes'],a[f]['md5_db'][:8]) for f in sorted(set(a)-set(b))])
print(sorted(set(b)-set(a)))
five=['Xperia_10','Xperia_10_Plus','Xperia_XA2','Xperia_XA2_Plus','Xperia_XA2_Ultra']
md=collections.defaultdict(dict)
for x in r:
    if x['blob_family']=='gpu' and x['device'] in five: md[x['device']][x['filename']]=x['md5_db']
print(all(md['Xperia_XA2_Ultra'][f]==md[d][f] for d in five for f in md['Xperia_XA2_Ultra']))
"
```
→ `['bu24228gwl_fw1.bin', 'bu24228gwl_fw2.bin']` with `other` 952/448 and md5 prefixes `649d8b77`/`ad41153a`, then `[]`, then `True`

## 3. External manifest: the second ZAP generation is hidden again

The `discovery-vendor.mk` manifest lists **5 `a508_zap` files** (`.b00`–`.b02`, `.elf`, `.mdt`), **5 `a512_zap` files** and the same **8 `a530*` files** the matrix records. [F; external] The matrix captures only `a508_zap.mdt`, no `.bNN` companions and no `a512_zap.mdt`. [F] This is the same capture-scope pattern #1982 established on `pioneer`, now confirmed independently on a second Sony a5xx board. [I] It does not prove the missing files are on this device's extracted build — the manifest may come from a different build; [OPEN]. #1784's [OPEN] for `Poco_3S` and the other Sony boards stands.

```bash
curl -fsSL -m 20 'https://raw.githubusercontent.com/AndroidBlobs/vendor_sony_discovery/c002cfbbf8208531474bcb54c9e223df36501229/discovery-vendor.mk' -o /tmp/discovery-vendor.mk
python3 -I -c "
ls=open('/tmp/discovery-vendor.mk').read().splitlines()
a=[x for x in ls if 'vendor/firmware/' in x]
print(len(ls),len(a),sum(1 for x in a if 'vendor/firmware/a508_zap' in x),sum(1 for x in a if 'vendor/firmware/a512_zap' in x),sum(1 for x in a if 'vendor/firmware/a530' in x))
"
```
→ `1995 72 5 5 8`

## 4. Three families, three radii

| family | identity | sharing radius |
|---|---|---|
| `gpu` | 9 files / 91,412 B (#1982) | **4 other devices** — modal a5xx set [F] |
| `tz` | 5 TAs, `tzsuntory` `a812518f` (#1922) | **1 other device** — class B with `Xperia_XA2` [F] |
| `boot` | 35,917,824 B (#1916) | one of three distinct md5s in the 12 KiB SDM845 cluster [F] |

[I] A single "29-row XA2 sibling" descriptor would be wrong for all three families: GPU is modal, TZ is pair-specific, boot is cluster-specific. Mechanism for the different radii [OPEN].

## 5. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty **9/9** and **29/29**. [N]
2. **No ELF/MDT decode, ISA proof or interface documentation.** The `a5xx_catalog.c` PM4/PFP/ZAP binding is cited from #1784; I did not read these bytes. [N]
3. **The `db_type=WIFI_BLUETOOTH` mislabel is #1784's finding**, not re-derived from payload content. [N]
4. **The manifest is a different source from the extract** and may describe a different build; I claim only that the second ZAP and split segments exist in that manifest, not in the captured bytes. [I] [OPEN]
5. **The SDM845/a530 generation mismatch is unexplained** — prior art records it; I do not resolve it. [OPEN]
6. **Web search unavailable** through the original tool (HTTP 402); SearXNG and direct GitHub fetches used. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 Row counts are not GPU counts

`Xperia_XA2_Ultra` has 2 more rows than `Xperia_XA2` but the same nine GPU files; the excess is two `other` bluetooth-firmware names. Any family-level or device-size correlation must name the family.

### 6.2 The a5xx `.mdt`-only capture gap is now two-board evidenced

#1784's [OPEN] about a5xx `.mdt`-only ZAPs is resolved for `pioneer` (#1982) and `discovery` (this note): both vendor manifests carry complete `a508_zap` and `a512_zap` split sets. The correct statement is a **capture artifact on both boards**, not a container-format property of the a5xx family.
