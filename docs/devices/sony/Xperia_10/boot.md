# sony Xperia_10 — `boot` family status (1 row)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1898](https://github.com/adineo-cmd/open-device/issues/1898)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `085a45f`) and in-repo prior art cited below. No payload fetched; the md5 is a DB column value. `websearch` HTTP 402.

**Verdict: `boot` is PRESENT as a single unaccompanied `boot.img` — 1 row / 35,610,624 B / 1 md5, `sony/kirin/radio`.** It is one of only **5** single-row boot slices in the 123-device fleet, and all five are Sony Xperias with the same family shape. Its boot md5 is corpus-unique even though **all 9 GPU files** are md5-identical to four sibling Xperias — a within-device shared-vs-unique split.

## Prior art — cited, not re-derived

- **`OnePlus_7T_Pro/boot.md` (#1466, mine)** §3.2 — `Xperia_10` 35,610,624 B (33.961 MiB) is one of **7** non-MiB-exact `boot.img` sizes; all 7 lack `dtbo`. §3.1's `has dtbo ⇔ boot % 1 MiB == 0` holds 116/116 [F].
- **`research/fleet/boot-family-spec.md:220-235`** — the same 7 rows; 16 sizes for 125 `boot.img` rows, 118 exact MiB; partition-capacity vs image-length interpretation [I].
- **`Poco_3S/gpu.md` (mine)** §2-3 — `Xperia_10` is one of 6 a5xx devices; its 9 GPU files are md5-identical to the 4 SDM845 Xperias and `Xperia_10_Plus`; `a530_pm4.fw` fleet-constant, `a530_pfp.fw` the discriminator.
- **`research/fleet/wifi-wpss.md:464-465,898`** — `Xperia_10` carries the `bdwlan`/`bdwlanb1` pair.
- **`other-fingerprint.md:152`** — the `fpctzapp` TZ-app guard; relevant to §4's `tz*`-filename caution.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Xperia_10` | inventory [F] |
| vendor | `sony` | inventory [F] |
| codename | `kirin` | inventory [F] |
| `soc` / `soc_source` | **blank / blank** | inventory + matrix [F] |
| `in_builds_csv` | `n` | inventory [F] |
| whole device | **28 rows** | matrix [F] |
| families | `wifi` 13 · `gpu` 9 · `other` 4 · `boot` 1 · `tz` 1 | matrix [F] |
| boot slice | **1 row / 35,610,624 B / 1 md5 / 1 path** | matrix [F] |

## 2. The row

| filename | bytes | md5 | `db_type` | `db_path` | `isa_identified` |
|---|---:|---|---|---|---|
| `boot.img` | 35,610,624 | `f0547fbf0095347dde505b9dc5c13855` | `BOOT` | `sony/kirin/radio` | empty |

`interface_documented=n`, `sha256_if_listed` empty on **1/1**. No `dtbo.img`, `recovery.img`, `vbmeta.img`, `xbl.img`, `abl.img` or other boot-family filename — the slice is a bare boot image. Container layout, ISA and interface facts cannot be stated from the DB: no bytes were fetched, so **[N]** for any header/ISA claim.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['device']=='Xperia_10' and x['blob_family']=='boot']
print(len(b),sum(int(x['size_bytes']) for x in b),len({x['md5_db'] for x in b}),len({x['db_path'] for x in b}))
print(int(b[0]['size_bytes'])%1048576)
"
```

→ `1 35610624 1 1`, then `1007616`

## 3. The Sony single-boot-row cohort

Fleet-wide, **123** devices carry a `boot` family row. Exactly **5** have a single row:

| device | boot bytes | rows | families |
|---|---:|---:|---|
| `Xperia_10` | 35,610,624 | 28 | wifi 13 · gpu 9 · other 4 · boot 1 · tz 1 |
| `Xperia_10_Plus` | 35,954,688 | 29 | wifi 13 · gpu 10 · other 4 · boot 1 · tz 1 |
| `Xperia_XA2` | 35,913,728 | 27 | wifi 12 · gpu 9 · other 4 · boot 1 · tz 1 |
| `Xperia_XA2_Plus` | 35,905,536 | 27 | wifi 12 · gpu 9 · other 4 · boot 1 · tz 1 |
| `Xperia_XA2_Ultra` | 35,917,824 | 29 | wifi 12 · gpu 9 · other 6 · boot 1 · tz 1 |

All five are Sony; all share the **same family shape** (one boot row, one tz row, 9-10 GPU, 12-13 wifi), and all five are among #1466's 7 non-MiB-exact boot sizes with no `dtbo`. The other two non-MiB devices (`Poco_3S`, `Redmi_4A`) have 3 boot rows each and are not in this cohort. **[I]** This is an extractor-shape fact: the same Sony packaging path produced a bare boot image regardless of SoC (three Xperias are SDM845 in the DB, `Xperia_10_Plus` SDM636, `Xperia_10` blank). I do not assert a SoC for `Xperia_10`.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['blob_family']=='boot']
single=sorted(d for d in {x['device'] for x in b} if sum(1 for y in b if y['device']==d)==1)
print(len(single),single)
print(sum(1 for x in b if x['filename']=='dtbo.img'),sum(1 for x in b if x['filename']=='boot.img' and int(x['size_bytes'])%1048576!=0))
"
```

→ `5 ['Xperia_10', 'Xperia_10_Plus', 'Xperia_XA2', 'Xperia_XA2_Plus', 'Xperia_XA2_Ultra']`, then `118 7`

## 4. Boot md5 is unique; GPU files are not

The boot md5 `f0547fbf…` occurs on **1 device** fleet-wide — all four Sony siblings have different boot md5s. That contrasts with the same device's GPU slice: `Poco_3S/gpu.md` established that **all 9 GPU files** here are md5-identical to the four SDM845 Xperias and `Xperia_10_Plus` (with `a530_pm4.fw` byte-identical across all 6 a5xx devices). So within one device, the boot image is build-specific while the GPU microcode is family-shared. [F] Both facts are DB column values; I did not inspect the bytes.

**Filename caution:** the device has **1 `tz` row** (`tzhdcp.mdt`) but **4 more `tz*`-prefixed MDTs under `other`** (`tzwvcpybuf.mdt`, `tzwidevine.mdt`, `tzsuntory.mdt`, `tztpm.mdt`). A `tz` substring search over filenames would report 5 files where the family count is 1. This is the same class of warning as `other-fingerprint.md:152`'s `fpctzapp` guard. I flag the mismatch; I do **not** re-derive or assign roles to those four TAs — that belongs to the `tz` issue for this device.

## 5. Honest negatives

1. **No payload fetched.** The md5 and size are DB column values; `isa_identified` and `sha256_if_listed` empty on **1/1**. [N]
2. **No container/ISA/interface facts.** With no bytes, no boot-header parse, no kernel version, ramdisk, AVB key or slot information. [N]
3. **The 35,610,624 B length is not explained here.** #1466/#1790 argue partition-capacity vs image-length [I]; I do not re-derive the mechanism.
4. **SoC not asserted.** `soc` blank; the Xperia cohort spans multiple SoCs, so shape does not imply a part number. [N]
5. **The four `tz*`-prefixed `other` rows are not analysed here** — role assignment is out of scope for this boot note. [OPEN]
6. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 The single-boot-row cohort is a standing extractor marker

Five of 123 devices have exactly one boot row, and all five are Sony Xperias with identical family shapes. That is a clean, checkable statement for `recon.md`'s boot section — more useful than treating them as five unrelated sparse devices.

### 6.2 Guard `tz*` filename searches in the boot notes

This device has 1 `tz` family row but 5 `tz*`-prefixed filenames once `other` is included. Any cross-family filename search for "secure world" needs the `other-fingerprint.md` guard applied explicitly; otherwise sparse Sony devices will look richer in TrustZone content than their family counts show.
