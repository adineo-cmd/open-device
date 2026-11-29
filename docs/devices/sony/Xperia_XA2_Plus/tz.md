# sony Xperia_XA2_Plus — `tz` family status (1 row)

Analysis date: 2026-11-29. Analyst: OC-3 (issue [#1994](https://github.com/adineo-cmd/open-device/issues/1994)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `cdcc37b`) and the external manifests cited below. No payload fetched; all hashes are DB column values. `websearch` HTTP 402; SearXNG and direct first-party fetches used.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `tz` is PRESENT but minimal — 1 row / 7,208 B / 1 md5, `tzhdcp.mdt`.** The row is a **filing boundary**: five TZ-named MDTs exist on this device, all exactly 7,208 B, but four are filed `other`. An external `voyager_dsds` vendor manifest lists 9 files per TA (`.b00`–`.b07` + `.mdt`) for all five, so the matrix's single row reflects both the family filing rule and capture scope, not an absent TZ chain. This device is the **sole class-C holder** of the 5-TA set (#1922): four TAs match every sibling, `tzsuntory.mdt` alone differs.

## Prior art — cited, not re-derived

- **`Xperia_10_Plus/tz.md` (#1922, mine)** §2-4 — the class-A/B/C split over 8 holders, 7 full-set devices, 4/5 TAs identical fleet-wide, this device's `ac80c776` `tzsuntory` as class C, the 4-of-120 `other`-family-is-TZ result, and the two-directional `tz*` trap. All prior art; I re-run only this device's anchors.
- **`Xperia_5_II/tz.md` (#1958, mine)** §2/§3 — the three-class family partition (chain 63 devices / 4,232 rows, Pixel `gsa` 16 / 24, Sony standalone MDT 8 / 8), `tzhdcp.mdt` 8 rows / 3 md5 / 3 sizes, with 7,208 B `03426637` on five devices incl. this one.
- **`Xperia_1_II/tz.md` (#1940)** — the 6-TA 7,720 B class is a different size cohort; **`Xperia_5_V/tz.md` (#1976)** — zero-`tz` control; **`Poco_12C/tz.md` (#1778)** §4/§10 — SM6375 contrast and substring trap.
- **`Xperia_XA2_Plus/boot.md` (#1988, mine)** — this device's 27-row identity and doubly-unique boot image; **`Xperia_XA2/gpu.md` (#1982, mine)** — the 9-file modal a5xx GPU set.

### External manifests (fetched 2026-11-29, exact refs)

- `https://raw.githubusercontent.com/AndroidBlobs/vendor_sony_voyager_dsds/e5c1c33562f26aee4deec5f880b7d30630185e68/voyager_dsds-vendor.mk` — **1,947 lines; 9 entries per TA** (`.b00`–`.b07` + `.mdt`) for `tzhdcp`, `tzsuntory`, `tztpm`, `tzwidevine`, `tzwvcpybuf`; **0 `tzsecuredata`, 0 `tz.img`**.
- `https://raw.githubusercontent.com/TheMuppets/proprietary_vendor_sony_voyager/b340d606e3b7a4d17d702f74de2e9bba2e26298b/voyager-vendor.mk` — 287 lines, only 2 `vendor/firmware/` entries, 0 TZ files (incomplete vendor.mk; quoted as a negative, not as proof of absence).

Located via `gh api search/code` query `"tzsuntory.mdt" "voyager" -org:adineo-cmd` → 5 hits. [F; external]

## 1. Device identity and the row

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `voyager` | inventory + matrix [F] |
| `soc` / `soc_source` | **Qualcomm SDM845 Snapdragon 845** / `builds.csv` | inventory [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **27 rows / 36,232,108 B** | matrix [F] |
| families | `wifi` 12 · `gpu` 9 · `other` 4 · `boot` 1 · **`tz` 1** | matrix [F] |
| tz slice | **1 row / 7,208 B / 1 md5 / 1 path** | matrix [F] |

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `tzhdcp.mdt` | 7,208 | `034266375ef446b6c0ea138b48adb6f7` | `ELF64` | `sony/voyager/vendor/firmware` |

`interface_documented=n`; `isa_identified` and `sha256_if_listed` empty **1/1** (27/27 device-wide). **[N]** No bytes fetched — no MDT hash-segment decode, no TA role proof, no ISA claim. `ELF64` is the DB column. This md5 is the 7,208 B build shared by **5** Sony devices (#1958). [F; #1958]

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
a=[x for x in r if x['device']=='Xperia_XA2_Plus']
t=[x for x in a if x['blob_family']=='tz']
print(len(a),sum(int(x['size_bytes']) for x in a),dict(collections.Counter(x['blob_family'] for x in a)))
print(len(t),t[0]['filename'],t[0]['size_bytes'],t[0]['md5_db'],t[0]['db_type'],t[0]['db_path'])
print([(x['filename'],x['blob_family'],x['size_bytes'],x['md5_db'][:8]) for x in a if x['filename'].startswith('tz')])
print(sum(1 for x in a if x['isa_identified']),sum(1 for x in a if x['sha256_if_listed']),sum(1 for x in a if x['interface_documented']=='y'))
"
```

→ `27 36232108 {'wifi': 12, 'gpu': 9, 'other': 4, 'boot': 1, 'tz': 1}`, then `1 tzhdcp.mdt 7208 034266375ef446b6c0ea138b48adb6f7 ELF64 sony/voyager/vendor/firmware`, then the 5 TZ-named rows, then `0 0 0`

## 2. One row hides five TAs; the manifest proves the split sets

The device has **5 `tz*` filenames, all exactly 7,208 B**: `tzhdcp.mdt` (`tz`), `tzwvcpybuf.mdt`, `tzwidevine.mdt`, `tzsuntory.mdt`, `tztpm.mdt` (all `other`). Its whole 4-row `other` family is TZ-named — one of only **4 of 120** `other`-carrying devices where that holds (#1922). [F; #1922] The `voyager_dsds` manifest lists **9 files per TA** (`.b00`–`.b07` + `.mdt`) for all five, i.e. **45** TZ files, with no `tzsecuredata` and no `tz.img`. [F; external] So the matrix's 1-row `tz` count is a **filing boundary** inside the `tz*` namespace, and the absent `.bNN` rows are **capture scope**, not proof of single-file containers. [I] The manifest may describe a different build; [OPEN].

```bash
python3 -I -c '
ls=open("/tmp/voyager-dsds.mk").read().splitlines()
for n in ("tzhdcp","tzsuntory","tztpm","tzwidevine","tzwvcpybuf","tzsecuredata"):
    print(n,sum(1 for x in ls if x.split("/")[-1].split(".")[0]==n))
print("tz.img",sum(1 for x in ls if x.split("/")[-1].startswith("tz.img")))
'
```

→ `tzhdcp 9`, `tzsuntory 9`, `tztpm 9`, `tzwidevine 9`, `tzwvcpybuf 9`, `tzsecuredata 0`, then `tz.img 0`

## 3. Class C: one applet differs against every close sibling

The 5-TA signature on this device is `03426637` / `e0dcf09a` / `7e72df51` / **`ac80c776`** / `2cea06f4` (#1922 class C). [F; #1922] Comparing all 27 filenames against `Xperia_XA2`, `Xperia_XA2_Ultra` and `Xperia_10_Plus`: **27 shared names in each pair, 24 identical md5s and exactly 3 differences** — `boot.img` (#1988), `bdwlan.bin`, and `tzsuntory.mdt`. [F] The four other TAs are identical to both SDM845 siblings and to the SDM636 `Xperia_10_Plus`, while `tzsuntory` differs from their `a812518f`/`6a4c9aa1`. [F] So within its cohort the TZ build differs at one applet and boot at one image — #1922's "TZ tracks build, boot tracks SoC" contrast at the device level. [I] Mechanism [OPEN].

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
def m(d): return {x['filename']:x['md5_db'] for x in r if x['device']==d}
x=m('Xperia_XA2_Plus')
for b in ['Xperia_XA2','Xperia_XA2_Ultra','Xperia_10_Plus']:
    y=m(b); c=set(x)&set(y); diff=sorted(f for f in c if x[f]!=y[f])
    print(b,len(x),len(y),len(c),len(c)-len(diff),diff)
"
```

→ `Xperia_XA2 27 27 27 24 ['bdwlan.bin', 'boot.img', 'tzsuntory.mdt']`, then `Xperia_XA2_Ultra 27 29 27 24 [...]`, then `Xperia_10_Plus 27 29 27 24 [...]`

## 4. Three families, three hidden-content behaviours

On this one 27-row device: `tz` **1 row** holds 1 named TA but 5 TZ-named files exist (four filed `other`, with full split sets in the manifest); `gpu` **9 rows** hold the modal 9-file a5xx set shared with four other devices (#1982); `boot` **1 row** is doubly corpus-unique (#1988). [F] A family-count-only summary would read "1 TZ, 1 boot, 9 GPU" and hide all three structures. [I]

## 5. Honest negatives

1. **No payload fetched or parsed.** All hashes are DB column values; `isa_identified` and `sha256_if_listed` empty **1/1** and **27/27**. [N]
2. **No ELF/MDT decode, ISA measurement or interface fact.** `ELF64` is the DB column; no hash-segment parse, no disassembly. [N]
3. **No TA role assignment.** `suntory` is a filename, not a proven applet identity; prior art's payload-backed TAs are on other devices. [N]
4. **The manifest may not match the extracted build**, and the incomplete `TheMuppets` vendor.mk is reported as a negative, not as evidence of absence. [OPEN]
5. **Why `tzsuntory` alone differs in class C is unresolved** — build vintage, signing and per-device configuration all fit; untested. [OPEN]
6. **Web search unavailable** through the original tool (HTTP 402); SearXNG + first-party fetches used. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 "1 `tz` row" hides three different things

`Xperia_10_Plus` (5 TZ-named files), `Xperia_XA2` (5) and this device (5, but class C) all show one `tz` row; `Xperia_1_II` has 6 and `Xperia_5_II` 6, while `Xperia_5_III` has 3 (#1922/#1940/#1958/#1964). The count is a filing boundary, not a TZ-content measure. Worth stating once where #1778's trap is documented.

### 6.2 Class C belongs on the device index

This device is the only class-C holder of the 5-TA set. A generic "a5xx Sony twin" line would erase the one-applet difference and the boot difference (#1988) at once; both deserve a family-scoped qualifier.
