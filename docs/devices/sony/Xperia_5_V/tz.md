# sony Xperia_5_V — `tz` family status (0 rows)

Analysis date: 2026-11-29. Analyst: OC-3 (issue [#1976](https://github.com/adineo-cmd/open-device/issues/1976)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `d9e8760`), the device inventory, and the exact external manifests cited below. No payload fetched; all hashes are DB column values. Earlier `websearch` HTTP 402; SearXNG was used for the Gate 0 sweep.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `tz` is ABSENT from the matrix — 0 rows, 0 `tz*` filenames in any family.** This note proves the negative is **consistent with extract/vendor-blob coverage**, not with a claim that the hardware lacks a secure world: `sony/pdx237/vendor/firmware` enumerates 16 rows including TEE-style `.mdt` containers, and the public `pdx237` blob manifest lists 78 firmware entries with no TZ chain, while the older `pdx215` manifest lists 38 `tz*` names. The device's twin `Xperia_1_V` has the identical 69-row shape and the same negative. Whether the absence reflects extraction scope, a vendor-blob-packaging choice or a true platform difference is **[OPEN]**.

## Prior art — cited, not re-derived

- **`Xperia_5_II/tz.md` (#1958, mine)** §2/§4 — the three-class `tz` family partition (Qualcomm chain 63 devices / 4,232 rows / 99.25 %; Pixel `gsa` 16 / 24; Sony standalone MDT 8 / 8), the `tzhdcp.mdt` 8-row / 3-md5 / 3-size split, and the 36-device zero-`tz` count that names this device. All are prior art; I re-run only the checks needed to anchor this device's negative.
- **`Xperia_1_II/tz.md` (#1940)**, **`Xperia_10_Plus/tz.md` (#1922)**, **`Xperia_10/tz.md` (#1904)** — the Sony 6-TA / 5-TA sets and the `tzhdcp` size classes. **`Poco_12C/tz.md` (#1778)** §4/§10 — the SM6375 zero-`tz` contrast and the `tz*` substring trap.
- **`Xperia_1_V/gpu.md` (#1946, mine)** — the twin's GPU set, 3/4 md5 identity with this device, and the public-spec flag that both `*_V` devices are SM8550-AB while the DB says SM6375. I quote the DB cell and cite the flag; I did not check a spec sheet.
- **`Xperia_5_V/other.md` (#1975, OC-1)** — 14 `other` rows, including `CAMERA_ICP.mdt` and `evass.mdt` TEE-style containers, and the 7/14 exact-triple twin result.
- **`research/fleet/other-fingerprint.md:152`**, **`research/qualcomm/docs/trustzone-census.md:80-115`** — the `fpctzapp` guard and payload-backed TA identities; no `.mdt` here is assigned a TZ role.

### External manifests (fetched 2026-11-29, exact refs)

- `https://raw.githubusercontent.com/LineageOS/android_device_sony_pdx237/lineage-22.2/proprietary-files.txt` — **629 lines, 78 `vendor/firmware/` entries, 0 `tzhdcp`, 0 `tzsecuredata`, 0 `tz.img`**.
- `https://github.com/XperiaLabs/device_sony_pdx215-clo/blob/477a64311fe78bccd203db22b9cc241cc304c650/proprietary-files.txt` (via `gh api …/contents?ref=…`) — **2,867 lines, 227 firmware entries, 38 names starting with `tz`, 9 `tzhdcp.*` (`.b00`–`.b07` + `.mdt`) and 9 `tzsecuredata.*`**.
- `TheMuppets/proprietary_vendor_sony_pdx237` tree @ `lineage-24.0` — no path containing `tz` (queried via `gh api repos/…/git/trees/lineage-24.0?recursive=1`).

## 1. Device identity and the exact negative

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `pdx237` | inventory + matrix [F] |
| `soc` / `soc_source` (DB) | **Qualcomm SM6375 Snapdragon 695** / `builds.csv` | inventory [F] |
| public-spec flag | actually **SM8550-AB** per `Xperia_1_V/gpu.md` (#1946) / `Mi_13/adsp.md:19,232` | cited prior art |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **69 rows / 470,583,279 B** | matrix [F] |
| families | `adsp` 45 · `other` 14 · `boot` 5 · `gpu` 4 · `wifi` 1 · **`tz` 0** | matrix [F] |
| `tz*` filenames in any family | **0** | matrix [F] |
| `isa_identified` / `sha256_if_listed` | empty **69/69** | matrix [F] |
| `interface_documented=y` | **0/69** | matrix [F] |

The five `db_path` values are `sony/pdx237/radio` 5, `sony/pdx237/vendor/etc/wifi` 1, `sony/pdx237/vendor/firmware` **16**, `sony/pdx237/vendor/gpu/kbc` 2, `sony/pdx237/vendor/lib/rfsa/adsp` 45. [F] The directory where Sony's TZ chain lives on `Xperia_1_II`/`Xperia_5_II` (`*/vendor/firmware`) is populated here; it is not an empty partition. **[N] [F]** There is no row to describe: no container layout, ISA proof or interface fact exists for this family on this device.

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
a=[x for x in r if x['device']=='Xperia_5_V']
print(len(r),len(a),sum(int(x['size_bytes']) for x in a))
print(dict(collections.Counter(x['blob_family'] for x in a)))
print(len([x for x in a if x['blob_family']=='tz']),len([x for x in a if x['filename'].startswith('tz')]))
print(dict(collections.Counter(x['db_path'] for x in a)))
print(sum(1 for x in a if x['isa_identified']),sum(1 for x in a if x['sha256_if_listed']),sum(1 for x in a if x['interface_documented']=='y'))
"
```

→ `33917 69 470583279`, then `{'adsp': 45, 'other': 14, 'boot': 5, 'gpu': 4, 'wifi': 1}`, then `0 0`, then `{'sony/pdx237/radio': 5, 'sony/pdx237/vendor/etc/wifi': 1, 'sony/pdx237/vendor/firmware': 16, 'sony/pdx237/vendor/gpu/kbc': 2, 'sony/pdx237/vendor/lib/rfsa/adsp': 45}`, then `0 0 0`

## 2. The negative is not explained by row count

Across the **36 matrix devices with zero `tz` family**, **15 have ≥60 rows**; six have exactly **69 rows** (`Galaxy_Note_10_5G`, `Galaxy_S10`, `Galaxy_S10_Plus`, `Galaxy_S10e`, `Xperia_1_V`, `Xperia_5_V`) and `OnePlus_12R` reaches **187** rows with `tz` 0. Conversely the smallest `tz`-holding devices have **26 rows** — `Xperia_1_II` and `Xperia_5_II`, each with exactly 1 `tz` row. [F] A 26-row extract can contain `tzhdcp.mdt`; a 187-row extract can contain none. Row count is therefore **not** a sufficient explanation for this device's negative. [I]

The full zero-`tz` list contains **36 devices** and **none** carries a `tz*` filename in another family — the absence is internally consistent with #1778 §10's trap. [F]

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
fam=collections.defaultdict(collections.Counter)
for x in r: fam[x['device']][x['blob_family']]+=1
notz=[d for d in fam if fam[d]['tz']==0]
print(len(notz),sum(1 for d in notz if sum(fam[d].values())>=60))
print(sorted((sum(fam[d].values()),d) for d in notz)[-5:])
print(sorted((sum(fam[d].values()),d,fam[d]['tz']) for d in fam if fam[d]['tz']>0)[:4])
print(len([d for d in notz if any(x['filename'].startswith('tz') for x in r if x['device']==d)]))
"
```

→ `36 15`, then `[(82, 'Galaxy_A21S'), (89, 'Redmi_10S'), (106, 'OnePlus_8T'), (106, 'OnePlus_9R'), (187, 'OnePlus_12R')]`, then `[(26, 'Xperia_1_II', 1), (26, 'Xperia_5_II', 1), (27, 'Xperia_XA2', 1), (27, 'Xperia_XA2_Plus', 1)]`, then `0`

## 3. The populated `vendor/firmware` directory contains TEE containers, not TZ TAs

On this device the 16 `vendor/firmware` rows are `CAMERA_ICP.mdt` (5,484 B), `evass.mdt` (5,404 B), **10** Cirrus audio files (four `cs35l45` calibration/protection blobs plus six `cs40l20`/`cs40l25a` blobs), three GPU files (`a740_sqe.fw`, `a740_zap.mdt`, `gmu_gen70200.bin`), and `touch_module_id_0x02.img` (#1975). The two `.mdt` files are TEE-style containers filed `other`, not TZ TAs; no payload-backed role is claimed. [F; #1975]

For contrast, `Xperia_1_II` and `Xperia_5_II` enumerate **21** rows in their `vendor/firmware`, including `tzhdcp.mdt` plus `tzsecuredata`, `tzsuntory`, `tztpm`, `tzwidevine` and `tzwvcpybuf` (#1940/#1958). So the same directory class is enumerated on all three boards; the TZ chain is present on the two older ones and absent here. [F]

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
for d in ('Xperia_5_V','Xperia_1_II','Xperia_5_II'):
    fw=[x for x in r if x['device']==d and 'vendor/firmware' in x['db_path']]
    tzs=[x['filename'] for x in fw if x['filename'].startswith('tz')]
    print(d,len(fw),len(tzs),sorted(tzs))
"
```

→ `Xperia_5_V 16 0 []`, then `Xperia_1_II 21 6 ['tzhdcp.mdt', 'tzsecuredata.mdt', 'tzsuntory.mdt', 'tztpm.mdt', 'tzwidevine.mdt', 'tzwvcpybuf.mdt']`, then `Xperia_5_II 21 6 ['tzhdcp.mdt', 'tzsecuredata.mdt', 'tzsuntory.mdt', 'tztpm.mdt', 'tzwidevine.mdt', 'tzwvcpybuf.mdt']`

## 4. External manifest: pdx237 vs pdx215

The public LineageOS blob manifest for this board has **629 lines** and **78 `vendor/firmware/` entries**, but **0 `tzhdcp`, 0 `tzsecuredata`, 0 `tz.img`** — the exact names that fill the Sony `tz` family on older boards. Its firmware entries cover camera, GPU (7 `a740*` names), audio, haptics and VPU, but no TZ trustlet chain. The `XperiaLabs/device_sony_pdx215-clo` manifest at the cited SHA has **2,867 lines / 227 firmware entries / 38 `tz*` names**, including the 9-part `tzhdcp` chain and 9 `tzsecuredata.*`. [F; external manifests] `TheMuppets/proprietary_vendor_sony_pdx237` @ `lineage-24.0` likewise has no `tz` path. [F]

Together with §1–§3 this makes the matrix negative **consistent with a vendor-blob-coverage gap at the manifest level**: the older Sony board's vendor set contains the TZ chain; this board's public vendor set does not, and the extract mirrors that. [I] I do **not** conclude that pdx237 hardware has no secure world — TrustZone is an SoC feature independent of which blobs a vendor ships — nor that the manifest is exhaustive or from the same build as this extract. [OPEN]

```bash
curl -fsSL -m 20 'https://raw.githubusercontent.com/LineageOS/android_device_sony_pdx237/lineage-22.2/proprietary-files.txt' -o /tmp/pdx237.txt
python3 -I -c "
ls=open('/tmp/pdx237.txt').read().splitlines()
print(len(ls),sum(1 for x in ls if x.startswith('vendor/firmware/')),sum(1 for x in ls if 'tzhdcp' in x),sum(1 for x in ls if 'tzsecuredata' in x),sum(1 for x in ls if 'tz.img' in x))
"
```

→ `629 78 0 0 0`

```bash
gh api repos/XperiaLabs/device_sony_pdx215-clo/contents/proprietary-files.txt?ref=477a64311fe78bccd203db22b9cc241cc304c650 --jq .content | base64 -d > /tmp/pdx215.txt
python3 -I -c "
ls=open('/tmp/pdx215.txt').read().splitlines()
fw=[x.split('/')[-1] for x in ls if x.startswith('vendor/firmware/')]
print(len(ls),len(fw),sum(1 for n in fw if n.startswith('tzhdcp')),sum(1 for n in fw if n.startswith('tzsecuredata')),sum(1 for n in fw if n.startswith('tz')))
"
```

→ `2867 227 9 9 38`

## 5. Twin control: the negative repeats on `Xperia_1_V`

`Xperia_1_V` has the **same 69 rows, same five families and the same five paths**, and likewise **0 `tz` rows / 0 `tz*` filenames**. Both twins enumerate 16 `vendor/firmware` rows; they share 13/14 `other` filenames but only 7/14 exact triples (#1975), and 3/4 GPU md5s (#1946). [F] The negative is a property of the `*_V` pair in this corpus, not a one-off capture failure on this device.

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
for d in ('Xperia_1_V','Xperia_5_V'):
    a=[x for x in r if x['device']==d]
    print(d,len(a),dict(collections.Counter(x['blob_family'] for x in a)),len([x for x in a if x['filename'].startswith('tz')]))
"
```

→ `Xperia_1_V 69 {'boot': 5, 'wifi': 1, 'other': 14, 'gpu': 4, 'adsp': 45} 0`, then `Xperia_5_V 69 {'boot': 5, 'wifi': 1, 'other': 14, 'gpu': 4, 'adsp': 45} 0`

## 6. Honest negatives

1. **No row exists for this family.** There is no container layout, hash-segment map, ISA measurement or interface fact to report. [N] [F]
2. **No payload fetched or parsed** anywhere in this note; all md5s cited from other notes are prior-art DB values. [N]
3. **The absence is not proven structural.** 69 rows, a populated `vendor/firmware` directory and a public manifest with no TZ chain are consistent with a vendor-blob/extract gap; they do not prove the SoC has no secure world. [OPEN]
4. **Manifest branch may not match the extracted build**, and neither manifest is claimed exhaustive. [OPEN]
5. **The SoC cell is contradictory** — DB says SM6375, public-spec prior art says SM8550-AB (#1946, `Mi_13/adsp.md:19,232`). I cite the flag and do not resolve it. [OPEN]
6. **No TA role is assigned** to `CAMERA_ICP.mdt` or `evass.mdt`; `.mdt` is a container suffix, not proof of a TZ trustlet. [N]
7. **No web search was available** through the original tool (HTTP 402); SearXNG and direct first-party fetches were used instead. [N]

## 7. Corrections for the lead (Rule 1 — not applied)

### 7.1 Zero-`tz` is not a small-extract signature

36 devices have zero `tz` rows; 15 have ≥60 rows and one (`OnePlus_12R`) has 187, while `tz`-holding Sony devices have as few as 26 rows. Any family-coverage statistic that treats zero rows as "shallow extract" is wrong for this device. A one-line qualifier in the `tz` family index would prevent the misreading.

### 7.2 The `*_V` SoC cell is wrong for TZ as well as GPU

`Xperia_1_V` and `Xperia_5_V` carry SM6375 in the DB but are SM8550-AB per prior-art public-spec flags; the GPU generation (`a740`) and the ADSP bm3 share set corroborate the latter. This matters for any "SM6375 Xperias have no TZ" statistic: the two devices driving it are not SM6375 in reality.
