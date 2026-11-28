# fxtec Pro_1X — `gpu` family status (2 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1820](https://github.com/adineo-cmd/open-device/issues/1820)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `a68c632`), `upstream-contribution/blob-database/device-inventory.csv` (249 rows), plus in-repo prior art cited below. No payloads fetched; this checkout has no vendor tree and no LFS objects, so **every hash statement is metadata only**. `websearch` HTTP 402.

**Verdict: the `gpu` family is PRESENT as a genuine but minimal Adreno 610 set — 2 rows, 39,124 B, 2 distinct md5**, both under `fxtec/pro1x/vendor/firmware`: an `a610_zap.mdt` header and an `a630_sqe.fw` microcode. **No mislabelled rows** — unlike the 14-row `Defy_2021/gpu.md` case, where 9 of 14 rows are `fpctzapp*`.

The device is unique in the corpus: of 105 `gpu` devices, **16 carry both filenames and only `Pro_1X` carries exactly those two and nothing else**. Both builds are shared — the zap header with exactly one other device (`Phone_1`), the SQE with 15 — and the **pair** is shared with exactly `Phone_1`, across two different vendor trees.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Pro_1X` | inventory [F] |
| vendor | `fxtec` | inventory [F] |
| build codename | `pro1x` | inventory [F] |
| `soc` | `Qualcomm SM6115 Snapdragon 662` | inventory [F] |
| `soc_source` | `builds.csv` | inventory [F] |
| `in_builds_csv` | `y` | inventory [F] |
| `blob_rows_devices_sql` | 287 | inventory [F] |
| matrix rows, whole device | 287 / 450,884,676 B | matrix [F] |
| `gpu` rows | **2** / 39,124 B / 2 md5 | matrix [F] |

Whole-device family spread: `other` 75 · `adsp` 66 · `tz` 43 · `wifi` 37 · `modem` 32 · `cdsp` 12 · `bt` 11 · `boot` 9 · `gpu` **2**. The `soc` cell is populated and uniform on all 287 rows.

The SM6115 → Adreno 610 binding is prior art: mainline `arch/arm64/boot/dts/qcom/sm6115.dtsi` carries `adreno-610.0`, cited in `docs/devices/motorola/Defy_2021/gpu.md` [F, that note's fetch].

## 2. The 2 rows

| filename | bytes | md5 | `db_type` | `db_path` | `interface_documented` | `isa_identified` |
|---|---:|---|---|---|---|---|
| `a610_zap.mdt` | 6,860 | `aabb7721e8b54be971cbb9d1f9181573` | `ELF64` | `fxtec/pro1x/vendor/firmware` | `n` | empty |
| `a630_sqe.fw` | 32,264 | `df35307c61eaaf826f62bada432d47ee` | `GPU` | `fxtec/pro1x/vendor/firmware` | `n` | empty |

Sum: 6,860 + 32,264 = **39,124 B**; 2 distinct md5; 1 `db_path`.

Reproduce:

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['device']=='Pro_1X' and x['blob_family']=='gpu']
print(len(g), sum(int(x['size_bytes']) for x in g), len({x['md5_db'] for x in g}), len({x['db_path'] for x in g}))
"
```

→ `2 39124 2 1`

## 3. Uniqueness: exactly two files, and no third

The `gpu` family has **105 devices**. **16** carry both `a610_zap.mdt` and `a630_sqe.fw`; exactly **1** — `Pro_1X` — has a `gpu` set equal to `{a610_zap.mdt, a630_sqe.fw}` with no additional filename.

```bash
python3 -I -c "
import csv
from collections import defaultdict
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['blob_family']=='gpu']
dev=defaultdict(set)
for x in g: dev[x['device']].add(x['filename'])
tgt=dev['Pro_1X']
print(len(dev), sum(1 for s in dev.values() if tgt<=s), [d for d,s in dev.items() if s==tgt])
"
```

→ `105 16 ['Pro_1X']`

The other 15 devices that carry both files add between 1 and 9 more `gpu` filenames. For reference: `Mi_A3` has 6, `Phone_1` 6, `Defy_2021` 14 (9 of them mislabelled `fpctzapp*`), `Phone_2` 11, `Redmi_Note_8` 5.

## 4. Both builds are shared; the *pair* is shared with exactly one other device

| filename | build | devices | paths |
|---|---|---:|---|
| `a610_zap.mdt` | `aabb7721…` 6,860 B | **2** | `fxtec/pro1x/vendor/firmware`, `nothing/Spacewar/vendor/firmware` |
| `a630_sqe.fw` | `df35307c…` 32,264 B | **15** | 15 vendor trees incl. Xiaomi, Samsung, Google, Sony, Motorola, Fairphone, Nothing, fxtec |

The intersection of those two device sets is exactly **`{Phone_1, Pro_1X}`** — two devices from two different vendors with byte-identical values on **both** rows. All 13 other members of the SQE cohort have a different `a610_zap.mdt`.

`a610_zap.mdt` has **16 rows / 16 devices / 14 md5** fleet-wide; so the header is almost always unique. `a630_sqe.fw` has **51 rows / 51 devices / 7 md5** (32,136 / 32,264 / 32,272 / 32,304 / 32,448 / 32,456 / 32,504 B). `Pro_1X` holds one of each: the second-largest zap cohort (2 devices) and the 15-device SQE build.

Both individual md5s are prior art (`SM4350-gpu.md:216`, `SM7250-gpu.md:329,410`, `SM8250-gpu.md:225`, `Defy_2021/gpu.md`), and the 2-device zap cohort is stated in the matrix. **The new statement here is the intersection** — that the only device pairing the same *two* builds is `Phone_1`, and that it sits on a different vendor tree.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['blob_family']=='gpu']
z={x['device'] for x in g if x['filename']=='a610_zap.mdt' and x['md5_db'].startswith('aabb7721')}
s={x['device'] for x in g if x['filename']=='a630_sqe.fw' and x['md5_db'].startswith('df35307c')}
print(len(z),len(s),sorted(z&s))
"
```

→ `2 15 ['Phone_1', 'Pro_1X']`

## 5. Structural status of the two rows (prior art, applied not derived)

From `docs/devices/motorola/Defy_2021/gpu.md` (#910):

- **`a610_zap.mdt`** is the ELF metadata header of a Qualcomm PIL split; on full-capture devices it is accompanied by `.b00`–`.b02` segments. The upstream naming law is `qcom/qrb4210/a610_zap.mbn` v0.20 (WHENCE:7248), QRB4210 being an SM6115-family platform.
- **`a630_sqe.fw`** is genuine SQE microcode, upstream `qcom/a630_sqe.fw` v2.07 (WHENCE:7259) — the gen-1 6xx SQE build. `db_type=GPU` on this row is **correct**, in contrast to the `a650`/`a660` `AUDIO` mislabel documented in `SM4375-soc.md:643-665`.
- **Evidence class:** P3, metadata-only. No payload on box.

I apply these to `Pro_1X`; I did not re-fetch WHENCE or re-open mainline. No ISA or entry point is claimed — `isa_identified` is empty on **2/2** rows.

## 6. The mdt-only condition: an honest negative with a denominator

`Pro_1X` is one of **5 mdt-only** devices out of the **16** that carry any `a610_zap` row; the other four are `Mi_A3`, `Phone_1`, `Phone_2`, `Redmi_Note_8` (stated in `Defy_2021/gpu.md:38`, re-verified here). The remaining **11** have the full `.mdt + .b00 + .b01 + .b02` split.

**Consequence:** the `mdt == b00 + b01` law is **untestable on this device**. There are no `a610_zap.b00` or `.b01` rows to compare, so I cannot state that it passes, fails, or is absent in the firmware — only that the census did not capture those segments.

This is a *census* property. `Defy_2021/gpu.md` already reads it as "a partial-census pattern, not a different firmware shape" [prior art, I]; I agree and add that the missing segments also remove the only in-corpus check on the header.

## 7. The zero-decoy control for the `zap` substring trap

`Defy_2021/gpu.md` demonstrated the `zap`-substring trap on a 14-row device whose **9** `fpctzapp*` rows are a mislabelled FPC fingerprint TrustZone application (proved in #2024 / commit `029ede9`: `fpc` = Fingerprint Cards AB, `tzapp` = TrustZone app).

`Pro_1X` is the **minimal complement**. Its `gpu` slice contains:

- rows with the substring `zap`: **1** (`a610_zap.mdt`) — correct;
- rows with the substring `fpct`: **0**.

So a naive `*zap*` classifier achieves precision **1/1** here, and there is no decoy to suppress. This does not contradict #1784's fleet-wide finding that all 42 `WIFI_BLUETOOTH`-typed `gpu` rows are `a530*` microcode while `zap` files in the same directories are `ELF64` — it shows the trap is **device-dependent**, not universal. A classifier validated on `Defy_2021` alone would overfit.

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['device']=='Pro_1X' and x['blob_family']=='gpu']
print(sum(1 for x in g if 'zap' in x['filename']), sum(1 for x in g if 'fpct' in x['filename']))
"
```

→ `1 0`

## 8. Honest negatives

1. **No payload inspection.** No vendor tree, no LFS objects; every md5 is a DB column value. `isa_identified` and `sha256_if_listed` are empty on **2/2** rows.
2. **No container bytes.** The PIL-split and ELF readings are prior art from `Defy_2021/gpu.md`, not measurements of this device's `.mdt`.
3. **`mdt == b00 + b01` untestable.** No `b00`/`b01` rows captured (§6).
4. **No SQE version decode.** WHENCE v2.07 is prior art for the *filename*; I did not read a version field from Pro_1X's bytes.
5. **Why Pro_1X's census is truncated is unknown.** 2 `gpu` rows against 287 rows overall; I cannot distinguish incomplete vendor capture from a genuinely minimal vendor partition.
6. **Web search unavailable.** HTTP 402 on every query; no external confirmation of this device's firmware layout was possible.

## 9. Corrections for the lead (Rule 1 — not applied)

### 9.1 Add `Pro_1X` as the minimal control in the `zap`-substring note

`docs/devices/motorola/Defy_2021/gpu.md:38` names `Pro_1X` only as one of five mdt-only devices. It could also carry the observation that `Pro_1X` is the corpus's only 2-row `gpu` device with **0** `fpctzapp*` decoys, making it the precision-1.0 complement to the Defy trap. Combined with #1784 (`zap` files typed `ELF64` while `a530*` is `WIFI_BLUETOOTH`), the correct generalisation is: **`db_type` and filename substrings are both device-dependent classifiers; neither is a function of payload content.**

### 9.2 `a630_sqe.fw` is one of the correctly-typed GPU microcode rows

The `AUDIO` mislabel note (`SM4375-soc.md:643-665`, `research/drivers/audio.md`) covers `a650`/`a660` only. `a630_sqe.fw` is `GPU` on all 51 rows, including `Pro_1X`. Worth stating explicitly wherever the mislabel is collected, so a reader does not generalise it to all SQE microcode.

### 9.3 `a610_zap.mdt` md5 `aabb7721…` is a 2-device cross-vendor cluster

`fxtec/pro1x` and `nothing/Spacewar` share the exact 6,860 B header. No existing note states this pairing. It is a useful contrast to `Defy_2021`'s unique `571da330…` mdt and to the 14-md5 fleet split.
