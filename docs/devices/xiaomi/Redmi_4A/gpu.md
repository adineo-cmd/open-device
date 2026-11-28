# xiaomi Redmi_4A — `gpu` family status (2 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1856](https://github.com/adineo-cmd/open-device/issues/1856)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `49fb429`), `upstream-contribution/blob-database/device-inventory.csv` (249 rows), plus **live first-party fetches on 2026-11-28**: torvalds/linux `drivers/gpu/drm/msm/adreno/a3xx_catalog.c`, `a3xx_gpu.c`, `adreno_gpu.h`, `arch/arm64/boot/dts/qcom/msm8917.dtsi`, and linux-firmware WHENCE. No payload fetched; DB md5s are column values. `websearch` HTTP 402.

**Verdict: the `gpu` family is PRESENT as the corpus's only A3xx slice — 2 rows, 10,376 B, 2 distinct md5**, both `a300_pfp.fw` and `a300_pm4.fw` under `xiaomi/Mi8917/vendor/firmware`. Both filenames are **corpus singletons** (1 row / 1 device / 1 md5 each), and these are the **only two `a3*` rows** in the 781-row `gpu` family.

Mainline binds these exact filenames to Adreno revns 305/307/308/320; the Mi8917 DTS names `qcom,adreno-306.32`. The two files are raw uint32 microcode word arrays (not ELF/MDT), consistent with both DB sizes being exact multiples of 4.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Redmi_4A` | inventory [F] |
| vendor | `xiaomi` | inventory [F] |
| codename | `Mi8917` | inventory [F] |
| `soc` / `soc_source` | **blank / blank** | inventory + matrix [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | 17 rows | matrix [F] |
| `gpu` rows | **2** / 10,376 B / 2 md5 | matrix [F] |
| family spread | `wifi` 12 · `boot` 3 · `gpu` 2 | matrix [F] |

The platform identification is `[I]`: codename `Mi8917` matches the MSM8917 platform, whose mainline DTS `msm8917.dtsi:1186-1187` declares the GPU as `compatible = "qcom,adreno-306.32"`. `Galaxy_TabA_8.0.md:51-52` cautions that QM215 is formally Snapdragon 215 (Adreno 308) — a sibling naming issue, not a claim about this device.

## 2. The 2 rows

| filename | bytes | md5 | `db_type` | `db_path` | `isa_identified` |
|---|---:|---|---|---|---|
| `a300_pfp.fw` | 1,156 | `25aa81977303142bdc4490efad16138b` | `UNKNOWN` | `xiaomi/Mi8917/vendor/firmware` | empty |
| `a300_pm4.fw` | 9,220 | `d657cacd951742d9bbbe74224347cffe` | `UNKNOWN` | `xiaomi/Mi8917/vendor/firmware` | empty |

Sum 10,376 B; 2 distinct md5; 1 `db_path`; `interface_documented=n` on both; 4,096-aligned? No — but both are exact **4-byte** multiples (289 and 2,305 uint32 words).

Reproduce:

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['device']=='Redmi_4A' and x['blob_family']=='gpu']
print(len(g),sum(int(x['size_bytes']) for x in g),len({x['md5_db'] for x in g}),len({x['db_path'] for x in g}))
print([int(x['size_bytes'])%4 for x in g])
"
```

→ `2 10376 2 1`, then `[0, 0]`

## 3. Fleet position: the only A3xx slice, and both rows are singletons

The `gpu` family is **781 rows / 105 devices / 86 filenames** (re-derived this session). Exactly **2 rows** have a filename beginning `a3` — both are this device's. For each of the two filenames:

```
a300_pfp.fw   1 row / 1 device / 1 md5 / 1 size (1,156)
a300_pm4.fw   1 row / 1 device / 1 md5 / 1 size (9,220)
```

No other device in the corpus carries any a3xx GPU microcode. By contrast, a5xx devices (e.g. `Poco_3S`) carry family-shared PM4/PFP builds with per-chip `zap` headers — #1784 established that PM4/PFP is family-scoped and `zap` chip-scoped on those GPUs. **A3xx is the opposite extreme: even the family-scoped PM4/PFP names collapse to one device each**, indicating this platform is a single-device tail of the census rather than a shared build cohort.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['blob_family']=='gpu']
print(len(g),len({x['device'] for x in g}),len({x['filename'] for x in g}))
print(sum(1 for x in g if x['filename'].startswith('a3')))
for f in ['a300_pfp.fw','a300_pm4.fw']:
    xs=[x for x in g if x['filename']==f]
    print(f,len(xs),len({x['device'] for x in xs}),len({x['md5_db'] for x in xs}))
"
```

→ `781 105 86`, then `2`, then `a300_pfp.fw 1 1 1` and `a300_pm4.fw 1 1 1`

## 4. Mainline binding — [F] from live source fetches, 2026-11-28

`torvalds/linux` `drivers/gpu/drm/msm/adreno/a3xx_catalog.c`, `a3xx_gpus[]`:

| chip id(s) | revn | `.fw[ADRENO_FW_PM4]` | `.fw[ADRENO_FW_PFP]` |
|---|---:|---|---|
| `0x03000520` | 305 | `a300_pm4.fw` | `a300_pfp.fw` |
| `0x03000600` | **307** (comment: "a305c is revn==306") | `a300_pm4.fw` | `a300_pfp.fw` |
| `0x03000620` | **308** | `a300_pm4.fw` | `a300_pfp.fw` |
| `0x03020000/1/2` | 320 | `a300_pm4.fw` | `a300_pfp.fw` |
| `0x03000512` / `0x03030000/1/2` | — / 330 | `a330_pm4.fw` | `a330_pfp.fw` |

So the `a300_*` names are **not generic**: they are the firmware pair for four distinct A3xx revns, including 308. The MSM8917 DTS's `adreno-306.32` compatible falls in this group.

Linux-firmware WHENCE:7232-7235 records both as real upstream files:

```
File: qcom/a300_pfp.fw
Link: a300_pfp.fw -> qcom/a300_pfp.fw
File: qcom/a300_pm4.fw
Link: a300_pm4.fw -> qcom/a300_pm4.fw
```

The slot convention is the same one documented on a5xx/a6xx in `MSM8998-gpu.md`: `adreno_gpu.h:25-27` defines `ADRENO_FW_PM4 = 0`, `ADRENO_FW_PFP = 1`. My #1784 showed that on a5xx the PM4/PFP pair is family-scoped ("borrowed from the a530 entries") while `zap` is chip-scoped. A3xx has no `zap` row here at all — the dump captures only the two microcode files.

## 5. Container layout: raw uint32 arrays, not ELF

`a3xx_gpu.c:313-337` (fetched 2026-11-28) loads PM4 and PFP as raw word arrays:

```c
ptr = (uint32_t *)(adreno_gpu->fw[ADRENO_FW_PM4]->data);
len = adreno_gpu->fw[ADRENO_FW_PM4]->size / 4;
DBG("loading PM4 ucode version: %x", ptr[1]);
for (i = 1; i < len; i++)
        gpu_write(gpu, REG_AXXX_CP_ME_RAM_DATA, ptr[i]);
/* PFP: version at ptr[5], words to REG_A3XX_CP_PFP_UCODE_DATA */
```

Consequences for these two DB rows:

- `a300_pm4.fw` = **9,220 B = 2,305 words**; `a300_pfp.fw` = **1,156 B = 289 words**. Both are exact multiples of 4, consistent with the loader's `size / 4`.
- The first word is likely a header/version word (`ptr[1]` PM4, `ptr[5]` PFP) — **I did not read either field** from the device's bytes.
- `db_type=UNKNOWN` is *appropriate in a narrow sense*: there is no ELF/MDT header to sniff. The lead's "UNKNOWN is a fallback return, not a format label" commit applies: the fallback here coincides with a genuinely headerless microcode format.

**Evidence class:** [F] for the catalog/DTS/WHENCE/loader statements (fetched source, quoted above); [F] for the DB row values; **[I]** for the device→MSM8917→A306/A307 identification (blank `soc` cell); **[N]** for any claim about the device's actual microcode bytes.

## 6. Honest negatives

1. **No payload fetched or parsed.** No vendor tree, no LFS objects; both md5s are DB column values. `isa_identified` and `sha256_if_listed` are empty on **2/2** rows.
2. **No version word read.** The loader's `ptr[1]`/`ptr[5]` offsets are from mainline's generic a3xx path; I did not confirm them in this device's bytes.
3. **No ISA measurement.** Whether A3xx microcode is a particular instruction set is not established by the DB or by the loader source; no disassembler was run.
4. **SoC is inferred.** `soc` and `soc_source` are blank; identification rests on codename `Mi8917` + the MSM8917 DTS [I]. I did not fetch a public spec sheet for the retail Redmi 4A.
5. **No `zap` file captured** for this device; whether A3xx uses one on this platform is [OPEN]. #1784's `zap`/PM4 scoping law is a5xx-specific.
6. **Web search unavailable** (HTTP 402); all external facts came from direct first-party source fetches.

## 7. Corrections for the lead (Rule 1 — not applied)

### 7.1 The corpus has an a3xx blind spot worth naming

`gpu-bdwlan.md` and the a5xx/a6xx notes collectively cover the fleet's high-volume generations, but **zero a3xx documentation exists** despite two real upstream firmware filenames being present. A one-line a3xx row in the GPU family index would prevent readers from assuming the corpus starts at a5xx.

### 7.2 `db_type=UNKNOWN` on a3xx microcode is not a mislabel

The `a530*`=WIFI_BLUETOOTH (#1784), `a660_sqe.fw`=AUDIO (#1802), and gen-7=UNKNOWN (#1802 §10.4) findings establish that `db_type` is unreliable. Here `UNKNOWN` on `a300_pfp.fw`/`a300_pm4.fw` is arguably **correct**: these are headerless uint32 arrays. Worth stating explicitly in the `db_type` caveat so the reader does not assume every `UNKNOWN` is a defect.
