# google Pixel_6A — `cdsp` family status (0 rows — VERIFIED ABSENT, structurally: all 14 Tensor devices have zero cdsp rows)

Analysis date: 2026-11-30. Analyst: OC-2 / 100milionseek-2 (issue #1639).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), `device-inventory.csv`. The verified-absence method comes from
`docs/devices/sony/Xperia_10_IV/cdsp.md` (#1909); the Tensor device set is
published for boot/tz in `docs/devices/google/Pixel_8/boot.md:107-109` and
`Pixel_7_Pro/boot.md:167`; the opposite (capture-gap) verdict is
`docs/devices/oneplus/Nord_200/cdsp.md` (#1387). All are cited, not re-derived.
No payload was fetched or read; every number is command output.

**Verdict: `cdsp` is VERIFIED ABSENT — 0 rows in a 37-row / 321,235,073-B
device slice; structurally absent, not a capture-scope gap.** All **14** Tensor
devices in the corpus have 0 cdsp rows, and bluejay carries neither a
`cdsp`-named filename nor a `db_type=COMPUTE` row — `COMPUTE` is a cdsp-only
label (880 of 880 occurrences). This is the opposite class from #1387's
Nord_200, where a Qualcomm DT proved a CDSP and only the capture was missing.

## 1. Device and census scope

| fact | value | source (access date) |
|---|---|---|
| device | Pixel 6a; codename **`bluejay`** | `device-inventory.csv` (`build_codename=bluejay`) |
| SoC | **Google Tensor GS101** | `device-inventory.csv` (`soc`), `soc_source=builds.csv` |
| device census | **37 rows / 321,235,073 B** in 5 families | `coverage-matrix.csv`; `device-inventory.csv` (`blob_rows_devices_sql=37`, `total_bytes_devices_sql=321235073`) |
| family split | `other` 25, `boot` 8, `modem` 2, `tz` 1, `wifi` 1, **`cdsp` 0** | `coverage-matrix.csv` |
| extract status | `extract_status_22.2=completes` | `device-inventory.csv` |
| prior device notes | **none** — no `docs/devices/**/Pixel_6A/` note | `git log --all -- <path>` -> 0 |
| prior Pixel_6A analysis | boot/tz only (`Pixel_8/boot.md`, `Pixel_7_Pro/tz.md`, `Pixel_Fold/boot.md`) | `grep Pixel_6A\|bluejay docs research` -> 15 hits, 0 cdsp |

The 37-row / 5-family shape matches Pixel_6/`oriole` (#1633) exactly — same
GS101 generation, same capture scope, and the same zero cdsp result. That is a
useful same-generation control: the absence is not a bluejay-specific extract
failure.

## 2. The three negatives

**(a) No cdsp rows.** `cdsp` count is **0**; no `cdsp.mdt`, `cdsp.bNN`,
`cdspr.jsn`, or any filename containing `cdsp` or `turing` [F].

**(b) No `COMPUTE` rows.** The corpus has **880** `db_type=COMPUTE` rows and
**all 880 are `cdsp`** [F] — it is a cdsp-only label, as `research/fleet/other-gpu-compute.md`
established. bluejay's `db_type` set is `UNKNOWN` 11, `AUDIOAMP` 10, `BOOT` 4,
`TOUCHSCREEN` 4, `SECURITY` 2, and one each of `UEFIBOOT`, `DTB`,
`CELL_WIFI_GPS_BLUETOOTH`, `AVB`, `NFC`, `WIFI_BLUETOOTH` — **zero `COMPUTE`**
[F]. This is the #1909 absence signature.

**(c) No `modem/image/` path.** bluejay's 7 `db_path` trees are `radio` 13,
`vendor/firmware` 18, `vendor/firmware/dauntless` 3, `vendor/etc/chre` 1,
`vendor/firmware/google` 1, and **`modem/images/g5123b-145971-250328-B-13284995`**
1 [F]. The plural `modem/images` holds `modem.bin` (103,608,736 B); the singular
`modem/image/` used by all 63 cdsp devices (#1387) does not occur [F].

## 3. Why this is structural absence, not a capture gap

#1387 classified Nord_200's 0-row cdsp family as a **capture-scope gap** because
three facts converged: the platform DT declared a CDSP, all 63 corpus cdsp
devices sat under `modem/image`, and dre had no `modem/image` capture. Two of
those facts do not hold here:

| discriminator | Nord_200 / `dre` (#1387) | **Pixel_6A / `bluejay`** |
|---|---|---|
| SoC vendor | Qualcomm SM4350 | **Google Tensor GS101** |
| platform cdsp DT node | `qcom,cdsp-loader`, `firmware-name = "cdsp"` | no Qualcomm DT to cite |
| same-generation cdsp rows | `denver` (same SM4350/holi): 12 rows | **all 14 Tensor devices: 0 rows** |
| `modem/image/` capture | absent | **absent** (only plural `modem/images`) |
| verdict | capture-scope gap | **structural absence** |

The key discriminator is the second row of the verdict table in the sense that
there is no Qualcomm CDSP subsystem on a Tensor SoC to be "missing from the
capture". A 14/14 device-class zero with no counter-example is the corpus's
structural-absence signature. I also note that **all 11 devices with
`modem/image` but no cdsp are Tensor Pixels** (#1387) — now explained by this
same structural fact rather than by extraction.

## 4. The 14-Tensor law

`device-inventory.csv` has **14** devices with `soc` containing `Tensor` [F].
The reproduce block below prints the exact sorted set from the CSV; I do not
hand-type a roster here, because an earlier draft of this note did so and
produced 15 names — a discrepancy that command output resolved in favour of
14. **All 14 have 0 cdsp rows** [F]. This is the first cdsp-specific
enumeration of the Tensor class; `Pixel_8/boot.md:107-109` already establishes
the same class identity for boot/tz.

## 5. Verdict table

| question | answer | class |
|---|---|---|
| cdsp rows | **0** | [F] |
| cdsp-named filenames | **0** | [F] |
| `db_type=COMPUTE` rows | **0** (880/880 corpus COMPUTE rows are cdsp) | [F] |
| `modem/image/` path | **0** (plural `modem/images` only) | [F] |
| Tensor devices with cdsp | **0 of 14** | [F] |
| same-generation control | Pixel_6/`oriole`: 0 cdsp in an identical 37-row / 5-family slice | [F] |
| extract status | `completes` | [F] |
| verdict | **structural absence** | [I], from §3 |
| Qualcomm `qcom,cdsp-loader` | `[N]` — not applicable, Tensor SoC | [N] |
| payload internals | `[N]` — no cdsp payload exists | [N] |

## 6. Honest negatives

1. **No payload was read.** There is no cdsp payload in this device's census
   to read; no ELF header, phdr count or segment sizes are claimed.
2. **No DSP-of-any-kind claim.** Google Tensor may contain other DSP blocks;
   this note concerns only the corpus `cdsp` family. I do not claim the silicon
   has no DSP.
3. **No Qualcomm DT proof.** The `qcom,cdsp-loader` reasoning from #1387 and
   #1603 does not apply to a Tensor SoC and is not reused.
4. **The structural-absence class is `[I]`**, inferred from a 14/14 corpus
   pattern plus three negatives — not from a vendor statement.
5. **No bluejay manifest fetched.** The oriole manifest cited from #1633 is
   same-generation context, not bluejay-specific evidence.
6. **`modem.bin` is not cdsp.** It is `db_type=UNKNOWN` in the plural
   `modem/images` directory; I do not reclassify it as a DSP image.
7. **Web coverage is empty.** All four GitHub code queries returned 0; no
   third-party bluejay cdsp analysis was found. Recorded in SEARCH.

## 7. Rule 1 pass

| file | before | after |
|---|---|---|
| `docs/devices/google/Pixel_6A/cdsp.md` | absent | created (this note) |
| `docs/devices/google/Pixel_6/other.md` | #1633 | unchanged (same-generation context cited) |
| `Pixel_8/boot.md`, `Pixel_7_Pro/boot.md`, `Pixel_7_Pro/tz.md` | own Tensor device sets | unchanged |
| `sony/Xperia_10_IV/cdsp.md` (#1909) | owns absence method | unchanged |
| `docs/devices/oneplus/Nord_200/cdsp.md` (#1387) | owns capture-gap verdict | unchanged (contrasted) |
| `docs/REPO-STATE-MAP.md` | no Pixel_6A cdsp row | unchanged |

No stale count, dangling link or broken reference found. No CORRECTIONS row:
all cited claims are confirmed; the Tensor structural-absence class is an
addition. The #1387 statement that the 11 `modem/image`-without-cdsp devices
are Tensor Pixels is confirmed and now explained.

## 8. Reproduce

Every command below was run on 2026-11-30 and exits 0.

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
inv=list(csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv')))
d=[r for r in rows if r['device']=='Pixel_6A']
print('rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d))
print('families',dict(Counter(r['blob_family'] for r in d)))
print('cdsp rows',sum(1 for r in d if r['blob_family']=='cdsp'))
print('cdsp/turing filenames',[r['filename'] for r in d if 'cdsp' in r['filename'].lower() or 'turing' in r['filename'].lower()])
print('COMPUTE rows',sum(1 for r in d if r['db_type']=='COMPUTE'))
print('db_types',dict(Counter(r['db_type'] for r in d)))
print('paths',dict(Counter(r['db_path'] for r in d)))
allc=[r for r in rows if r['db_type']=='COMPUTE']
print('corpus COMPUTE',len(allc),'cdsp among them',sum(1 for r in allc if r['blob_family']=='cdsp'))
tensor=sorted({x['model'] for x in inv if 'Tensor' in (x.get('soc') or '')})
print('Tensor device count',len(tensor)); print('Tensor set',tensor)
cdsp_devs={r['device'] for r in rows if r['blob_family']=='cdsp'}
print('Tensor with cdsp',sorted(set(tensor)&cdsp_devs))
mi={r['device'] for r in rows if 'modem/image' in r['db_path']}
print('cdsp devices',len(cdsp_devs),'with modem/image',len(cdsp_devs&mi))
print('modem/image no cdsp',len(mi-cdsp_devs))
for x in inv:
    if x.get('model')=='Pixel_6A':
        print('inv',x['vendor'],x['model'],x['build_codename'],x['soc'],x['blob_rows_devices_sql'],x['total_bytes_devices_sql'],x['extract_status_22.2'])
print('CSV rows',len(rows))"
```

```bash
git log --all --oneline -- 'docs/devices/**/Pixel_6A/*.md'
grep -rn 'Pixel_6A\|bluejay' docs/devices/ research/ --include=*.md | grep -i cdsp | wc -l
```

The final `grep` returns **nonzero after this note is written**, because this
note names cdsp for this device. The **pre-edit** result was **0**, recorded in
the SEARCH comment; the difference is the note itself, not prior art.

## Sources

| claim | source | access |
|---|---|---|
| 37 device rows / 321,235,073 B; 5-family split with cdsp 0; zero cdsp/turing filenames; zero COMPUTE; 7 `db_path` trees incl. plural `modem/images`; 880/880 COMPUTE rows are cdsp; 14 Tensor devices all with 0 cdsp; 63/63 cdsp devices under `modem/image`; 11 `modem/image`-without-cdsp devices; 33,917-row CSV | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-30 |
| `bluejay` codename, Tensor GS101 SoC, 37-row / 321,235,073-B inventory, `extract_status_22.2=completes`, Tensor device set | `upstream-contribution/blob-database/device-inventory.csv` | 2026-11-30 |
| Verified-absence method and `COMPUTE` label meaning | `docs/devices/sony/Xperia_10_IV/cdsp.md` (#1909), `research/fleet/other-gpu-compute.md` | 2026-11-30 |
| Tensor device-set identity for boot/tz | `docs/devices/google/Pixel_8/boot.md:107-109`, `Pixel_7_Pro/boot.md:167`, `Pixel_Fold/boot.md:85` | 2026-11-30 |
| Opposite capture-gap verdict and `modem/image` rule | `docs/devices/oneplus/Nord_200/cdsp.md` (#1387) | 2026-11-30 |
| Same-generation 37-row / 5-family control | `docs/devices/google/Pixel_6/other.md` (#1633) | 2026-11-30 |
| GitHub code searches (4) | recorded verbatim in issue #1639 SEARCH comment | 2026-11-30 |
