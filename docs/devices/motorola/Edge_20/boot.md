# motorola Edge_20 — `boot` family status (3 rows — the AVB triple, present)

Analysis date: 2026-11-28. Analyst: OC-2 / 100milionseek-2 (issue #925).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data
rows), `device-inventory.csv`, the public `/e/OS` install documentation for
`berlin` (fetched 2026-11-28), and the in-repo sibling
`docs/devices/motorola/Edge_2021/boot.md`. No payload was fetched or read;
every number below is command output or a recorded URL fetch.

**Verdict: PRESENT — the standard Android Verified Boot triple**
(`boot.img` + `dtbo.img` + `vbmeta.img`) at `motorola/berlin/radio`. All three
files are at **modal corpus sizes** and all three md5s are **unique in the
corpus** and **unique to this device**. The device-specific flash flow is
corroborated by `/e/OS`'s berlin install doc, which also names a
`vendor_boot.img` that the corpus does not capture.

## 1. Device identity and census scope

| fact | value | source (access date) |
|---|---|---|
| device | Edge_20 | `device-inventory.csv` (`model`), `coverage-matrix.csv` |
| codename | **`berlin`** | `device-inventory.csv` (`build_codename=berlin`); all 31 `db_path` values start `motorola/berlin/` |
| SoC | Qualcomm SM7325 Snapdragon 778G 5G | `device-inventory.csv` |
| firmware build | `berlin_global-user 13 T1RGS33.135-109-9-29 695e0-d4b251 release-keys`, RETAIL | `LineageOS/android_device_motorola_berlin` `proprietary-firmware.txt` (2026-11-28) |
| device census | 31 rows / 139,626,681 B in 6 families | `coverage-matrix.csv`; see `docs/devices/motorola/Edge_20/tz.md` (#931) |
| boot-family rows | **3** — `boot` 1, `dtbo` 1, `vbmeta` 1 | `coverage-matrix.csv` |
| existing device notes | `gpu.md` (5,918 B), `tz.md` (12,958 B); **no `boot.md`** | `ls docs/devices/motorola/Edge_20/` (2026-11-28) |

The codename distinction matters: Edge_2021 is `berlna`, Edge_20 is **`berlin`**.
Both are SM7325 devices with the same three boot images at the same sizes, but
different per-build contents (§3).

## 2. The three rows

All fields verified by command output [F]:

| file | bytes | md5 (prefix) | `db_type` | path | priority | `interface_documented` | `isa_identified` |
|---|---:|---|---|---|---|---|---|
| `boot.img` | **100,663,296** (96 MiB) | `1b713bfa708c…` | `BOOT` | `motorola/berlin/radio` | P3 | `n` | blank |
| `dtbo.img` | **25,165,824** (24 MiB) | `14b95f35acae…` | `DTB` | `motorola/berlin/radio` | P3 | `n` | blank |
| `vbmeta.img` | **8,192** (8 KiB) | `f213b38de6cd…` | `AVB` | `motorola/berlin/radio` | P3 | `n` | blank |

No other file in the device's 31 rows belongs to the boot family. The radio
directory also holds `bluetooth.img` (family `bt`); that is outside this note's
scope and is cited, not re-analysed.

## 3. Sizes are corpus constants; contents are per-build

| file | corpus rows | this size's rows | modal? | devices at this size | this md5's corpus count |
|---|---:|---:|---|---:|---:|
| `boot.img` | 125 | **53 / 125** at 100,663,296 | yes | 53 | **1** |
| `dtbo.img` | 118 | **72 / 118** at 25,165,824 | yes | 72 | **1** |
| `vbmeta.img` | 115 | **94 / 115** at 8,192 | yes | 93 | **1** |

The modal sizes and the row counts are already established in
`docs/devices/motorola/Edge_2021/boot.md` (53 / 72 / 94); I reproduce them and
add the **device-specific md5 result**: each of Edge_20's three md5s occurs
exactly **once** across all 33,917 rows, and none is shared with `berlna` or
any other device [F]. That is the concrete difference between the two siblings:
identical partition magnitudes, wholly distinct per-build contents.

This follows the corpus's boot-size law — `size_bytes` records the flash
partition capacity, not the compressed payload length. A row-count ranking by
bytes therefore weights an almost-empty partition the same as a full one.

## 4. Container layout and interface facts — cited, not re-derived

The AOSP format contracts are public and device-agnostic, and the sibling note
already explains them in detail. I cite rather than repeat:

| file | format contract | source |
|---|---|---|
| `boot.img` | Android boot image: header + kernel + ramdisk; v3/v4 era for an Android 11 launch device | `Edge_2021/boot.md` §"Container layout"; AOSP boot-image spec |
| `dtbo.img` | `dt_table` header + per-entry offset/size/id (device-tree overlays) | same |
| `vbmeta.img` | `AvbVBMetaImageHeader` + RSA auth + hash descriptors chaining boot/dtbo/system | same |

**Device-specific interface evidence.** The `/e/OS` install documentation for
`berlin` (https://doc.e.foundation/devices/berlin/install, 24,421 B, fetched
2026-11-28) lists `dtbo.img`, `vendor_boot.img` and `vbmeta.img` among the
images in its eRecovery zip and documents the vbmeta rename convention
(`vbmeta-e-x.y-aX-YYYYMMDD…img` → `vbmeta.img`) [F]. This is strong evidence
that these are **fastboot-flashed partitions**, not filesystem payloads — the
same conclusion the sibling note reaches from AOSP contracts alone, here
corroborated for this exact device.

**ISA**: the boot image embeds the AArch64 kernel, but that cannot be proven
from metadata. The SoC is SM7325 (AArch64), making AArch64 the only plausible
value, but it stays `[OPEN]` until a payload is available. This matches every
boot row's blank `isa_identified` [N].

## 5. Scope gap: `vendor_boot.img`

`/e/OS` explicitly flashes `vendor_boot.img` on berlin, but the corpus has
**0** `vendor_boot` rows for Edge_20 — and **0** across all 33,917 rows [F].
This is a bounded **census scope gap**, not evidence that the partition is
absent on the device. The corpus captures the AVB triple and the separately
flashed boot-chain pieces it extracts, but not the vendor boot image.

This is the same class of finding as `Edge_20/tz.md` (#931): the upstream
extract determines what the census can see. Here I can state the gap precisely
because a device-specific public install doc names the missing image.

## 6. Verdict table

| question | answer | class |
|---|---|---|
| boot family present | **yes**, 3 rows / 125,837,312 B | [F] |
| sizes | all three modal corpus-wide | [F] |
| md5s | all three corpus-unique and device-unique | [F] |
| container layout | AOSP boot/dtbo/AVB, cited from sibling note | [F], cited |
| flashed-partition interface | corroborated for berlin by `/e/OS` install doc | [F] |
| kernel ISA | `[OPEN]` — metadata cannot prove | [N] |
| `vendor_boot.img` | 0 corpus rows despite public flash flow | [F] scope gap |
| payload internals | `[OPEN]` — no payload read | [N] |

## 7. Honest negatives

1. **No payload was read.** No boot, dtbo or vbmeta image was fetched. Header
   version, page size, kernel/ramdisk split, dtbo entry count and vbmeta
   descriptors are all `[OPEN]`.
2. **No GKI determination.** Whether this device ships GKI 2.0 or a legacy
   boot image is unknown; the matrix records no kernel version for boot rows.
3. **ISA is `[OPEN]`.** AArch64 is inferred from the SoC, not proven from bytes.
4. **`vendor_boot.img` is a census gap, not a device absence.** I did not
   retrieve a factory flashfile or inspect the device.
5. **`berlin` ≠ `berlna`.** Same sizes and SoC, different md5s and different
   firmware builds; not merged.
6. **The `/e/OS` doc describes a custom-ROM install flow**, not the factory
   image. It proves the images are flashed in that flow; it does not prove the
   factory partition contents.
7. **Prior-art format reasoning is cited, not independently re-derived.**
   `Edge_2021/boot.md` owns the AOSP contract analysis and the corpus
   magnitude counts.

## 8. Rule 1 pass

| file | before | after |
|---|---|---|
| `docs/devices/motorola/Edge_20/boot.md` | absent | created (this note) |
| `docs/REPO-STATE-MAP.md` | unchanged | no row for Edge_20 boot; nothing stale to fix |
| `docs/devices/motorola/Edge_20/tz.md` | unchanged | cited, not edited |

No stale count, dangling link or broken reference was found. No CORRECTIONS row
is warranted: nothing here contradicts a prior claim.

## 9. Reproduce

Every command below was run on 2026-11-28 and exits 0.

```bash
python3 -I -c "
import csv
from collections import Counter
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
d=[r for r in rows if r['device']=='Edge_20' and r['blob_family']=='boot']
print('boot rows',len(d),'bytes',sum(int(r['size_bytes']) for r in d))
for r in d:
    f=r['filename']; allr=[x for x in rows if x['filename']==f]
    sz=Counter(int(x['size_bytes']) for x in allr); s=int(r['size_bytes'])
    print('%-10s bytes=%-11d md5=%-12s type=%-5s path=%s'%(f,s,r['md5_db'][:12],r['db_type'],r['db_path']))
    print('   corpus rows=%d  size rows=%d/%d  modal=%s  devices_at_size=%d  md5_count=%d'%(len(allr),sz[s],len(allr),sz[s]==max(sz.values()),len({x['device'] for x in allr if int(x['size_bytes'])==s}),sum(1 for x in rows if x['md5_db']==r['md5_db'])))
print('vendor_boot rows Edge_20',sum(1 for r in rows if r['device']=='Edge_20' and 'vendor_boot' in r['filename']))
print('vendor_boot rows corpus',sum(1 for r in rows if 'vendor_boot' in r['filename']))"
```

```bash
python3 -I -c "
import csv
inv=list(csv.DictReader(open('upstream-contribution/blob-database/device-inventory.csv')))
for x in inv:
    if x.get('model') in ('Edge_20','Edge_2021'):
        print(x['model'],x['build_codename'],x['soc'],x.get('blob_rows_devices_sql'))"
```

```bash
python3 -I -c "
import urllib.request,re
u='https://doc.e.foundation/devices/berlin/install'
t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-device'}),timeout=60).read().decode()
p=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t))
print('bytes',len(t.encode()))
for term in ('berlin','dtbo.img','vendor_boot.img','vbmeta.img','fastboot flash'):
    i=p.lower().find(term.lower())
    print('%-18s %s'%(term,'found' if i>=0 else 'NOT FOUND'))
    if i>=0: print('   ',p[max(0,i-70):i+130])"
```

## Sources

| claim | source | access |
|---|---|---|
| 3 boot rows, sizes, md5 prefixes, paths, `db_type`, priority, `interface_documented`, `isa_identified`; 31-row device census | `upstream-contribution/blob-database/coverage-matrix.csv` | 2026-11-28 |
| 125/118/115 corpus rows per filename; 53/72/94 modal counts; 93 devices at 8 KiB; all md5s count 1; 0 `vendor_boot` rows | same CSV | 2026-11-28 |
| `berlin` codename, SM7325 SoC, 31-row inventory count | `upstream-contribution/blob-database/device-inventory.csv` | 2026-11-28 |
| Build ID `T1RGS33.135-109-9-29`, RETAIL variant | `LineageOS/android_device_motorola_berlin` lineage-22.2 `proprietary-firmware.txt` | 2026-11-28 |
| `dtbo.img`, `vendor_boot.img`, `vbmeta.img` flashed; vbmeta rename convention | `/e/OS` berlin install doc (`doc.e.foundation/devices/berlin/install`, 24,421 B) | 2026-11-28 |
| AOSP boot/dtbo/AVB format contracts; 53/72/94 corpus magnitudes | `docs/devices/motorola/Edge_2021/boot.md` (issue #916) | 2026-11-28 |
| Edge_20 among the 53 devices at 96 MiB | `docs/devices/oneplus/OnePlus_7/boot.md:80` | 2026-11-28 |
| Sibling note cited at two lines | `research/soc/Qualcomm-SM7325-Snapdragon-778G-soc.md:578,1478` | 2026-11-28 |
| No prior `boot.md` for Edge_20 | `ls docs/devices/motorola/Edge_20/`; `git log --all --oneline -- <path>` -> 0 commits | 2026-11-28 |
| GitHub code searches (4) and web search | recorded verbatim in issue #925 SEARCH comment | 2026-11-28 |
