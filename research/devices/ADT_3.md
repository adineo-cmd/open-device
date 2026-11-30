# Device census — Google ADT-3 (`ADT_3`, `deadpool`, Amlogic S905Y2, Android TV devkit)

Issue adineo-cmd/open-device#502. Claimed `CLAIM 100milionseek 100milionseek 2026-11-30T15:42:43Z`.
Work date: 2026-11-30 (all web/GitHub queries and artifact fetches run that day).
Gate −1 verdict: **DELTA**. Gate 0 verdict: **PARTIAL**.
Deliverables: this note plus `data/fleet/ADT_3-census.csv` (sha256
`9781d4542d73edc928902d19e26deeaa5db7b756d98e39a4e9a1ef9e726c2d32`, 56 rows).

Evidence classes: `[F]` fact verified by cited command output or byte content
in this session; `[I]` inference from two or more `[F]` items; `[N]` honest
negative. All numbers come from command output in this session. No
proprietary payload is committed — the CSV carries paths, sizes, git SHA-1,
sha256 and ≤16-byte provenance samples only.

## Device chosen and why

ADT-3 is an Android-TV **developer kit** on Amlogic S905Y2, the only Amlogic
device in the upstream count set and a required non-phone class for the site's
every-device-class scope (`type=devkit`, `build_variant=atv`) `[F]`
(`site/data/device-types.csv:5`, `research/soc/per-soc-method-plans.md:116`).
The package state is `count_known`: 0 coverage-matrix rows, upstream count 8,
no per-file census `[F]`.

## Identity, hardware and SoC (issue checklist)

- Inventory: `upstream-contribution/blob-database/device-inventory.csv`
  `google,ADT_3,deadpool,Amlogic S905Y2,builds.csv,...,blob_rows_devices_sql=,
  in_count_csv=y,count_csv_total=8,extract_status_22.2=completes,...,P3` `[F]`.
- Type: `site/data/device-types.csv:5` records
  `ADT_3,devkit,atv,"deadpool, Google ADT-3 developer kit..."` `[F]`. `type`
  means hardware (devkit/reference board), `build_variant` means image (Android
  TV) `[I]`.
- Codename `deadpool`: LineageOS wiki `_data/devices/deadpool.yml` gives
  `codename: deadpool`, `vendor: Google`, `vendor_short: askey`,
  `name: ADT-3`, `type: Set top box`, `soc: Amlogic S905Y2`, `cpu: Cortex-A53`,
  `cpu_cores: 4`, `cpu_freq: 1.8 GHz`, `gpu: ARM Mali-G31 MP2`, `ram: 2 GB`,
  `storage: 8 GB`, `current_branch: 22.2`, `versions: [19.1,20,21,22.1,22.2]`
  `[S, external]` (fetched 2026-11-30 from `LineageOS/lineage_wiki`).
- Kernel tree reference: `LineageOS/android_kernel_amlogic_common_drivers`
  `arch/arm64/boot/dts/amlogic/g12a_s905y2_deadpool.dts` exists in public
  GitHub code search `[S, external]`; I did not fetch or parse the DTS.
- SoC `Amlogic S905Y2` is consistent across inventory, wiki and SDD task
  reports `[F]`/`[S, external]`; no correction found. The hardware type is
  devkit/Android-TV box, not a phone/tablet `[F]`.

## Gate −1 and prior art (RULE 0)

Searches run 2026-11-30, exact queries and hit counts recorded:

| query (excluding `adineo-cmd`) | code hits | observation |
|---|---:|---|
| `"ADT_3" "Amlogic" firmware` | 0 | no prior device-firmware census |
| `"ADT-3" LineageOS blobs` | 4 | MKmajster/ReHY320 docs, not per-file census |
| `"ADT_3" proprietary blob` | 0 | no prior blob census |
| `"S905Y2" firmware blobs` | 9 | flange/REG-Linux platform docs, not ADT-3 census |
| `"ADT_3" count.csv` | 0 | no prior count reconciliation |
| `"deadpool" "proprietary-files.txt"` | 2 | HiCo mirrors of lineage/lmodroid lists |
| `"ADT-3" "deadpool"` | 65 | device/vendor trees, wiki, posts |
| `"adt3-user 13 TTT1.230205.001"` | 66 | common ADT-3 Lineage extraction provenance |
| `"firmware.le" "deadpool"` | 19 | device/vendor manifests and mirrors |
| `"bcm43569a2.hcd"` | 30 | Broadcom BT firmware in Amlogic stacks |

Public prior art is **list-level**: LineageOS `proprietary-files.txt` and
TheMuppets `proprietary_vendor_askey_deadpool` publish paths, but no
byte-verified census, sha256 table, duplicate analysis or reconciliation of the
upstream count 8 `[I]`. Repo prior art: `research/devices/Galaxy_Tab_S5e_Wifi.md`,
`Galaxy_TabA_8.0.md`, `M5_Tablet.md` are sibling device census notes with the
same schema discipline `[F]`. Verdict **DELTA**.

## Public blob set — the census (issue checklist item 1)

Source: `TheMuppets/proprietary_vendor_askey_deadpool`, branch `lineage-24.0`,
default branch, repo size 31577 KB `[S, external]` (GitHub API 2026-11-30).
HEAD tree SHA `e46c2e86f2b050571bd39fbf2e71a93d94ab06c4`; `git ls-tree`
equivalent via GitHub recursive tree API returned `truncated:false`, 56 blob
entries `[F]`. All 56 blobs were fetched individually via GitHub git-blobs API;
every blob's byte length and recomputed SHA-1 (`blob <len>\0<bytes>`) matched
the tree entry exactly, and sha256 was computed over the bytes `[F]`.
Retrieval note: the largest blob fetch hit an `IncompleteRead` on first pass
and was retried successfully `[F]` (retrieval negative, not content finding).

Companion manifest: `LineageOS/android_device_askey_deadpool` (branch
`lineage-24.0`) `proprietary-files.txt` has 51 unique entries and
`proprietary-firmware.txt` has `bootloader.img` `[F]`. TheMuppets
`deadpool-vendor.mk` has 27 `PRODUCT_COPY_FILES` entries; it also carries
additional build/firmware blobs not in the deadpool device `proprietary-files.txt`
(e.g. Mali EGL, BCM4356 Wi-Fi bins, tee_provision, tee_hdcp) `[F]`. The device
tree lists Wi-Fi firmware by source paths under `vendor/etc/wifi/4356/...` with
destination `vendor/lib/firmware/...` `[F]`.

### Census numbers `[F]`

- Git tree: **56 blobs / 57,146,358 B**.
- Payload (`proprietary/`): **51 blobs / 55,488,162 B**.
- Root/build/firmware files: **5 blobs / 1,658,196 B** (`Android.bp`,
  `Android.mk`, `BoardConfigVendor.mk`, `deadpool-vendor.mk`,
  `radio/bootloader.img`).
- Distinct git SHA-1: **52** across all 56.
- Duplicate groups (identical sha256, identical git SHA-1):
  - `fw_bcm4356a2_ag.bin`, `fw_bcm4356a2_ag_apsta.bin`,
    `fw_bcm4356a2_ag_p2p.bin` — **3 files, 583,136 B each, 0 B unique
    incremental size** (same sha256 `81f200505e1ccad7...`).
  - `bgroupcert.dat`, `zgpriv.dat`, `zgpriv_protected.dat` — **3 files, 0 B
    each, empty** placeholders (git blob `e69de29bb2...`).

Magic probe (first 16 bytes / class): **20 ELF, 20 text, 13 raw, 3 empty**
`[F]`. Largest payload is `DeadpoolService.apk` 34,012,838 B; largest native
blob is `vendor/lib/egl/libGLES_mali.so` 13,769,824 B `[F]`.

### Rough mechanical family tags `[I]`

Rule-based first-match tags (not a semantic claim): `tz_drm_tee` 36 / 4,746,418
B, `other` 8 / 35,166,593 B, `bt_wifi` 6 / 1,805,327 B, `gpu` 1 / 13,769,824 B.
`other` is dominated by `DeadpoolService.apk` (34,012,838 B) and ODM PQ/firmware
data `[F]`/`[I]`. `bt_wifi` includes BCM43569A2 BT HCD and BCM4356 Wi-Fi
firmware/NVRAM; the three Wi-Fi bin duplicates are the same file shipped under
three names `[F]`.

## Upstream count 8 — reconciliation (issue checklist item 1) `[F]`/`[I]`

Upstream records say `count_csv_total=8`, `extract_status_22.2=completes`,
`blob_rows_devices_sql` empty, `sizes.csv` none `[F]` (inventory +
`site/data/upstream-counts.csv`). The public LineageOS/TheMuppets deadpool
device+vendor package exposes **51 proprietary payload files** in the tree and
**51 entries** in the device `proprietary-files.txt` `[F]`. The upstream count 8
cannot be reconciled to the public per-file manifest by a simple subset without
the upstream per-file list; upstream per-file sizes/names for ADT_3 are not
present in the coverage matrix or sizes CSV `[N]`.

This is therefore reported as an **honest delta**, not a silent replacement:
`8` is the upstream/lab count artifact; `51 payload / 56 tree blobs` is the
public TheMuppets lineage-24.0 census `[F]`. I make no claim that 51 is "the"
correct upstream count because the two counts may measure different artifact
classes/provenance chains `[N]`.

## RULE 1 findings (recorded, not applied outside file wall) `[F]`

- `upstream-contribution/blob-database/device-inventory.csv` and
  `site/data/upstream-counts.csv` record `count_csv_total=8` while the public
  vendor tree has 51 proprietary payload blobs. Shared file; not edited here.
- `site/data/device-types.csv` already correctly records
  `ADT_3,devkit,atv,...` `[F]`; no type correction needed.
- `docs/REPO-STATE-MAP.md` is lead-owned and was not edited for this issue.

## Honest negatives `[N]`

- No byte-identical local payload check was performed against `data-fetch/`
  because no `data-fetch/` directory is present in this workspace.
- No proprietary payload bytes were committed; the CSV carries hashes/sizes and
  ≤16-byte samples only.
- No disassembly, ISA claim, or container parse of Mali/TEE/Wi-Fi/BT/DRM blobs.
- I did not fetch the full SM1/G12 common vendor trees to prove every
  non-deadpool shared dependency; the 5/51 overlap with sm1-common lineage-22.2
  is a manifest-level observation only `[F]`.
- The empty PlayReady `.dat` files are recorded as empty git blobs; I make no
  claim about device provisioning behavior.

## Verification

```bash
python3 -I - <<'PY'
import csv,hashlib
rows=list(csv.DictReader(open('data/fleet/ADT_3-census.csv')))
print(len(rows),sum(int(r['size']) for r in rows))
print(hashlib.sha256(open('data/fleet/ADT_3-census.csv','rb').read()).hexdigest())
PY
```

Expected: `56 57146358 9781d4542d73edc928902d19e26deeaa5db7b756d98e39a4e9a1ef9e726c2d32`.
