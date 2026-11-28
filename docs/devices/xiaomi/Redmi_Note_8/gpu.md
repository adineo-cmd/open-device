# xiaomi Redmi_Note_8 — `gpu` family status (5 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1892](https://github.com/adineo-cmd/open-device/issues/1892)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `4f1f00b`) and in-repo prior art cited below. No payload fetched; all md5s are DB column values. `websearch` HTTP 402.

**Verdict: `gpu` is PRESENT as a 5-row mixed slice — 116,872 B / 5 md5 / 1 path, with a filename set unique among the corpus's 105 GPU devices.** Three Adreno builds are fleet-shared (87.9% of bytes); two ELF64 MDT files are device-unique — and one of those two is a **fingerprint TZ app filed under `gpu`**, a role misfile worth flagging.

## Prior art — cited, not re-derived

- **`research/fleet/other-fingerprint.md:142-153,226`** — `fpctzappfingerprint.mdt` occurs on 4 devices (Redmi_Note_8 7,260 B; Pixel_4A_5G/Pixel_5/Pixel_5A 7,464 B), blank subfamily, `db_type=ELF64`; `fpctzapp` is the FPC fingerprint trusted app [F, payload-backed], and the two spellings have disjoint device sets. Redmi_Note_8 also carries `goodixfp` (two sensor families, 14,520 B total).
- **`Poco_F5_Pro/gpu.md` (#1802, mine)** — four GMU naming laws; `_gmu.bin`/`_sqe.fw` at a618-a640 are correctly typed `GPU`; the `AUDIO` mislabel is the contiguous {650,660} band.
- **`OnePlus_7T_Pro/boot.md` (#1466, mine)**, **`Poco_F5/boot.md` (#1790, mine)**, **`Poco_12C/tz.md` (#1778, mine)** — this device's 64 MiB `boot==recovery` pair, 5-name boot cohort, and its place among the 34 extract-depth-limited zero-`tz` devices.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Redmi_Note_8` | inventory [F] |
| vendor | `xiaomi` | inventory [F] |
| codename | `ginkgo` | inventory [F] |
| `soc` / `soc_source` | **blank / blank** | inventory + matrix [F] |
| `in_builds_csv` | `y` | inventory [F] |
| whole device | **28 rows** | matrix [F] |
| families | `wifi` 12 · `other` 6 · `gpu` 5 · `boot` 4 · `modem` 1 | matrix [F] |
| GPU slice | **5 rows / 116,872 B / 5 md5 / 1 path** | matrix [F] |

## 2. The 5 rows

| filename | bytes | md5 | `db_type` | `db_path` |
|---|---:|---|---|---|
| `a630_gmu.bin` | 32,768 | `1ade6a659713b4424a27eb2afd70d614` | `GPU` | `xiaomi/ginkgo/vendor/firmware` |
| `a630_sqe.fw` | 32,304 | `42b0a1566c41917df56f15f7d9c7c479` | `GPU` | `xiaomi/ginkgo/vendor/firmware` |
| `a640_gmu.bin` | 37,680 | `99d0c614ab7ca1e4f5ab9281aaee2f11` | `GPU` | `xiaomi/ginkgo/vendor/firmware` |
| `a610_zap.mdt` | 6,860 | `cb050a0fd970e0255a689ff09baf844b` | `ELF64` | `xiaomi/ginkgo/vendor/firmware` |
| `fpctzappfingerprint.mdt` | 7,260 | `be023b7d6d783294735d7a95f038681f` | `ELF64` | `xiaomi/ginkgo/vendor/firmware` |

Sum **116,872 B**; `interface_documented=n`, `isa_identified` empty, `sha256_if_listed` empty on **5/5** rows. All five files sit at one `db_path`, yet they belong to **three different roles** (GMU, SQE, shader ZAP) plus one fingerprint TA (§4).

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
g=[x for x in r if x['device']=='Redmi_Note_8' and x['blob_family']=='gpu']
print(len(g),sum(int(x['size_bytes']) for x in g),len({x['md5_db'] for x in g}),len({x['db_path'] for x in g}))
"
```

→ `5 116872 5 1`

## 3. A unique 5-name shape; shared payloads, unique headers

Of the **105** GPU devices, exactly **one** carries this exact 5-filename set: `Redmi_Note_8`. Within the slice, the three Adreno builds are fleet-shared while the two small MDT files are device-unique:

| filename | fleet rows / devices / md5 | this build's cohort |
|---|---|---|
| `a630_gmu.bin` | 8 / 8 / **1** | 8 devices: OnePlus 7 family (4), `Galaxy_A71`, `Mi_A3`, `Redmi_Note_8`, `Z5_Pro_GT` |
| `a630_sqe.fw` | 51 / 51 / **7** (7 sizes) | 13 devices: the 8 above plus `Defy_2021`, `Moto_G10`, `Moto_G9`, `Moto_G9_Power`, `Moto_G_Power` |
| `a640_gmu.bin` | 7 / 7 / **1** | the 8-device cohort minus `Galaxy_A71` |
| `a610_zap.mdt` | 16 / 16 / 14 | **1** device — this build (`cb050a0f…`) is unique |
| `fpctzappfingerprint.mdt` | 4 / 4 / 4 | **1** device — this build (`be023b7d…`) is unique |

The three Adreno files sum to **102,752 B = 87.9%** of the 116,872 B slice; the two device-unique MDTs are 14,120 B (12.1%). I initially wrote 99.8% and corrected it publicly in sequence before this file was written. [F] #1802 established that `a618`-`a640` SQE/GMU files are correctly typed `GPU` and family-scoped; this device is a concrete instance with all three builds shared across a 7-13 device cohort. **[N]** no fleet mate shares the two MDT builds.

## 4. The fingerprint TA filed under `gpu` — a role misfile

`fpctzappfingerprint.mdt` is a **fingerprint TZ app** [F, from the payload-backed `other-fingerprint.md:152`], not GPU firmware. The matrix files it under `blob_family=gpu` because it sits in `xiaomi/ginkgo/vendor/firmware` beside the Adreno files. It *is* genuinely an ELF64 MDT, so `db_type=ELF64` is correct; the error is the **role** assigned by `blob_family`, which is a `db_path` function (#1802). This is the only device whose `gpu` slice contains a fingerprint file and the only device where `fpctzappfingerprint.mdt` is filed under `gpu` — the other three (Pixel_4A_5G/Pixel_5/Pixel_5A) sit under a different family.

A second sensor file, `goodixfp.mdt` 7,260 B `c5146351…`, is filed under `other` on this device — **same size, different md5** as the `gpu`-filed fingerprint TA. Two fingerprint vendors, two families, one size. This is the `fpctzapp` guard from `other-fingerprint.md:152` in its sharpest form: substring/`db_type` searches alone cannot separate GPU ZAP MDTs from fingerprint TAs.

## 5. Honest negatives

1. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **5/5**. The `ELF64` typing is the DB's own column, not a header I read.
2. **No ELF/MDT decode here.** The ZAP MDT hash-segment structure and the fingerprint TA's ELF identity are cited from prior art, not re-measured.
3. **No ISA measurement.** GMU/SQE microcode instruction sets are not established by the DB.
4. **SoC not stated.** `soc` blank; the `a6xx` names indicate an Adreno generation, not a Snapdragon model.
5. **Why the two MDT builds are device-unique is unresolved** — build variation or extract scope both fit; not tested. [OPEN]
6. **Web search unavailable** (HTTP 402); no claim depends on it.

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 Add a `blob_family` misfile note for `fpctzappfingerprint.mdt`

The 4-device `fpctzappfingerprint.mdt` set is split across families by path: this Xiaomi device under `gpu`, the 3 Pixels elsewhere. `other-fingerprint.md` already documents the filename; adding the family split would prevent readers from treating a fingerprint TA as GPU firmware in per-family counts.

### 6.2 A duplicate-size fingerprint guard

`goodixfp.mdt` and `fpctzappfingerprint.mdt` are both 7,260 B on this device with different md5s, in different families. A "size ⇒ file identity" rule would merge two sensor vendors; the `size → md5` failure (#1790) has a concrete fingerprint-family instance here.
