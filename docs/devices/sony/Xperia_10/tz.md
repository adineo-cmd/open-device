# sony Xperia_10 — `tz` family status (1 row)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1904](https://github.com/adineo-cmd/open-device/issues/1904)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `9b347ee`) and in-repo prior art cited below. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `tz` is PRESENT but minimal — 1 row / 7,208 B / 1 md5, `tzhdcp.mdt`.** It is a standalone ELF64 MDT TA, **not** the 9-file Qualcomm chain. The device carries **5** `tz*`-prefixed filenames at exactly 7,208 B with 5 distinct md5s, split 1 `tz` / 4 `other` — so the family count understates TZ-named files by 5× without implying five secure-world images. The single row is md5-identical to four sibling Xperias that also share this device's GPU files and single-boot-row shape, while their boot md5s all differ.

## Prior art — cited, not re-derived

- **`Poco_12C/tz.md` (#1778, mine)** §10 error 2 — `tz` substring searches are unsafe: 27 filenames contain `tz`, only 2 are filed `tz` (`tz.img` 63 rows, `tzhdcp.mdt` 8), 19 are fingerprint TAs under `gpu`, `tzsw.img` under `boot`. It already counts `tzhdcp.mdt` on 8 devices.
- **`Qualcomm-SM8350-Snapdragon-888-soc.md:626`** — the 98-row OnePlus TZ slice is really 10 applet b00-b07 sets plus 8 standalone images, one of which is `tzhdcp.mdt` on Sony.
- **`Xperia_10/boot.md` (#1898, mine)** — flagged the 1 `tz` row vs 5 `tz*`-prefixed filenames and explicitly deferred TA roles to this issue.
- **`research/qualcomm/docs/trustzone-census.md:96`** — secure-world TAs filed under `other` is Qualcomm prior art; **`other-fingerprint.md:152`** — `fpctzapp` is an FPC fingerprint TZ app, another `tz` substring trap.

## 1. Device identity and the row

| fact | value | source |
|---|---|---|
| vendor / codename | `sony` / `kirin` | inventory [F] |
| `soc` / `soc_source` | **blank / blank** | inventory + matrix [F] |
| `in_builds_csv` | `n` | inventory [F] |
| whole device | 28 rows | matrix [F] |
| families | `wifi` 13 · `gpu` 9 · `other` 4 · `boot` 1 · **`tz` 1** | matrix [F] |

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `tzhdcp.mdt` | 7,208 | `034266375ef446b6c0ea138b48adb6f7` | `ELF64` | `sony/kirin/vendor/firmware` |

`interface_documented=n`; `isa_identified` and `sha256_if_listed` empty on **1/1**. **[N]** No bytes fetched, so no MDT hash-segment decode, no TA role proof and no ISA claim. `db_type=ELF64` is the DB's own column, not a header I read.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
t=[x for x in r if x['device']=='Xperia_10' and x['blob_family']=='tz']
print(len(t),sum(int(x['size_bytes']) for x in t),len({x['md5_db'] for x in t}))
print([(x['filename'],x['size_bytes'],x['db_type']) for x in t])
"
```

→ `1 7208 1`, then `[('tzhdcp.mdt', 7208, 'ELF64')]`

## 2. The equal-size 5-TA set: 1 filed `tz`, 4 filed `other`

The device has 5 `tz*`-prefixed filenames. **All are 7,208 B with 5 distinct md5s**:

| filename | `blob_family` | md5 (first 8) |
|---|---|---|
| `tzhdcp.mdt` | **`tz`** | `03426637` |
| `tzwvcpybuf.mdt` | `other` | `e0dcf09a` |
| `tzwidevine.mdt` | `other` | `7e72df51` |
| `tzsuntory.mdt` | `other` | `6a4c9aa1` |
| `tztpm.mdt` | `other` | `2cea06f4` |

This resolves #1898's flag: equal size, different content, **two families**. The split is path/`db_path`-derived, not a cryptographic role distinction — #1778 and `trustzone-census.md:96` establish that secure-world TAs are routinely filed under `other`. [F] for the table; **[OPEN]** for what each TA actually does — I did not fetch or disassemble them, and I do not claim that all five are secure-world firmware. The only defensible reading is that the family count of 1 is a **filing fact**, not a count of TZ-named content.

## 3. The 8-device `tzhdcp.mdt` cohort splits 5/2/1 by size

Fleet-wide `tz` family: **4,264 rows / 87 devices / 171 filenames**. `tzhdcp.mdt` is one of the rare filenames: **8 rows / 8 devices / 3 md5 / 3 sizes**:

| bytes / md5 (first 8) | devices |
|---|---|
| 7,208 / `03426637` | **`Xperia_10`**, `Xperia_10_Plus`, `Xperia_XA2`, `Xperia_XA2_Plus`, `Xperia_XA2_Ultra` |
| 7,720 / `1f2989d6` | `Xperia_1_II`, `Xperia_5_II` |
| 7,312 / `2c31d4fc` | `Xperia_5_III` |

The five-device 7,208 B cohort is **exactly** the single-boot-row Sony group from #1898 (five devices, 27-29 rows, one boot row each, non-MiB-exact boot sizes). `Poco_3S/gpu.md` already showed that those five are md5-identical on all 9 shared GPU files; #1898 showed their boot md5s all differ. Adding this row: **the same five devices are byte-identical on this TZ applet and on GPU microcode, but not on the boot image**. [F] Three families, three different sharing behaviours, one device set — a clean within-cohort control.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
t=[x for x in r if x['blob_family']=='tz']
print(len(t),len({x['device'] for x in t}),len({x['filename'] for x in t}))
z=[x for x in t if x['filename']=='tzhdcp.mdt']
print(len(z),len({x['device'] for x in z}),len({x['md5_db'] for x in z}),len({int(x['size_bytes']) for x in z}))
"
```

→ `4264 87 171`, then `8 8 3 3`

## 4. What 1 row means - and does not mean

The `tz` family here is a single standalone MDT, not the 9-file Qualcomm chain (`tz.img`, `hyp.img`, `keymaster.img`, `devcfg.img`, `uefisecapp.img` each 63 rows fleet-wide; `multiimgoem.img` 13; `featenabler.img` 37) and not the 90-row `b00`-`b07` applet segment sets described in `SM8350-soc.md:626`. The device is a 28-row shallow extract. Its four `other`-filed TAs share the TZ naming convention and exact size, so a naive `tz*` count would report 5 where the family count is 1; similarly, the `fpctzapp` guard (`other-fingerprint.md:152`) means a substring search can overcount on other devices. Neither observation changes the structural verdict: **the `tz` family is present as 1 row** [F].

## 5. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **1/1**. [N]
2. **No ELF/MDT decode here.** The MDT hash-segment structure (cf. the newer `research/adsp` SHA-384 work) is a different family; I did not read this file's segments. [N]
3. **No TA role assignment.** `hdcp`/`widevine`/`tpm`/`suntory`/`wvcpybuf` names are suggestive but I did not verify what these TAs do; four are filed `other` and I do not claim they are secure-world images. [OPEN]
4. **No ISA measurement.** `ELF64` is the DB's type column; no disassembly was run. [N]
5. **SoC not asserted.** `soc` blank; the TZ/GPU sharing cohorts span multiple platform generations in the DB. [N]
6. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 The 5-Sony `tzhdcp` cohort is a three-family control

The same five devices are byte-identical on GPU (#1784's Poco_3S note) and TZ (this note) but distinct on boot (#1898). That is a useful, compact example for `recon.md` of the general rule that firmware sharing is family-specific — not a device-level property.

### 6.2 Register the equal-size 5-TA split

`tzhdcp.mdt` + four equal-size `other`-filed TAs with 5 distinct md5s on one device is a concrete instance of both the `tz` substring trap (#1778) and the `other`-filed-TA practice (`trustzone-census.md:96`). A one-line note in the TZ family index would stop readers from equating "1 `tz` row" with "one TZ-named file".
