# lenovo Z5_Pro_GT — `tz` family status (0 rows; contradicted by public manifests)

Analysis date: 2026-11-29. Analyst: OC-3 (issue [#2012](https://github.com/adineo-cmd/open-device/issues/2012)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `e3153a1`) and the exact external manifests cited below. No payload fetched; all matrix hashes are DB column values. `websearch` HTTP 402; SearXNG and direct first-party fetches used.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `tz` is ABSENT from the matrix — 0 rows / 0 `tz*` filenames — but the absence is a census gap, not a proven hardware property.** Two public trees for the same board name `radio/tz.img`: `LineageOS/android_device_lenovo_heart/proprietary-firmware.txt@2a74b8c` maps `tz.mbn:tz.img`, and `TheMuppets/proprietary_vendor_lenovo_heart/Android.mk@332749b` SHA-1-checks `radio/tz.img` as `66424a08be961cc7d0214b9d761cb1f3df09283d`. [F; external] The 20-row extract simply does not contain that chain; this device remains one of the **36** zero-`tz` matrix devices. [F] No bytes were fetched and the SHA-1 was not compared to a matrix md5. [N]

## Prior art — cited, not re-derived

- **`Xperia_5_V/tz.md` (#1976, mine)** §2-6 — the 36-device zero-`tz` cohort, the ≥60-row subset, the 69-row device's external-manifest contrast and the honest matrix-vs-hardware distinction. The fleet count and method are cited; I re-run only this device's anchors.
- **`Xperia_5_II/tz.md` (#1958, mine)** §2 — the three-class `tz` family partition: Qualcomm chain 63 devices / 4,232 rows / 168 names, identified by `tz.img`; Pixel `gsa` 16 / 24; Sony standalone MDT 8 / 8. The smallest `tz` holders have 26 rows.
- **`Poco_12C/tz.md` (#1778)** §4/§10 — SM6375-labelled zero-`tz` Xperias as an extract-depth contrast, and the two-directional `tz*` substring trap.
- **`Z5_Pro_GT/boot.md` (#2006, mine)** — this device's 20 rows / 327,457,184 B and 6-row boot decomposition; **`Redmi_Note_7_Pro/boot.md`**, **`OnePlus_7T_Pro/boot.md`** — this device's boot classes. Not used as TZ evidence.

### External manifests (fetched 2026-11-29, exact refs)

- `https://raw.githubusercontent.com/LineageOS/android_device_lenovo_heart/2a74b8c0d85ee32f4586b987e838bbac068b7e6e/proprietary-firmware.txt` — **19 lines**, one TZ line: `tz.mbn:tz.img`.
- `https://raw.githubusercontent.com/TheMuppets/proprietary_vendor_lenovo_heart/332749b4626fbd67dd64b85f97a001c70e1b71ed/Android.mk` — **27 lines**, one TZ line: `$(call add-radio-file-sha1-checked,radio/tz.img,66424a08be961cc7d0214b9d761cb1f3df09283d)`.

Located via `gh api search/code` queries `\"tz.img\" \"heart\" -org:adineo-cmd` → 56 hits and `repo:LineageOS/android_device_lenovo_heart tz.img` → 1. [F; external]

## 1. Device identity and the exact negative

| fact | value | source |
|---|---|---|
| vendor / codename | `lenovo` / `heart` | inventory + matrix [F] |
| `soc` / `soc_source` | *(blank)* / *(blank)*, `in_builds_csv=y` | inventory [F] |
| whole device | **20 rows / 327,457,184 B** | matrix [F] |
| families | `boot` 6 · `other` 9 · `gpu` 4 · `modem` 1 · **`tz` 0** | matrix [F] |
| `tz*` filenames in any family | **0** | matrix [F] |
| `isa_identified` / `sha256_if_listed` | empty **20/20** | matrix [F] |
| `interface_documented=y` | **0/20** | matrix [F] |

**[N] [F]** There is no `tz` row to describe — no container layout, ISA fact or interface fact exists for this family on this device. The four distinct `db_path` values are `lenovo/heart/radio` 5, `lenovo/heart/vendor/firmware` 13, `lenovo/heart/vendor/etc` 1 and `lenovo/heart/vendor/etc/hbtp` 1; the TZ path named externally (`radio/tz.img`) has **0 captured rows**. [F]

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
a=[x for x in r if x['device']=='Z5_Pro_GT']
print(len(r),len(a),sum(int(x['size_bytes']) for x in a))
print(dict(collections.Counter(x['blob_family'] for x in a)))
print(len([x for x in a if x['blob_family']=='tz']),len([x for x in a if x['filename'].startswith('tz')]))
print(dict(collections.Counter(x['db_path'] for x in a)))
print(sum(1 for x in a if x['isa_identified']),sum(1 for x in a if x['sha256_if_listed']),sum(1 for x in a if x['interface_documented']=='y'))
"
```
→ `33917 20 327457184`, then `{'boot': 6, 'other': 9, 'gpu': 4, 'modem': 1}`, then `0 0`, then `{'lenovo/heart/radio': 5, 'lenovo/heart/vendor/etc': 1, 'lenovo/heart/vendor/etc/hbtp': 1, 'lenovo/heart/vendor/firmware': 13}`, then `0 0 0`

## 2. Fleet context: this is a known zero-`tz` class, not a unique hole

Across 33,917 rows there are **36 devices with no `tz` family**, and **none** of them carries a `tz*` filename in any other family — the same internal consistency #1976 found. [F] Of those 36, **30 have ≥20 rows** and **15 have ≥60 rows**, so a 20-row extract is not uniquely shallow. [F] The smallest `tz`-holding devices in the matrix are `Xperia_1_II` and `Xperia_5_II` at 26 rows each (#1958). [F]

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
f=collections.defaultdict(collections.Counter)
for x in r: f[x['device']][x['blob_family']]+=1
notz=[d for d in f if f[d]['tz']==0]
print(len(notz),'Z5 in', 'Z5_Pro_GT' in notz)
print(sum(1 for d in notz if sum(f[d].values())>=20),sum(1 for d in notz if sum(f[d].values())>=60))
print(sorted((sum(f[d].values()),d) for d in f if f[d]['tz']>0)[:4])
print(sum(1 for d in notz if any(x['filename'].startswith('tz') for x in r if x['device']==d)))
"
```
→ `36 Z5 in True`, then `30 15`, then `[(26, 'Xperia_1_II'), (26, 'Xperia_5_II'), (27, 'Xperia_XA2'), (27, 'Xperia_XA2_Plus')]`, then `0`

## 3. The public trees name the chain the matrix omits

The external device-tree manifest `proprietary-firmware.txt` has **19 lines**, one of which is `tz.mbn:tz.img` — a mapping from the on-device/vendor source name to the radio partition image name. The vendor-tree `Android.mk` has **27 lines**, one of which SHA-1-checks `radio/tz.img` as `66424a08be961cc7d0214b9d761cb1f3df09283d`. [F; external] These are two independent public sources for the same board/codename, both naming the Qualcomm-chain identifying file from #1958 §2. [I] The matrix has **0 rows** with that filename and **0 rows** in that family; this is a **census gap**, not evidence that the device lacks a trust zone. [I] No bytes fetched, and the SHA-1 cannot be compared to an md5 column without the payload. [N]

```bash
curl -fsSL -m 20 'https://raw.githubusercontent.com/LineageOS/android_device_lenovo_heart/2a74b8c0d85ee32f4586b987e838bbac068b7e6e/proprietary-firmware.txt' -o /tmp/heart-firmware.txt
curl -fsSL -m 20 'https://raw.githubusercontent.com/TheMuppets/proprietary_vendor_lenovo_heart/332749b4626fbd67dd64b85f97a001c70e1b71ed/Android.mk' -o /tmp/heart-android.mk
python3 -I -c "
for p in ('/tmp/heart-firmware.txt','/tmp/heart-android.mk'):
    ls=open(p).read().splitlines()
    print(p,len(ls),[x.strip() for x in ls if 'tz' in x.lower()])
"
```
→ `/tmp/heart-firmware.txt 19 ['tz.mbn:tz.img']`, then `/tmp/heart-android.mk 27 ['$(call add-radio-file-sha1-checked,radio/tz.img,66424a08be961cc7d0214b9d761cb1f3df09283d)']`

## 4. Trap guard and honest negatives

I checked both directions required by #1778 §10 and #1958 §2: `blob_family=tz` rows (**0**) and filename prefix `tz` in **any** family (**0**). This rules out filing displacement as the explanation. [F] The external `tz.img` is the identifying filename of the chain class, so the external hit is specific, not a generic `tz*` substring. [I]

1. **No row exists in this family** — no container layout, ISA fact or interface fact can be reported. [N] [F]
2. **No payload fetched or parsed**; the external SHA-1 is not compared to any matrix md5 and the hash namespaces differ. [N]
3. **Hardware conclusion not supported.** Public manifests show the blob is shipped; the matrix negative is a capture gap. TrustZone hardware presence, AVB role and TA contents are untested. [OPEN]
4. **The two external trees may describe a different build** from the one behind this extract; no build-id cross-check performed. [OPEN]
5. **The external SHA-1 may correspond to a vendor/radio image that differs from the extracted build**; no claim that the missing matrix row would have that hash. [OPEN]
6. **Web search unavailable** through the original tool (HTTP 402); SearXNG and direct first-party fetches used. [N]

## 5. Corrections for the lead (Rule 1 — not applied)

### 5.1 Zero-`tz` devices must not be read as devices without TZ

This device is one of 36 matrix zero-`tz` entries, yet two independent public trees name `radio/tz.img`. A fleet summary that says "36 devices have no TZ firmware" overstates the evidence; the correct claim is "36 devices have no captured `tz` family row", with per-device external checks where available.

### 5.2 Record both halves of the trap check

For any zero-`tz` device, a bare `blob_family` count can miss `tz*` files filed `other`/`boot`, and a bare filename-prefix search can miss a chain whose name is `tz.img` but family is blank. This note reports both; the family index should do the same.
