# xiaomi Redmi_Note_7_Pro — `tz` family: verified absent (0 rows), the middle node of a three-device depth control

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1886](https://github.com/adineo-cmd/open-device/issues/1886)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `88379a7`) and in-repo prior art cited below. No payload fetched; `websearch` HTTP 402.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

## Prior art — cited, not re-derived

- **`Poco_12C/tz.md` (#1778, mine)** — the fleet-wide absence study: **36** zero-`tz` devices split 2 (MTK naming) / 34 (no secure-world file extracted), cause C (partial chain without `tz`) **empty**, 200-row threshold (0/36 exceed it), and the `OnePlus_8`/`OnePlus_8T` same-device depth proof. This device is listed by name (10 rows) among the 34.
- **`Redmi_8/tz.md` (#1868, mine)** — the sibling's absence study: `Redmi_8` has the corpus-minimum 5 filenames; this device and `Mi_10T_5G` are the two deeper same-generation controls that share 5/5 boot names and add GPU/modem/adsp files but no secure-world file; extraction order [I].
- **`Redmi_Note_7_Pro/boot.md` (#1880, mine)** — this device's 10 rows / 4 families, no duplicates, and the 0/5 md5 overlap with `Redmi_8`.
- **`research/qualcomm/docs/trustzone-census.md:96`** — secure-world code under `other`; **`research/fleet/other-fingerprint.md:152`** — `fpctzapp` is a fingerprint TZ app, not secure-world firmware.
- **`a7xx_catalog.c` binding from #1874** — `.zapfw` names GPU shader ZAP MDTs, not TrustZone images.

## Verdict

**[F] `tz` absent: 0 rows out of 10.** The device's 10 rows are `boot` 5 · `gpu` 3 · `modem` 1 · `other` 1. No filename belongs to the 9-file Qualcomm secure-world chain (`abl`, `xbl`, `tz`, `hyp`, `keymaster`, `cmnlib`, `cmnlib64`, `devcfg`, `uefisecapp`) or the MTK pair (`tee.img`, `gz.img`). #1778's **cause B** applies with zero residue.

**[N] Census-depth fact, not a silicon claim.** The hardware may have a secure world; this extract did not reach it.

## 1. The 10 filenames

```
a612_rgmu.bin (gpu)      a612_zap.mdt (gpu)     a630_sqe.fw (gpu)
boot.img (boot)          dtbo.img (boot)        recovery.img (boot)
unsparse_super_empty.img (boot)  vbmeta.img (boot)
ipa_fws.mdt (modem)      tas2563_uCDSP.bin (other)
```

`isa_identified` and `sha256_if_listed` are empty on **10/10** rows. The device ranks 3rd-shallowest by distinct filename count (10), behind `Redmi_8` (5) and `Mi_10T_5G` (9) — a shallow extract, consistent with #1778's threshold result.

```bash
python3 -I -c "
import csv
from collections import Counter
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
p=[x for x in r if x['device']=='Redmi_Note_7_Pro']
print(len(p),dict(Counter(x['blob_family'] for x in p)))
print(sum(1 for x in p if x['blob_family']=='tz'))
print(sorted(x['filename'] for x in p))
"
```

→ `10 {'boot': 5, 'gpu': 3, 'modem': 1, 'other': 1}`, `0`, then the list above

## 2. The triangulated depth control

#1868 compared `Redmi_8` (5 names) against two deeper controls. Here I compare all three pairwise:

| pair | names | shared | deeper-only files |
|---|---:|---:|---|
| `Redmi_8` ↔ `Redmi_Note_7_Pro` | 5 / 10 | **5** | `a612_rgmu.bin`, `a612_zap.mdt`, `a630_sqe.fw` (gpu), `ipa_fws.mdt` (modem), `tas2563_uCDSP.bin` (other) |
| `Redmi_8` ↔ `Mi_10T_5G` | 5 / 9 | **5** | 4 × `misound_*` (adsp) |
| `Redmi_Note_7_Pro` ↔ `Mi_10T_5G` | 10 / 9 | **5** | 4 × `misound_*` (adsp) from the latter; the GPU/modem/audio set is **not** shared |

All three are #1778 cause-B zero-`tz` devices. All three share **exactly the same 5 boot filenames**, yet their deeper extras are **disjoint** — GPU/modem/audio on one Xiaomi sibling, adsp on the other. [I] Extraction depth is slice-specific: the two sibling branches diverge after the boot set, and **neither reaches a secure-world file**. This is a stronger form of #1868's order argument without claiming a documented extractor policy.

## 3. Two false-positive guards

1. **`a612_zap.mdt` (6,860 B, `gpu`) is a GPU shader ZAP** — the same class as `a740_zap.mdt`, which mainline binds via the `.zapfw` field in `a7xx_catalog.c` (#1874). It is **not** a TrustZone image. It occurs on **1 device / 1 md5** fleet-wide (corpus-unique). A reader equating "ZAP" with "secure" would misread the absence verdict.
2. **`fpctzapp`** in the fingerprint family is a **fingerprint TZ app**, not secure-world firmware (`other-fingerprint.md:152`). A `tz` substring search over filenames would be unsafe either way.

Neither false positive is present in this device's 10 names; both guards matter for any future re-extract that might add such files.

## 4. Honest negatives

1. **`tz` absence is a census fact, not a silicon fact** — no claim about hardware TrustZone. [N]
2. **No payload fetched or parsed.** All md5s are DB column values; `isa_identified` and `sha256_if_listed` empty on **10/10**. No container/ISA statement. [N]
3. **No Qualcomm or MTK secure-world file under any name** is in this slice, so no alternative container can be described. [N]
4. **The extraction order in §2 is an inference** from three sibling slices, not documented extractor behaviour. [I]
5. **Why the two siblings' deeper extras diverge is unresolved** — different nightlies, vendor build configs or package sources all fit; not tested here. [OPEN]
6. **Web search unavailable** (HTTP 402); no claim depends on it. [N]

## 5. Corrections for the lead (Rule 1 — not applied)

### 5.1 Use the three-device Xiaomi triangle as the depth exemplar

#1778's 34 cause-B devices are a list; #1868 introduced the depth pair; adding this device gives a **triangle** with identical 5-name boot sets and disjoint deeper extras but no secure-world file on any node. That is the clearest available evidence that blank `tz` counts in shallow Xiaomi extracts are coverage artifacts. Worth a cross-reference from `recon.md`'s `tz` section.

### 5.2 `zapfw` needs a standing disambiguation note

GPU ZAP MDT/MBN files (`a612_zap.mdt`, `a740_zap.mdt`, `gen70900_zap.mbn`) are shader firmware, not TrustZone. Given that `tz` searches are already guarded against `fpctzapp`, a one-line `zapfw` guard in `recon.md` would prevent the opposite error — mistaking a GPU ZAP for a secure-world image in an otherwise zero-`tz` device.
