# Device census — NVIDIA Jetson_TV (`Jetson_TV`, `porg`, Jetson Nano [Android TV])

Issue adineo-cmd/open-device#512. Claimed `CLAIM OC-3 100milionseek-3 2026-11-29T18:48:01Z`.
Work date: 2026-11-29/30. Gate 0 verdict: **DELTA**.

Deliverables: this note plus `data/fleet/Jetson_TV-census.csv` (sha256
`bb6916cab3c9c86b63d219c8be10c12822ba472ff578ec35a2b3f5bc8ec771e5`, 63 rows).

Evidence classes: `[F]` fact verified by cited command output or byte content;
`[I]` inference from two or more `[F]` items; `[N]` honest negative; `[OPEN]`
unresolved. Every number is from commands in this session. No proprietary
payload is committed — the CSV carries sizes, SHA-256 values, ≤16-byte
samples, git blob IDs and public source refs only.

## Prior art — cited, not re-derived

- `research/devices/Galaxy_Tab_S5e_LTE.md`, `Galaxy_Tab_S5e_Wifi.md`,
  `Galaxy_TabA_8.0.md`, `M5_Tablet.md` — census method templates only.
- `LineageOS/android_device_nvidia_porg@lineage-24.0` (device tree,
  `extract-files.sh`, `lineage.dependencies`) and
  `LineageOS/android_device_nvidia_foster@lineage-24.0` (`extract/sources.txt`).
- `TheMuppets/proprietary_vendor_nvidia_t210@lineage-22.2` — shared T210 vendor
  tree; this is the census source, cited as prior art and fetched for facts.
- LineageOS wiki YAML `_data/devices/porg_variant1.yml`, `porg_variant2.yml`,
  `porg_tab_variant1.yml` — hardware identity, cited only.

## 1. Database facts and hardware identity

| fact | value | source |
|---|---|---|
| vendor / model / codename | `nvidia` / `Jetson_TV` / `porg` | inventory [F] |
| `soc` / `soc_source` | blank / blank (inventory); wiki: `NVIDIA Tegra X1 (T210)` | inventory [F]; wiki [F external] |
| `released_year` | blank (inventory); wiki: `2019-03-18` | inventory [F]; wiki [F external] |
| `in_devices_sql` / `in_builds_csv` / `extract_status_22.2` | `y` / `y` / `fails` | inventory [F] |
| `in_count_csv` / `count_csv_total` | `y` / **35** | inventory [F] |
| `in_sizes_csv` / `in_devices_csv_bloblists` | `n` / `n` | inventory [F] |
| matrix rows matching `porg` or `jetson` | **0** | matrix [F] |
| `site/data/device-types.csv:55` | `Jetson_TV,devkit,atv,"porg, NVIDIA Jetson devkit"` | repo [F] |
| wiki `porg_variant1.yml` | `name: Jetson Nano [Android TV]`, `type: Devkit`, `codename: porg`, `flash_codename: p3450`, `gpu: NVIDIA GM20B (Maxwell)`, `versions: [17.1, 18.1, 20, 21, 22.1, 22.2]` | wiki [F external] |

```bash
python3 -I -c '
import csv
i=list(csv.DictReader(open("upstream-contribution/blob-database/device-inventory.csv",newline="")))
r=list(csv.DictReader(open("upstream-contribution/blob-database/coverage-matrix.csv",newline="")))
print([x for x in i if x["model"]=="Jetson_TV"])
print(sum(1 for x in r if "porg" in str(x).lower() or "jetson" in str(x).lower()))
'
grep -n '^Jetson_TV,' site/data/device-types.csv
```
→ one inventory row with `count_csv_total=35` and `extract_status_22.2=fails`; then `0`; then line 55 above. [F]

**Finding:** `type=devkit` is supported by the wiki's `type: Devkit` for the same `porg` codename and the `p3450` devkit flash codename in the device tree. `atv` is supported as the image label by `name: Jetson Nano [Android TV]`; the wiki `network: None` is consistent with a devkit image rather than a phone radio. [I] The inventory `soc` is blank; the external wiki supplies `NVIDIA Tegra X1 (T210)` and the device tree supplies `TEGRAFLASH_PATH := $(BUILD_TOP)/vendor/nvidia/t210/r32/tegraflash`. [F external]

## 2. Manifest chain and the shared vendor tree

`LineageOS/android_device_nvidia_porg@lineage-24.0` has **28** tree entries and **no `proprietary-files.txt`**. Its `extract-files.sh` delegates to `../tegra-common/extract/extract-files.sh`, and `lineage.dependencies` points to `android_device_nvidia_foster`. [F external] `LineageOS/android_device_nvidia_foster@lineage-24.0` has **119** entries; `extract/sources.txt` has **5** source lines: `nv-tegra-t210`, `blob-foster_e`, `blob-darcy`, `blob-jetson_cv`, `l4t-t210-ovl`. [F external]

There is **no** `proprietary_vendor_nvidia_porg` repository. The shared vendor tree `TheMuppets/proprietary_vendor_nvidia_t210@lineage-22.2` resolves to commit **`842e929ec5afea2a41db3a21b1874129699f8a65`** and contains **63 blobs / 18,351,451 B**. [F external]

```bash
gh api repos/LineageOS/android_device_nvidia_porg/git/trees/lineage-24.0?recursive=1 --jq '.tree|length'
gh api repos/LineageOS/android_device_nvidia_porg/contents/extract-files.sh?ref=lineage-24.0 --jq .content | base64 -d | tail -2
gh api repos/LineageOS/android_device_nvidia_foster/contents/extract/sources.txt?ref=lineage-24.0 --jq .content | base64 -d | wc -l
gh api repos/TheMuppets/proprietary_vendor_nvidia_t210/git/ref/heads/lineage-22.2 --jq .object.sha
gh api 'repos/TheMuppets/proprietary_vendor_nvidia_t210/git/trees/842e929ec5afea2a41db3a21b1874129699f8a65?recursive=1' --jq '.tree[]|select(.type=="blob")|[.path,.size,.sha]|@tsv' > tree.tsv
python3 -I -c 'r=[x.split("\t") for x in open("tree.tsv").read().splitlines()]; print(len(r),sum(int(x[1]) for x in r))'
```
→ `28`; then `exec ${BASH_SOURCE%/*}/../tegra-common/extract/extract-files.sh "$@"`; then `5`; then the commit SHA; then `63 18351451`. [F]

## 3. Byte verification

All **63** pinned raw blobs were fetched and verified: **63/63** byte-size and `git hash-object` SHA-1 match, **0** mismatches. [F]

```bash
python3 -I /tmp/opencode/wt512/.scratch512/fetch.py
python3 -I -c '
import os,hashlib
r=[x.split("\t") for x in open("/tmp/opencode/wt512/.scratch512/tree.tsv").read().splitlines()]
def gb(b):
 h=hashlib.sha1(); h.update(b"blob %d\0"%len(b)); h.update(b); return h.hexdigest()
print(sum(1 for p,s,g in r if len(open("/tmp/opencode/wt512/.scratch512/blobs/"+p.replace("/","__"),"rb").read())==int(s) and gb(open("/tmp/opencode/wt512/.scratch512/blobs/"+p.replace("/","__"),"rb").read())==g))
'
```
→ `Counter({'ok': 63})`; then `63`. [F]

## 4. Census contents and family/magic probes

CSV: **63** data rows, header `device,vendor,soc,family,file,bytes,sha256,public_status,notes`; total **18,351,451 B**; **61 distinct SHA-256 values** (two genuine duplicates: `sc7entry-firmware.bin` and `warmboot.bin` each appear in `r32` and `r32.6.1` with identical bytes). Path-token family counters: `bootloader` 16, `codec` 9, `flash_tool` 12, `gpu` 12, `video` 12, `usb` 2. Byte counters: `bootloader` 2,196,188 B, `codec` 6,235,380 B, `flash_tool` 8,540,821 B, `gpu` 236,790 B, `video` 893,440 B, `usb` 248,832 B. Magic probe: `binary` 40, `text` 7, `ELF` 16. [F]

```bash
sha256sum data/fleet/Jetson_TV-census.csv
python3 -I -c '
import csv,collections
r=list(csv.DictReader(open("data/fleet/Jetson_TV-census.csv",newline="")))
print(len(r),sum(int(x["bytes"]) for x in r))
print(dict(collections.Counter(x["family"] for x in r)))
print(dict(collections.Counter(x["notes"].split("magic=")[1].split(";")[0] for x in r)))
print(len(set(x["sha256"] for x in r)))
'
```
→ `bb6916cab3c9c86b63d219c8be10c12822ba472ff578ec35a2b3f5bc8ec771e5  data/fleet/Jetson_TV-census.csv`; then `63 18351451`; then the family and magic counters above; then `61`. [F]

## 5. Count reconciliation and honest negatives

Inventory `count.csv` says **35 blobs**; the shared public T210 vendor tree has **63 blobs**, and `extract/sources.txt` has **5** source URLs. These are three different namespaces: a historical count row, a public vendor tree snapshot, and source URLs. I do **not** equate 35 with 63 or with 5. [F] [I]

1. **No coverage matrix row exists** for this device; the CSV is a public-tree census, not a matrix repair. [N] [F]
2. **No proprietary payload is committed**; only sizes, hashes, ≤16-byte samples, git blob IDs, family and source refs are in the CSV. [N]
3. **The T210 vendor tree is shared** across Jetson boards and is not proven to equal the exact build behind `count.csv_total=35`; no build-ID cross-check. [OPEN]
4. **The `r32` and `r32.6.1` directories are two L4T generations**; duplicate `sc7entry-firmware.bin` and `warmboot.bin` bytes are reported as duplicates, not hidden. [F]
5. **Family labels are path-token heuristics**, not interface documentation; `magic=binary` does not prove ISA, encryption or loader behavior. The `.encrypt` files listed in `build/tasks/firmware.mk` are build products, not tree blobs; none is in this CSV. [N]
6. **Web tools were unavailable/unstable**; SearXNG and direct first-party fetches used. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 Do not read `count_csv_total=35` as "the device has 35 files"

It is a historical count row. The pinned public tree has 63 blobs from 5 manifest sources; the matrix has 0 rows. Fleet summaries must name the namespace.

### 6.2 Do not assign `soc=porg`

`porg` is the build codename, not the SoC. The wiki says `NVIDIA Tegra X1 (T210)`; the device tree references `vendor/nvidia/t210/r32`. Record SoC as T210 and codename as porg separately.

### 6.3 Do not reuse the Wi-Fi sibling or foster blob counts

`Jetson_Tablet` (`porg_tab`) has its own inventory row and count 35; `foster` is a dependency, not this device. This census names `porg` and the shared T210 tree explicitly.
