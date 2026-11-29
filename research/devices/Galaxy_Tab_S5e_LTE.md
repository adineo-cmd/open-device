# Device census — Samsung Galaxy Tab S5e LTE (`Galaxy_Tab_S5e_LTE`, `gts4lv`, SM-T725/T725C/T725N/T727)

Issue adineo-cmd/open-device#506. Claimed `CLAIM OC-3 100milionseek-3 2026-11-29T09:21:36Z`.
Work date: 2026-11-29. Gate 0 verdict: **DELTA**.

Deliverables: this note plus `data/fleet/Galaxy_Tab_S5e_LTE-census.csv` (sha256
`b35132340ffa8685fb332e71cdb7d2b35bc909d98ae7422e1ff4d1d3c552390c`, 81 rows).

Evidence classes: `[F]` fact verified by cited command output or byte content;
`[I]` inference from two or more `[F]` items; `[H]` hypothesis; `[N]` honest
negative; `[OPEN]` unresolved. Every number is from commands in this session.
No proprietary payload is committed — the CSV carries sizes, SHA-256 values,
≤16-byte provenance samples, git blob IDs and public source refs only.

## Prior art — cited, not re-derived

- `research/devices/Galaxy_Tab_S5e_Wifi.md` (#507, OC-4) and its 33-row CSV —
  sibling Wi-Fi device (`gts4lvwifi`, count 16, SM-T720/T720N). Used only as
  method/template; its counts are not reused.
- `Galaxy_TabA_8.0.md` and `M5_Tablet.md` — other census templates.
- `LineageOS/android_device_samsung_gts4lv/proprietary-files.txt@lineage-22.2`
  (manifest) and `TheMuppets/proprietary_vendor_samsung_gts4lv@lineage-22.2`
  (vendor tree), fetched 2026-11-29. These are public inputs, not prior censuses.
- `LineageOS/lineage_wiki/_data/devices/gts4lv.yml` — public device metadata;
  `gts4lvwifi.yml` — sibling metadata. Cited for device identity only.

## 1. Database facts and the exact gap

| fact | value | source |
|---|---|---|
| vendor / model / codename | `samsung` / `Galaxy_Tab_S5e_LTE` / `gts4lv` | inventory [F] |
| `soc` / `soc_source` | blank / blank (inventory); external wiki: `Qualcomm SDM670 Snapdragon 670` | inventory [F]; wiki [F external] |
| `released_year` | blank (inventory); wiki: `2019` | inventory [F]; wiki [F external] |
| `in_devices_sql` / `in_builds_csv` / `extract_status_22.2` | `y` / `y` / `fails` | inventory [F] |
| `in_count_csv` / `count_csv_total` | `y` / `25` | inventory [F] |
| `in_sizes_csv` / `sizes_rows` / `sizes_bytes` | `n` / blank / blank | inventory [F] |
| `in_devices_csv_bloblists` | `n` | inventory [F] |
| `priority` | `P3` | inventory [F] |
| coverage matrix rows matching `S5e` or `gts4lv` | **0** | matrix [F] |
| `site/data/device-types.csv` | `Galaxy_Tab_S5e_LTE,tablet,mobile,"gts4lv, Samsung Galaxy Tab S5e LTE"` | repo [F] |

```bash
python3 -I -c '
import csv
inv=list(csv.DictReader(open("upstream-contribution/blob-database/device-inventory.csv",newline="")))
r=list(csv.DictReader(open("upstream-contribution/blob-database/coverage-matrix.csv",newline="")))
print([x for x in inv if x["model"]=="Galaxy_Tab_S5e_LTE"])
print(sum(1 for x in r if "S5e" in x["device"] or "gts4lv" in x["db_path"]))
'
grep -n '^Galaxy_Tab_S5e_LTE,' site/data/device-types.csv
```
→ one inventory row with `count_csv_total=25` and `extract_status_22.2=fails`; then `0`; then the device-types line above. [F]

## 2. Public manifests and pinned tree

`LineageOS/android_device_samsung_gts4lv/proprietary-files.txt@lineage-22.2` has **98 lines** and **77 non-comment entries**; header says package **`T725XXS3DWA1`**. The vendor ref `lineage-22.2` resolves to commit **`18030d863e7fe8b074c4d0755f2556dd944a68ab`**. Its recursive tree has **81 blobs**: **77** under `proprietary/` totaling **38,704,205 B**, plus **4** root build files totaling **27,680 B** (`Android.bp` 20,002 B, `Android.mk` 80 B, `BoardConfigVendor.mk` 50 B, `gts4lv-vendor.mk` 7,548 B). Whole tree: **81 blobs / 38,731,885 B**. [F; external]

```bash
gh api repos/LineageOS/android_device_samsung_gts4lv/contents/proprietary-files.txt?ref=lineage-22.2 --jq .content | base64 -d > /tmp/gts4lv-proprietary-files.txt
wc -l /tmp/gts4lv-proprietary-files.txt
python3 -I -c 'print(sum(1 for x in open("/tmp/gts4lv-proprietary-files.txt") if x.strip() and not x.startswith("#")))'
gh api repos/TheMuppets/proprietary_vendor_samsung_gts4lv/git/ref/heads/lineage-22.2 --jq .object.sha
gh api 'repos/TheMuppets/proprietary_vendor_samsung_gts4lv/git/trees/18030d863e7fe8b074c4d0755f2556dd944a68ab?recursive=1' --jq '.tree[]|select(.type=="blob")|[.path,.size,.sha]|@tsv' > /tmp/gts4lv-tree.tsv
python3 -I -c '
r=[x.split("\t") for x in open("/tmp/gts4lv-tree.tsv").read().splitlines()]
print(len(r),sum(int(x[1]) for x in r))
print(sum(1 for x in r if x[0].startswith("proprietary/")),sum(int(x[1]) for x in r if x[0].startswith("proprietary/")))
print(sum(1 for x in r if not x[0].startswith("proprietary/")),sum(int(x[1]) for x in r if not x[0].startswith("proprietary/")))
'
```
→ `98`, `77`, the commit SHA above, then `81 38731885`, then `77 38704205`, then `4 27680`. [F]

## 3. Alias trap and byte verification

A naive literal comparison of the 77 manifest entries to the 77 tree payload paths reports **7 missing**; all 7 are `vendor/firmware/wlanmdsp.mbn:<target>` entries with a pinned SHA-1. After expanding both sides of the colon, all **77** manifest payloads map one-to-one to the **77** tree payloads, with **0** tree payloads unmatched. [F]

```bash
python3 -I -c '
m=[x.strip() for x in open("/tmp/gts4lv-proprietary-files.txt") if x.strip() and not x.startswith("#")]
t=set(x.split("\t")[0][len("proprietary/"):] for x in open("/tmp/gts4lv-tree.tsv") if x.startswith("proprietary/"))
print(len(m),len(set(m)),len(t))
print("naive missing",sorted(set(m)-t))
n=set()
for x in m:
 n.add(x.split(":")[0])
 if ":" in x:
  for a in x.split(":")[1].split("|"): n.add(a.split("|")[0])
print("alias missing",sorted(n-t),"unmatched tree",sorted(t-n))
'
```
→ `77 77 77`, then the 7 `wlanmdsp.mbn` alias lines, then `alias missing [] unmatched tree []`. [F]

All **81** pinned raw blobs were fetched locally and verified: **81/81** byte-size and `git hash-object` SHA-1 match, **0** mismatches. Six of the seven pinned SHA-1 hashes in the alias lines were re-computed from bytes and matched the manifest (`SM-T725C`, `SM-T725N`, `SM-T727`, `SM-T727R4`, `SM-T727U`, `SM-T727V`); the unpinned `SM-T725` line has no manifest SHA-1 to check. [F]

```bash
python3 -I /tmp/fetch-gts4lv.py
python3 -I -c '
import os,hashlib
r=[x.split("\t") for x in open("/tmp/gts4lv-tree.tsv").read().splitlines()]
def gb(b):
 h=hashlib.sha1(); h.update(b"blob %d\0"%len(b)); h.update(b); return h.hexdigest()
print(sum(1 for p,s,g in r if os.path.exists("/tmp/gts4lv-blobs/"+p.replace("/","__")) and len(open("/tmp/gts4lv-blobs/"+p.replace("/","__"),"rb").read())==int(s) and gb(open("/tmp/gts4lv-blobs/"+p.replace("/","__"),"rb").read())==g))
'
```
→ `ok 21 skip 60 fail 0 total 81` on the resumed run; then `81`. [F]

## 4. Census contents and family/magic probes

CSV: 81 data rows, header `device,vendor,soc,family,file,bytes,sha256,public_status,notes`; total **38,731,885 B**; **81 distinct git blob IDs** but **72 distinct SHA-256 values** (duplicates are real: `Android.mk` and several `.so`/`.mbn` payloads repeat). Family rule is path-token based: `other` 20, `binary` 4, `audio` 24, `wifi` 9, `firmware` 2, `library` 22. Magic probe: `text` 29, `ELF` 33, `binary` 19. [F]

```bash
sha256sum data/fleet/Galaxy_Tab_S5e_LTE-census.csv
python3 -I -c '
import csv,collections
r=list(csv.DictReader(open("data/fleet/Galaxy_Tab_S5e_LTE-census.csv",newline="")))
print(len(r),sum(int(x["bytes"]) for x in r))
print(dict(collections.Counter(x["family"] for x in r)))
print(dict(collections.Counter(x["notes"].split("magic=")[1].split(";")[0] for x in r)))
print(len(set(x["sha256"] for x in r)))
'
```
→ `b35132340ffa8685fb332e71cdb7d2b35bc909d98ae7422e1ff4d1d3c552390c  data/fleet/Galaxy_Tab_S5e_LTE-census.csv`; then `81 38731885`, the family/magic counters above, then `72`. [F]

The 9 `wifi` rows are 2 `bdwlan.bin*` files (19,152 B each, non-ELF) and 7 `wlanmdsp_*.mbn` files (3,506,992 B each, ELF). The nine distinct SHA-256 prefixes are `88f40b11bb2f`, `899e0b7b7873` (the two `bdwlan` files) and `274be2f44f5d`, `2a0c214d40ed`, `8ada439e4218`, `c408b7dd0f9d`, `7c1f736f35b7`, `79af20958469`, `4563e12d0548` (the seven `wlanmdsp` files); these are **distinct per-file builds**, not duplicate downloads of one blob. [F]

## 5. Count reconciliation and honest negatives

Inventory `count.csv` says **25 blobs**; the public vendor tree has **77 payload blobs** (81 including root build files) and the Wi-Fi sibling census has **33 rows**. These are three different namespaces: a historical count row, a public LineageOS 22.2 vendor tree, and a different device's census. I do **not** treat 25 as a downloadable file list, nor do I reuse the Wi-Fi 33 rows or 16 count. [F] [I]

1. **No coverage matrix row exists** for this device; the CSV is a public-tree census, not a matrix repair. [N] [F]
2. **No proprietary payload is committed**; only sizes, hashes, ≤16-byte samples, git blob IDs, family and source refs are in the CSV. [N]
3. **The manifest package header `T725XXS3DWA1` is not proven** to be the same build as the `count.csv` row or the wiki firmware page; no build-ID cross-check. [OPEN]
4. **`soc=Qualcomm SDM670 Snapdragon 670` is external wiki metadata**, not an inventory column value; the inventory `soc`/`soc_source` are blank. [N]
5. **Family labels are path-token heuristics**, not interface documentation; ELF magic does not prove ISA or loader behavior. [N]
6. **Original websearch tool returned HTTP 402**; SearXNG and direct first-party fetches used. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 Do not read `count.csv_total=25` as "the device has 25 blobs"

It is a historical count row. The pinned public tree has 77 payload blobs; the matrix has 0 rows; the CSV has 81 rows including root build files. Fleet summaries must name which namespace they mean.

### 6.2 Expand manifest aliases before comparing to trees

The seven `wlanmdsp.mbn` alias lines produce a false "7 missing" if compared literally. Report both the naive mismatch and the post-expansion one-to-one mapping; six aliases also have pinned SHA-1 hashes that can be checked from bytes.

### 6.3 Keep LTE and Wi-Fi siblings separate

`gts4lv` and `gts4lvwifi` are different codenames, different model sets (SM-T725* vs SM-T720*) and different counts (25 vs 16). A shared wiki image and SoC do not justify reusing one census for the other.
