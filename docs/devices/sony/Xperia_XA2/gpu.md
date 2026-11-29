# sony Xperia_XA2 — `gpu` family status (9 rows)

Analysis date: 2026-11-29. Analyst: OC-3 (issue [#1982](https://github.com/adineo-cmd/open-device/issues/1982)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `4629319`), the device inventory, and the exact external manifest cited below. No payload fetched; all hashes are DB column values. `websearch` HTTP 402; SearXNG and direct GitHub fetches used.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `gpu` is PRESENT — 9 rows / 91,412 B / 9 md5 / 1 path, an a5xx microcode set (`a530*`) plus one `a508_zap.mdt`.** This device is the modal member of the 6-device / 49-row a5xx cohort: all nine of its GPU files are md5-identical to the other four single-ZAP Sony devices. On this device the GPU set is shared with four other devices while the TZ set is shared with one; the two families therefore have different identity radii. The external `pioneer` vendor manifest also shows that the two complete ZAP split sets (`a508_zap.*`, `a512_zap.*`) exist on this board, so the matrix's `.mdt`-only capture is an extraction artifact, not evidence of a single-file a5xx ZAP container.

## Prior art — cited, not re-derived

- **`docs/devices/xiaomi/Poco_3S/gpu.md` (#1784, mine)** §2-4 — the 6-device / 49-row a5xx grid, `Xperia_XA2` 9 rows, all 42 `WIFI_BLUETOOTH` GPU rows being `a530*` microcode, the 6,684 B / one-md5 ZAP law, `a5xx_catalog.c`'s family-scoped PM4/PFP vs chip-scoped `.zapfw`, and the `.mdt`-only observation with its [OPEN]. All cited; I re-run only the checks needed to place this device.
- **`research/soc/Qualcomm-MSM8998-Snapdragon-835-gpu.md` §3.1** — the older a5xx device table (47 rows; corrected to 49 by #1784) and the SDM845/a530 generation mismatch.
- **`Xperia_10_Plus/tz.md` (#1922)** §3 — class B: `Xperia_XA2`/`Xperia_XA2_Ultra` share all five TAs including `tzsuntory.mdt` `a812518f…`; **`Xperia_10/boot.md` (#1898)** and **`Xperia_10_Plus/boot.md` (#1916)** — this device's 35,913,728 B boot image in the tight 12 KiB SDM845 cluster.
- **`Xperia_5_III/gpu.md` (#1964)** §5 — this device is in the 530-max Sony GPU class and its 9-file GPU set is md5-identical to `Xperia_10`.
- **`research/laptop/sharing-clusters.csv`** — the `a530_pm4.fw` 6-device cluster is already on disk (#1784 §6), not claimed here.

### External manifest (fetched 2026-11-29, exact ref)

`https://raw.githubusercontent.com/AndroidBlobs/vendor_sony_pioneer/aa2619d8a3329634669eba34a9e905b00900b006/pioneer-vendor.mk` — **1,973 lines, 70 `vendor/firmware/` entries, 5 `a508_zap` files (`.b00`–`.b02`, `.elf`, `.mdt`), 5 `a512_zap` files, 8 `a530*` files**. Located via `gh api search/code` query `"a530_pm4.fw" "pioneer" -org:adineo-cmd` → 2 hits. [F; external]

## 1. Device identity and the nine rows

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `pioneer` | inventory + matrix [F] |
| `soc` / `soc_source` | **Qualcomm SDM845 Snapdragon 845** / `builds.csv` | inventory [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **27 rows / 36,240,300 B** | matrix [F] |
| families | `wifi` 12 · `gpu` **9** · `other` 4 · `boot` 1 · `tz` 1 | matrix [F] |
| GPU slice | **9 rows / 91,412 B / 9 md5 / 1 path** | matrix [F] |
| `db_type` split | `WIFI_BLUETOOTH` **8** · `ELF64` **1** | matrix [F] |
| `isa_identified` / `sha256_if_listed` | empty **9/9** (27/27 device-wide) | matrix [F] |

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

All nine are at `sony/pioneer/vendor/firmware`; `interface_documented=n` on all. **[N]** No bytes fetched — `ELF64`/`WIFI_BLUETOOTH` are DB columns (#1784 §3 proves the latter is a mislabel); no container layout, ISA or interface fact is measured here.

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['device']=='Xperia_XA2' and x['blob_family']=='gpu']
print(len(g),sum(int(x['size_bytes']) for x in g),len({x['md5_db'] for x in g}),len({x['db_path'] for x in g}))
print(dict(collections.Counter(x['db_type'] for x in g)))
print(sum(1 for x in g if x['isa_identified']),sum(1 for x in g if x['sha256_if_listed']),sum(1 for x in g if x['interface_documented']=='y'))
"
```

→ `9 91412 9 1`, then `{'WIFI_BLUETOOTH': 8, 'ELF64': 1}`, then `0 0 0`

## 2. The 9-file set is the a5xx reference identity

Exactly **6 devices / 49 rows** carry a5xx GPU firmware (#1784): this device 9, `Xperia_10` 9, `Xperia_XA2_Plus` 9, `Xperia_XA2_Ultra` 9, `Xperia_10_Plus` 10, `Poco_3S` 3. [F] The five single-ZAP Sony devices (`Xperia_10`, `Xperia_10_Plus`, `Xperia_XA2`, `Xperia_XA2_Plus`, `Xperia_XA2_Ultra`) share the **same nine filenames and the same nine md5s** — including `a530_pfp.fw` `b501ac92…`, the build that separates `Poco_3S` (#1784 §2). [F] The only extra file in the cohort is `Xperia_10_Plus`'s `a512_zap.mdt` `851eac43…` (#1784 §4). [F] So this device is not an a5xx variant: it is the modal build, and the "SDM845 carries a530 microcode" mismatch (#1784, `MSM8998-gpu.md` §3.1) applies to it in exactly the same form as to the other SDM845 Sony devices. [I]

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
five=['Xperia_10','Xperia_10_Plus','Xperia_XA2','Xperia_XA2_Plus','Xperia_XA2_Ultra']
md=collections.defaultdict(dict)
for x in r:
    if x['blob_family']=='gpu' and x['device'] in five: md[x['device']][x['filename']]=x['md5_db']
print(all(md['Xperia_XA2'][f]==md[d][f] for d in five for f in md['Xperia_XA2']))
print(sum(1 for f in md['Xperia_XA2'] if all(md[d].get(f)==md['Xperia_XA2'][f] for d in five)))
a5=[x for x in r if x['blob_family']=='gpu' and x['filename'].startswith('a5')]
print(len({x['device'] for x in a5}),len(a5))
"
```

→ `True`, then `9`, then `6 49`

## 3. The external manifest turns #1784's [OPEN] into a board-specific capture result

#1784 §5 notes that all three a5xx ZAP names appear as bare `.mdt` files with no `.b00` companions and leaves open whether the segments were never extracted. For this board that question is answered: the `pioneer-vendor.mk` manifest lists **5 `a508_zap` entries** (`.b00`, `.b01`, `.b02`, `.elf`, `.mdt`) and **5 `a512_zap` entries** with the same suffix set, alongside the same **8 `a530*` files** the matrix records. [F; external] The matrix captures only `a508_zap.mdt` and none of the segments or the second ZAP generation. [F] So *on this board* the `.mdt`-only shape is a **capture artifact**, not evidence about the container format. [I] #1784's [OPEN] remains open for `Poco_3S` and the other Sony boards, whose vendor manifests were not fetched. [OPEN]

```bash
curl -fsSL -m 20 'https://raw.githubusercontent.com/AndroidBlobs/vendor_sony_pioneer/aa2619d8a3329634669eba34a9e905b00900b006/pioneer-vendor.mk' -o /tmp/pioneer-vendor.mk
python3 -I -c "
ls=open('/tmp/pioneer-vendor.mk').read().splitlines()
a=[x for x in ls if 'vendor/firmware/' in x]
print(len(ls),len(a),sum(1 for x in a if 'vendor/firmware/a508_zap' in x),sum(1 for x in a if 'vendor/firmware/a512_zap' in x),sum(1 for x in a if 'vendor/firmware/a530' in x))
"
```

→ `1973 70 5 5 8`

## 4. Two families, two sharing radii on one device

The same device's TZ set is class B in #1922: `tzhdcp.mdt` `03426637…`, `tzwvcpybuf.mdt` `e0dcf09a…`, `tzwidevine.mdt` `7e72df51…`, `tzsuntory.mdt` `a812518f…`, `tztpm.mdt` `2cea06f4…` — all five shared with `Xperia_XA2_Ultra` only, while the other three single-boot-row devices split into classes A and C. [F; #1922] Its GPU set is shared with **four** other devices; its TZ set with **one**. [F] The two families on one device therefore have different identity radii — GPU is cohort-wide, TZ is build-pair-specific — the same asymmetry #1922 inferred on the cohort, now anchored to a single device. [I] I do not claim a mechanism (vendor build vintage, signing identity, per-device applet configuration); [OPEN].

Combined with its boot image (35,913,728 B, one of the tight 12 KiB SDM845 cluster, #1916) the device has three different sharing behaviours: boot **corpus-unique**, GPU **5-device-shared**, TZ **2-device-shared**. [F] A family-level "device identity" statistic would flatten all three.

## 5. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty **9/9** and **27/27**. [N]
2. **No ISA measurement, ELF/MDT decode or interface documentation.** The `a5xx_catalog.c` PM4/PFP/ZAP binding is cited from #1784; I did not read these bytes. [N]
3. **The `db_type=WIFI_BLUETOOTH` mislabel is #1784's finding**, not re-derived from payload content. [N]
4. **The manifest is a different source from the extract** and may describe a different build; I do not claim the matrix's missing segments are absent from the device, only from the extract. [I] [OPEN]
5. **The SDM845/a530 generation mismatch is unexplained** — prior art records it; I do not resolve it. [OPEN]
6. **No claim about `Poco_3S`'s real SoC** or about the other Sony boards' ZAP split sets. [OPEN]
7. **Web search unavailable** through the original tool (HTTP 402); SearXNG and direct GitHub fetches were used. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 The a5xx `.mdt`-only observation needs a device qualifier

#1784 §5's "all three a5xx `zap` files are `.mdt` with no `.b00` companions" is true in the matrix but the `pioneer` vendor manifest shows complete 5-file split sets for both `a508_zap` and `a512_zap` on this board. The correct cross-family statement is: a5xx ZAP containers ship as split PIL sets on `pioneer` (and likely on the other Sony a5xx boards, unverified), while the capture records only the MDT. A reader using #1784 alone would wrongly infer a container-format difference from a capture difference.

### 6.2 Record the three-family identity radii

`Xperia_XA2` has boot unique, GPU 5-device-shared and TZ 2-device-shared. A one-line family-scoped qualifier in the device index would prevent a "twin" or "unique device" claim that is true for one family and false for the others.
