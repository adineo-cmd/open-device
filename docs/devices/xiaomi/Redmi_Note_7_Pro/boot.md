# xiaomi Redmi_Note_7_Pro — `boot` family status (5 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1880](https://github.com/adineo-cmd/open-device/issues/1880)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `744d438`) and `device-inventory.csv` (249 rows). In-repo prior art cited below; no payload fetched; all md5s are DB column values. `websearch` HTTP 402.

**Verdict: `boot` is PRESENT as the complete 5-file AOSP set — 5 rows / 142,619,300 B / 5 md5 / 1 path, with no duplicate rows.** It is the **deeper Xiaomi sibling** of `Redmi_8` (#1862): same five filenames, same nominal byte total, but 10 distinct device rows across 4 families here instead of 5 doubled rows in one family — and **0 of 5 md5s shared**.

## Prior art — cited, not re-derived

- **`OnePlus_7T_Pro/boot.md` (#1466, mine)** §2.1 — of 65 devices carrying both `boot.img` and `recovery.img`, **17** have equal sizes; this device is one of 4 at 67,108,864 B; all 17 have different md5 for the two files (fixed-capacity window).
- **`Poco_F5/boot.md` (#1790, mine)** §7 — the 11-device 5-name cohort; this device has no duplicates.
- **`Redmi_8/boot.md` / `Redmi_8/tz.md` (#1862/#1868, mine)** — the sibling's doubled rows, single-family status, 4,772 B placeholder and equal-size/different-md5 observation; this device is the deeper control in that comparison.
- **`Galaxy_Tab_S6_Wifi/boot.md`** — byte-level decode of the Samsung 4,644 B `unsparse_super_empty.img` (4096 + 128 + 420).
- **`Poco_12C/tz.md` (#1778, mine)** — this device is one of the 34 extract-depth-limited zero-`tz` devices.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Redmi_Note_7_Pro` | inventory [F] |
| vendor | `xiaomi` | inventory [F] |
| codename | `violet` | inventory [F] |
| `soc` / `soc_source` | **blank / blank** | inventory + matrix [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **10 rows** | matrix [F] |
| families | `boot` 5 · `gpu` 3 · `modem` 1 · `other` 1 | matrix [F] |
| boot slice | **5 rows / 142,619,300 B / 5 md5 / 1 path** | matrix [F] |

## 2. The 5 rows

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `boot.img` | 67,108,864 | `40c60631bfd05fa9d04f050b5e74d8d2` | `BOOT` | `xiaomi/violet/radio` |
| `recovery.img` | 67,108,864 | `96a357e6fbbdb0da8c59a1e609154ce0` | `BOOT` | `xiaomi/violet/radio` |
| `unsparse_super_empty.img` | 4,772 | `9b89aa2b20d1f89a35ea26cf4dadc789` | `BOOT` | `xiaomi/violet/radio` |
| `dtbo.img` | 8,388,608 | `8fe3b55095432f49714f5cdc5f77f39b` | `DTB` | `xiaomi/violet/radio` |
| `vbmeta.img` | 8,192 | `901f4771fc3db31fea5e14cef1a1d403` | `AVB` | `xiaomi/violet/radio` |

Sum **142,619,300 B** — exactly the nominal deduplicated total of `Redmi_8` (#1862), whose 10 rows are these same 5 files doubled. Here, however, all 5 rows are **unique**: no duplicate tuples, no second path. `interface_documented=n`, `isa_identified` empty and `sha256_if_listed` empty on **5/5** rows.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['device']=='Redmi_Note_7_Pro' and x['blob_family']=='boot']
print(len(b),sum(int(x['size_bytes']) for x in b),len({x['md5_db'] for x in b}),len({x['db_path'] for x in b}))
print(len({(x['filename'],x['size_bytes'],x['md5_db']) for x in b}))
"
```

→ `5 142619300 5 1`, then `5`

## 3. The 5-name shape: 11 devices, zero build sharing

Exactly **11** of the boot devices carry this exact 5-filename set: `Redmi_Note_7_Pro`, `Redmi_8`, `Mi_10T_5G`, `Z5_Pro_GT`, `Galaxy_A21S`, `Galaxy_A71`, `Galaxy_F62`, `Galaxy_Tab_A7_LTE`, `Galaxy_Tab_A7_Wifi`, `Galaxy_Tab_S6_LTE`, `Galaxy_Tab_S6_Wifi`. Within those 11:

| filename | distinct md5 | sharing |
|---|---:|---|
| `boot.img` | **11** | one per device |
| `recovery.img` | **11** | one per device |
| `dtbo.img` | **11** | one per device |
| `vbmeta.img` | **11** | one per device |
| `unsparse_super_empty.img` | **10** | `Redmi_8`'s two doubled rows share one; all others unique |

So the shape is a **filename cohort**, not a build cohort. The sibling pair `Redmi_8` / `Redmi_Note_7_Pro` shares **0 of 5 md5s** — including the placeholder (this device `9b89aa2b…`, `Redmi_8` `fd4058ea…`). That is #1790's `size → md5` failure at equal size, with the extra twist that the two devices are the same Xiaomi generation and both use the distinct 4,772 B placeholder class.

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['blob_family']=='boot']
fn=defaultdict(set)
for x in b: fn[x['device']].add(x['filename'])
p='Redmi_Note_7_Pro'; q='Redmi_8'
print(sorted(d for d,s in fn.items() if s==fn[p]))
mdp={x['filename']:x['md5_db'] for x in b if x['device']==p}
mdq={x['filename']:x['md5_db'] for x in b if x['device']==q}
print(sum(mdp[f]==mdq[f] for f in mdp))
"
```

→ the 11-device list, then `0`

## 4. `boot.img == recovery.img` size, cross-checked

This device is one of #1466's 17 equal-size pairs: **67,108,864 B for both**, with **different md5s** (`40c60631…` vs `96a357e6…`). Fleet-wide, 65 devices carry both names and **24** use a 67,108,864 B `boot.img` — spanning 9 Pixels, 3 Xiaomi (`Redmi_8`, `Redmi_Note_7_Pro`, `Redmi_Note_8`), Sony, Samsung, Motorola and OnePlus devices. [I] 64 MiB is a capacity class, not a platform marker; #1466's fixed-window reading is not changed by this device.

## 5. The 4,772 B placeholder — unique here, and build-specific fleet-wide

`unsparse_super_empty.img` 4,772 B / `9b89aa2b…` is the same size as `Redmi_8`'s (`fd4058ea…`, doubled there) but a different md5. Fleet-wide the 25-row placeholder set shares md5s only in a few pairs/triples: Samsung Note10/Note10+, 3 S10 variants, 2 Tab S6, 2 Tab S7, `Redmi_4A`/`Poco_3S` (both 4,708 B), plus `Redmi_8`'s own duplicate. **This device's placeholder is unique** — no sibling or same-build twin. The Samsung 4,644 B layout was decoded in `Galaxy_Tab_S6_Wifi/boot.md`; the 128 B difference to the Xiaomi 4,772 B class remains **[OPEN]** (arithmetic only, no bytes decoded here).

## 6. Non-boot rows — context for the depth comparison

The other 5 rows: `a630_sqe.fw` 32,136 B, `a612_zap.mdt` 6,860 B, `a612_rgmu.bin` 3,072 B (all `gpu`), `ipa_fws.mdt` 7,020 B (`modem`), `tas2563_uCDSP.bin` 28,871 B (`other`). These are the "extra files" that make this device the deeper control in `Redmi_8/tz.md` (#1868), where both it and `Mi_10T_5G` share all 5 of `Redmi_8`'s filenames and add GPU/modem/audio files — but still no secure-world file. `a630_sqe.fw` at 32,136 B matches the `d172aac301b0` cohort in `research/soc/Qualcomm-SM4350-Snapdragon-480-gpu.md:221` [F, prior art]. None of these rows is a secure-world image.

## 7. Honest negatives

1. **No payload fetched.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **5/5**.
2. **`boot.img` and `recovery.img` not decompressed** — no kernel version, ramdisk, AVB key, slot or signing facts.
3. **SoC not established.** `soc` blank; the 64 MiB capacity class and the GPU file names are not a spec sheet. I do not name a Snapdragon part.
4. **Placeholder difference un-decoded** — 4,772 − 4,644 = 128 B is arithmetic, not a structural finding. [OPEN]
5. **Why the sibling devices share 0/5 md5s is unresolved** — different builds or nightlies; I did not fetch either payload. [OPEN]
6. **Web search unavailable** (HTTP 402); no claim depends on it.

## 8. Corrections for the lead (Rule 1 — not applied)

### 8.1 Use this device, not `Redmi_8`, as the Xiaomi depth reference

`Redmi_8` is the corpus's only single-family device and has every boot row doubled (#1862/#1868). `Redmi_Note_7_Pro` has the **same 5-name boot set and the same deduplicated byte total (142,619,300 B)** without duplication, plus GPU/modem/audio rows. It is the cleaner example of "a Xiaomi boot capture at this generation", and its 0/5 md5 overlap with `Redmi_8` is a useful warning against using row counts as build fingerprints.

### 8.2 The placeholder is not a stable token even within one generation

Both 4,772 B Xiaomi siblings have different md5s, and this device's is unique fleet-wide. #1466's §7 flagged placeholder duplicates as uninvestigated; #1862 and this note close it: the file is per-build, not per-family.
