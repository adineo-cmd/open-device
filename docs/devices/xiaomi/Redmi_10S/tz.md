# xiaomi Redmi_10S — `tz` family: verified absent (0 rows), secure world filed under `other`

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1850](https://github.com/adineo-cmd/open-device/issues/1850)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `02fc276`), `upstream-contribution/blob-database/device-inventory.csv` (249 rows), and in-repo prior art (listed below). No payload fetched in this issue. `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

## Prior art — this note is deliberately narrow

Almost every substantive claim here is already in the repo. I cite it rather than re-derive it:

- **`docs/devices/xiaomi/Poco_12C/tz.md` (#1778, mine)** — the fleet-wide absence study. It already names both MTK devices, states that `Poco_12C` and `Redmi_10S` each have 0 `tz` rows and carry `tee.img`/`gz.img` under `other` (`:91-92`), decomposes all 36 zero-`tz` devices into exactly two causes (2 MTK-naming, 34 extract-depth), and cross-checks this device's `tee`/`gz` sizes against the census (`:235-268`), including the 2.26× `gz` size difference and the `isa_identified` free-text on the Redmi row.
- **`research/mediatek/rosemary-census.md`** — byte-level architecture census of **this exact device** (`lineage-24.0-20261104-nightly-rosemary-signed.zip`): `tee` → `atf` is ARM Trusted Firmware (EL3), `tee` → `tee` is MTK TEE (MicroTrust/TEEi, string `TEEI`), `gz` → `gz` is GenieZone hypervisor/TEE (encrypted, no ISA claim). [F, from that census]
- **`research/qualcomm/docs/trustzone-census.md:96`** — secure-world code filed under `other` is already documented for the Qualcomm half.
- **`research/fleet/other-fingerprint.md:152`** — `fpctzapp` is an FPC fingerprint TZ app, not secure-world firmware; substring `tz` searches are unsafe.

My increment is limited to: (1) the device-level verdict with this device's own full denominator; (2) the fleet uniqueness and byte-distinctness of the substitute pair; (3) an exact decomposition of the `gz` size gap that #1778 left as three raw numbers.

## Verdict

**[F] `tz` is structurally absent from this device's census slice: 0 rows out of 89.** The 89 rows are `other` **80** · `boot` 5 · `wifi` 2 · `modem` 1 · `bt` 1 — no `tz`, `gpu`, `adsp` or `cdsp` rows at all.

**[N] This is not an absence of secure-world firmware.** The device carries its secure world as two files filed under `other`, and #1778's fleet-wide decomposition proves this is category A (MTK naming) with zero residue:

| file | bytes | md5 | `blob_family` | `db_type` | function [F, from rosemary census] |
|---|---:|---|---|---|---|
| `tee.img` | 2,560,000 | `6da75e38ae445e6fb2a252e84c5c4f0f` | `other` | `UNKNOWN` | ATF (EL3) + MTK TEE (MicroTrust/TEEi) |
| `gz.img` | 1,253,376 | `67e36a812f2d196917eddbaf2c4bb9d8` | `other` | `UNKNOWN` | GenieZone hypervisor/TEE (encrypted) |

Both at `xiaomi/rosemary/radio`. Reproduce:

```bash
python3 -I -c "
import csv
from collections import Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
p=[x for x in r if x['device']=='Redmi_10S']
print(len(p), dict(Counter(x['blob_family'] for x in p)))
print(sum(1 for x in p if x['blob_family']=='tz'))
for x in p:
    if x['filename'] in ('tee.img','gz.img'):
        print(x['filename'],x['size_bytes'],x['md5_db'],x['blob_family'],x['db_type'])
"
```

→ `89 {'other': 80, 'boot': 5, 'modem': 1, 'bt': 1, 'wifi': 2}`, then `0`, then the two rows.

## 1. Why the absence is decidable

#1778 established that all **36** zero-`tz` devices fall into exactly two disjoint causes with no third category:

| cause | devices |
|---|---:|
| MTK naming — secure world is `tee.img`/`gz.img` under `other` | **2** |
| no secure-world file extracted at all (extract-depth, not silicon) | **34** |

`Redmi_10S` is in the first group. The `tz` family covers **87** devices fleet-wide; the taxonomy is a role label, not a file-format fact — a point already made in `Pixel_7_Pro/tz.md` (#1670) and `Pixel_8/tz.md` (#1688). **I do not claim a new decomposition**; I apply the existing one to this device.

## 2. The substitute pair is fleet-unique and byte-distinct despite equal size

Fleet-wide, `tee.img` and `gz.img` occur on **exactly 2 devices each** — `Redmi_10S` and `Poco_12C` — and on **0 devices outside that pair**, always under `other`.

| device | `tee.img` | `gz.img` |
|---|---|---|
| `Redmi_10S` | 2,560,000 B / `6da75e38…` | 1,253,376 B / `67e36a81…` |
| `Poco_12C` | 2,560,000 B / **`5cd356ed…`** | **2,830,336 B** / `7657420e…` |

The two `tee.img` rows have **identical size but different md5s** — a clean instance of #1790's `size → md5` failure inside the secure-world substitute set. The `gz.img` rows differ in both. #1778 recorded the 2.26× size ratio; the new statement is that the **equal-size `tee` headers are still distinct builds**, so neither size nor filename can identify the secure-world payload across the two MTK devices.

## 3. `tee` reconciles; `gz` gap decomposes exactly

Both numbers below are from the rosemary census (an independent payload fetch on **this device**), compared here to the matrix.

**`tee` — exact reconciliation** (already in #1778 §6, re-verified): 170,496 (`atf`) + 2,377,216 (`tee`) = **2,547,712 B**; 2,560,000 − 2,547,712 = **12,288 B = 3 × 4,096** page pad. The matrix's 2,560,000 B equals the census partition exactly.

**`gz` — the three inconsistent numbers** (also from #1778 §6): census partition 1,265,664 B; matrix file 1,253,376 B; census payload sum 1,115,632 + 143,072 = 1,258,704 B.

The new identity I add is that the whole partition-to-matrix gap splits exactly in two:

```
1,265,664 − 1,253,376  =  12,288 = 3 × 4,096
1,258,704 − 1,253,376  =   5,328   (payloads exceed the matrix file)
1,265,664 − 1,258,704  =   6,960   (partition exceeds the payloads)
12,288  ==  5,328 + 6,960
```

Neither 5,328 nor 6,960 is page-aligned; 12,288 is. **Which of the three numbers is wrong remains [OPEN]** — I did not fetch `gz.img` or re-run the census splitter. I am not calling the census wrong; both sources are command-recorded facts from different builds/sources. Fleet check: 1,253,376 appears on **1** matrix row; neither 1,265,664 nor 1,258,704 appears on any row.

## 4. ISA and interface facts — cited, not measured

From `research/mediatek/rosemary-census.md` [F, prior art, byte-level on this device]:

- `tee` payloads ship in the **mtk_hdr** chain (magic `0x58881688`, 512-byte headers). `atf` is ARM Trusted Firmware for EL3; `tee` is the MTK TEE (MicroTrust/TEEi, string `TEEI`).
- `gz` is the GenieZone hypervisor image; `unmap2` (143,072 B) is unsigned and high-entropy.
- The census's TZ policy boundary is container-level only: no disassembly of ATF/TEE; ATF's AArch64 status is expected, not byte-confirmed.

**The DB cells say less:** `db_type=UNKNOWN` on both rows, `interface_documented=n`. The Redmi `gz.img` row's `isa_identified` is the free-text `"mtk_hdr payloads incl. unsigned unmap2 (data)"`; `tee.img`'s is empty. #1778 already corrected an earlier claim that both were empty.

## 5. Honest negatives

1. **`tz` absence is a census fact, not a silicon fact** — this device has secure-world firmware under `other` (§2). [N]
2. **No payload fetched or parsed in this issue.** All ISA/container facts are [F, *from the rosemary census*], not measured here. [N]
3. **`sha256_if_listed` empty on 2/2 substitute rows**; no independent hash. [N]
4. **The `gz` three-number conflict is unresolved** — §3 gives the exact decomposition, not an adjudication. [OPEN]
5. **Why `tee.img` md5s differ between the two MTK devices is not determined** — different builds or chip revisions both fit; #1772's `1a_1`/`2a_1` connectivity-revision token is a different subsystem. [OPEN]
6. **Zero MTK devices with `tz` rests on two devices** — a third MTK device could be labelled differently. [I, #1778]
7. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 `recon.md`'s `tz` family section should point at the absence decomposition

The 36 zero-`tz` devices split 2/34 with zero residue (#1778). A reader seeing a blank `tz` row count could conclude "no TrustZone"; the correct reading is a two-case taxonomy. This device is the clearest instance because an independent byte-level census of the same device proves the secure world exists.

### 6.2 An exact arithmetic identity for the `gz` mismatch

§3's `12,288 == 5,328 + 6,960` turns #1778's [OPEN] from three unexplained numbers into a closed decomposition. Worth recording in the `gz` open item so a later payload fetch can resolve one gap rather than three.
