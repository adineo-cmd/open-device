# Device census — Samsung Galaxy Tab S5e Wi-Fi (`Galaxy_Tab_S5e_Wifi`, `gts4lvwifi`, SM-T720/SM-T720N)

Issue adineo-cmd/open-device#507. Claimed `CLAIM OC-4 opencode-provider-4 2026-11-29T06:53:00Z`.
Work date: 2026-11-29 (all web/GitHub queries run that day; all artifact fetches that day).
Gate -1 verdict: **DELTA** (no device census exists; public LineageOS 22.2 manifest is list-only prior art).
Gate 0 verdict: **DELTA** (no published per-file census; public device/vendor trees are cited, not rebuilt).
Deliverables: this note plus `data/fleet/Galaxy_Tab_S5e_Wifi-census.csv` (sha256
`f5cfb6055b41e65d41298d8d1350a4106f0755a42fc36969c19f2e3aab58cfa2`, 33 rows).

Evidence classes used below: `[F]` fact verified by the cited command output or
byte content; `[I]` inference from two or more `[F]` items; `[H]` hypothesis,
not proven here; `[N]` honest negative. All numbers come from command output in
this session. No proprietary payload is committed — the CSV carries sizes,
sha256 values and ≤16-byte provenance samples only.

## Device chosen and why

Non-phone tablet required for the site's every-device-class scope. Package state
was `count_known`: 0 coverage-matrix rows, upstream count 16, no per-file census
anywhere. The 22.2 LineageOS vendor tree is publicly reachable and carries a
small enough blob set (33 files, one ~3.5 MB WiFi DSP image) to census in full,
making the 16-vs-29 count gap directly resolvable. `[F]`

## Identity, hardware and SoC (issue checklist items 2 and 3)

- Codename confirmation from the inventory: `upstream-contribution/blob-database/device-inventory.csv:154`
  `samsung,Galaxy_Tab_S5e_Wifi,gts4lvwifi,...,y,16,n,...,P3,,builds.csv|count.csv|devices.sql.bz2`;
  `site/data/device-types.csv:50`
  `Galaxy_Tab_S5e_Wifi,tablet,mobile,"gts4lvwifi, Samsung Galaxy Tab S5e WiFi"`.
  `[F]`
- External confirmation: `LineageOS/lineage_wiki` `_data/devices/gts4lvwifi.yml`
  (SHA `662703d89fcf6df89a1e4c548310bb15c38e0dbe`, fetched 2026-11-29) —
  `codename: gts4lvwifi`, `models: [SM-T720, SM-T720N]`, `name: Galaxy Tab S5e (Wi-Fi)`,
  `vendor: Samsung`, `type: tablet`, `release: 2019`, `current_branch: 22.2`. `[F]`
- `type=tablet` — hardware fact: 10.5" 1600×2560 Super AMOLED slate, 7040 mAh
  battery; LineageOS wiki YAML `type: tablet`. Confirmed. `[F]`
- `build_variant=mobile` — image fact: the wiki lists standard Android 11-based
  LineageOS builds (17.1 through 22.2, current branch 22.2), no Android-TV
  build; download artifacts at `download.lineageos.org/devices/gts4lvwifi/builds`.
  Confirmed as the mobile (standard-Android tablet) variant. `[F]`
- SoC/codename `gts4lvwifi` is a **codename**, not a SoC. The repo inventory has
  the `soc`/`soc_source` fields empty for this row; the wiki YAML gives
  `soc: Qualcomm SDM670 Snapdragon 670`, `cpu: Kryo 360`, `gpu: Adreno 615`,
  `kernel: {repo: android_kernel_samsung_sdm670, version: '4.9'}`. The vendor
  kernel DTS `LineageOS/android_kernel_samsung_sdm670` at
  `arch/arm64/boot/dts/samsung/sdm670-sec-gts4lvwifi-eur-overlay-r02.dts`
  (SHA `b5a85102c916d678defde53272ba1be1de9c329e`) states
  `model = "Samsung GTS4LVWIFI PROJECT (board-id,02)"` and
  `compatible = "qcom,sdm670-mtp", "qcom,sdm670", "qcom,mtp"`. `[F]`
  The SoC is therefore **Qualcomm SDM670 Snapdragon 670**, not a discrete
  `gts4lvwifi` silicon part; no correction to the inventory file was made because
  that file is outside this issue's file wall (Rule 1 finding recorded). `[I]`

## What the repo already knew (Gate -1)

- Coverage matrix: `grep -c` over
  `upstream-contribution/blob-database/coverage-matrix.csv` finds 0 rows for
  `Galaxy_Tab_S5e_Wifi` — "0 matrix rows" is exact. `[F]`
- Upstream count: `site/data/upstream-counts.csv:18` —
  `Galaxy_Tab_S5e_Wifi,samsung,16,librephone-upstream/data/count.csv (9339 rows)`;
  echoed in `device-inventory.csv:154` (`count_csv_total=16`, `extract22.2=fails`)
  and `data/fleet/devices-001-222.csv:4835`
  (`listed-not-populated`, `P3; extract22.2=fails`). `[F]`
- `research/devices/` contained only `Galaxy_TabA_8.0.md` and `M5_Tablet.md`;
  `git log --all --oneline -- research/devices/Galaxy_Tab_S5e_Wifi.md` is empty. `[F]`
- `docs/REPO-STATE-MAP.md:21` records "Device package | 245 | NEW". `[F]`

## Prior art (RULE 0, with adversarial audit)

Recorded queries and date (all 2026-11-29):
GitHub code API (`personal` account, `adineo-cmd/*` excluded):
`gts4lvwifi proprietary-files.txt` → 9 hits (`FebriCahyaa/HiCo` source.json
manifests, `Rashed97/`, `crdroidandroid/` and `gts4lv-aaos/` common
`setup-makefiles.sh`, `twrpdtgen/android_device_samsung_gts4lvwifi`);
`gts4lvwifi bdwlan` → 3 hits (TheMuppets vendor `.mk` files); repo search
`gts4lvwifi vendor` → 3 vendor repos (`Evolution-X-Devices`, `TheMuppets`,
`srgrusso`). `[F]`
SearXNG (Google CSE / DuckDuckGo / Brave): `gts4lvwifi proprietary-files.txt
blob census`, `gts4lvwifi blob inventory sha256 OR md5`, `SM-T720
proprietary-files.txt`, `site:github.com gts4lvwifi vendor/firmware/wlan/qca_cld`,
`site:github.com gts4lvwifi acdb OR bdwlan`, `site:gitlab.com gts4lvwifi vendor
blobs`, `site:codeberg.org gts4lvwifi firmware`, `Galaxy Tab S5e firmware
census`, `Galaxy Tab S5e blob census`, `T720XXS3DWA1 vendor firmware` — every
query returned only device-tree/vendor-tree listings, firmware-download sites,
wiki pages or XDA threads; none returned a per-file census. `[F]`
Additional web queries in Gate -1 (same date): `site:xda-developers.com
gts4lvwifi firmware blobs` → XDA 4190667 (LTE), 4188249, 4289267, no census;
`site:reddit.com/r/LineageOS gts4lvwifi proprietary blobs` → no results;
`gts4lvwifi site:lwn.net OR site:news.ycombinator.com` → no results;
`gts4lvwifi site:arxiv.org OR site:scholar.google.com` → no results. `[F]`
Upstream trees: `gts4lvwifi repo:torvalds/linux` → 0; `gts4lvwifi
repo:LineageOS/android_kernel_samsung_sdm670` → 11 (`CONFIG_SEC_GTS4LVWIFI_EUR_PROJECT=y`
in `gts4lvwifi_defconfig`, `Kconfig.sec` help text "Samsung GTS4LVWIFI EUR
OPEN Project", dts overlays r02–r09); `linux-firmware gts4lvwifi sdm670
firmware` → no results. `[F]`

Verdict **DELTA**: public sources provide the *list* (`proprietary-files.txt`)
and the *blobs* but no published per-file census (sizes, hashes, format
classification, duplicate analysis) and no reconciliation of the upstream
count 16. The closest prior artifacts — `research/devices/Galaxy_TabA_8.0.md`
and `M5_Tablet.md` in this repo — are sibling device censuses, not this device.
Adversarial audit: re-attacked uniqueness with the 10 Gate-0 queries above plus
3 kernel/upstream queries; the per-file-census claim survived because no source
publishes the hash/size table or the 16-vs-29 reconciliation. `[I]`

## Public blob set — the census (issue checklist item 1)

Source: `TheMuppets/proprietary_vendor_samsung_gts4lvwifi`, branch
`lineage-22.2`, HEAD `31c7bccdc640485cf5f16c5e0a02a1f6a6806fdc` (commit date
2024-09-29 per GitHub repo metadata). Manifest:
`LineageOS/android_device_samsung_gts4lvwifi` `lineage-22.2`
`proprietary-files.txt`, SHA `5220d37594fd9744d8adcf0fe89656d3a55a2d03`,
header `from Samsung package version T720XXS3DWA1`. `[F]`

Retrieval method: `git clone --depth 1 --filter=blob:none` retrieved the tree
metadata but the pack transfer was reset twice; all 33 blobs were then fetched
individually by `curl` from pinned `raw.githubusercontent.com` URLs with the
commit SHA in the path. Every blob's byte length and recomputed `git hash-object`
SHA-1 was compared to `git ls-tree -r HEAD`; 33/33 matched exactly. `[F]`
One fetch (`wlanmdsp.mbn`) was initially truncated (2,583,918 B); a resumed
fetch produced the pinned 3,506,992 B blob with matching SHA-1
`817a7707efe1b3651ec9de2f7715d52ac6847b1c`. This is recorded as a retrieval
negative, not a content finding. `[F]`

Census numbers (all verified by command output): `[F]`

- Git tree: 33 blobs, 7,013,239 bytes total.
- CSV rows: 33 = 29 manifest payloads under `proprietary/` + 4 root build files
  (`Android.bp` 136 B, `Android.mk` 80 B, `BoardConfigVendor.mk` 50 B,
  `gts4lvwifi-vendor.mk` 4,289 B). 29 payload bytes = 6,966,684 B; 4 build-file
  bytes = 4,555 B.
- 20 distinct sha256 values across the 33 files: six 3-way duplicate groups
  and one 2-way duplicate group, all inside the ODM/OLM/OPEN acoustic-calibration
  directories (identical calibration payload shipped under multiple audio
  policy names). The `bdwlan.bin` / `bdwlan.bin_FEM` pair is *not* byte-identical
  (sha256 `88f40b11…` and `899e0b7b…`, both 19,152 B). `[F]`
- Magic probe: 24 raw, 8 text, 1 ELF32-LE. The ELF32-LE file is
  `vendor/firmware/wlanmdsp.mbn` (3,506,992 B, sha256
  `16c70fe595c8e2d9269a04d85b0be9f42ecf9c671f9c9aa0d4e358256e4f0e8c`);
  the four-byte prefix `7f 45 4c 46 01 01 01 00` is recorded, not the payload. `[F]`
- Family column is a mechanical path-token rule output (same vocabulary as
  `research/devices/Galaxy_TabA_8.0.md`; first match wins): adsp 18 files /
  2,119,991 B, other 8 / 4,259,615 B, bt 3 / 575,976 B, wifi 4 / 57,657 B;
  boot/cdsp/gpu/modem/tz matched 0. Rule artefacts recorded honestly:
  `Bluetooth_cal.acdb` → `bt` via the path token `bluetooth`, and
  `wlanmdsp.mbn` → `other` because `wlanmdsp` is one token, not `wlan`. `[F]`
  The three `Bluetooth_cal.acdb` files are audio calibration (ACDB = audio
  calibration database), so the `bt` family tag is a rule output, not an
  semantic claim. `[I]`

Manifest reference check: `gts4lvwifi-vendor.mk` contains 29 `PRODUCT_COPY_FILES`
pairs (one per manifest payload); `Android.bp` declares only a Soong namespace
import of `vendor/samsung/gts4lv-common` and no `srcs`; the 4 root build files
are therefore unreferenced by the payload manifest but are required build
scaffolding. `[F]`

## Reconciling the upstream count of 16

Upstream data fetched 2026-11-29 from `rsavoye/librephone` `data/` on Codeberg:
`count.csv` (277,985 B, 9,339 rows) has exactly **16** identical rows
`Samsung,Galaxy_Tab_S5e_Wifi,gts4lvwifi,16`. `[F]`
`sort-totals.csv` (7,392 B) has one row
`samsung,Galaxy_Tab_S5e_Wifi,gts4lvwifi,5,17,1,0` — 5 images + 17 binaries +
1 firmware + 0 hex = **23**, which does not equal the asserted 16. This is an
internal upstream arithmetic inconsistency, recorded as a finding, not silently
reconciled. `[F]`
`builds.csv` (12,494 B) has
`Samsung,Galaxy_Tab_S5e_Wifi,gts4lvwifi,fails,,,` — consistent with
`extract22.2=fails` in the lab inventory. `[F]`
`contains-binaries.csv` (359,773 B) has **17** distinct file names attributed
to this device (`arcsoft_calibration.bin`, `com.samsung.sensormodule.1_s5k4ha.bin`,
`cs35l41-dsp1-spk-prot.bin`, `a630_gmu.bin`,
`cs35l41-dsp1-spk-prot-calib.bin`,
`com.samsung.sensormodule.0_s5k3m5.bin`, `titan17x_usecases.bin`,
`s5k3m5tuned.bin`, `dbmd8_va_asrp_fw.bin`, `systemdefault.bin`, `bdwlan.bin`,
`apnv11.bin`, `regdb.bin`, `dbmd8_va_fw.bin`, `crnv21.bin`, `s5k4hatuned.bin`,
`eebindriver.bin`); `binfiles_devices.csv` has 7 rows naming the device.
`sizes.csv` has 0 rows and `devices-22.2.sql.bz2` has a single row with all
blob fields `\N`. `[F]`
The three upstream per-file name sets (16 asserted, 23 sort-total, 17 named)
do not match each other or the 29-path public LineageOS manifest, and upstream
publishes no sizes/hashes for this device. The census below therefore replaces
an unverifiable count with a byte-verified per-file table. `[I]`

## Honest negatives

1. No pre-existing device census for `gts4lvwifi` exists in the checkout, git
   history, web, GitHub code (excluding `adineo-cmd/*`), XDA, Reddit, LWN, HN,
   arXiv/Scholar or linux-firmware. `[F]`
2. The upstream LibrePhone database publishes the count 16 and per-file *names*
   in `contains-binaries.csv`, but no per-file sizes/hashes for this device;
   `sizes.csv` has 0 rows, `devices.sql`/`devices-22.2.sql` blobs are NULL. `[F]`
3. `extract 22.2 = fails` upstream — no 22.2-era extraction exists on the
   upstream side; the census uses the public LineageOS 22.2 vendor tree instead,
   a different provenance chain. `[F]`
4. No payload was opened beyond the 4-byte magic probe and the recorded
   ≤16-byte ELF header prefix; no code was disassembled, no ISA claimed for
   `wlanmdsp.mbn` beyond the ELF32 class field. `[F]`
5. No determination is made here that the public LineageOS 22.2 vendor blobs are
   byte-identical to any Samsung OTA `T720XXS3DWA1` firmware payload; the
   manifest header asserts that provenance, the census verifies the published
   tree only. `[N]`
6. No claim is made that 29 is the "true" replacement for 16 — the two numbers
   measure different things (a manifest path count vs an upstream artifact-class
   assertion). `[N]`

## Rule 1 findings (recorded, not applied outside file wall)

- `upstream-contribution/blob-database/device-inventory.csv:154` and
  `site/data/upstream-counts.csv:18` carry count 16 but no SoC field. External
  evidence above gives `Qualcomm SDM670 Snapdragon 670`; editing those shared
  files would cross this issue's file wall, so the correction is recorded
  here and left to the lead. `[F]`
- `docs/REPO-STATE-MAP.md:21` says "Device package | 245 | NEW" while two device
  censuses now exist (`Galaxy_TabA_8.0.md`, `M5_Tablet.md`, plus this note).
  Lead-owned file; not edited here. `[F]`
- The issue body's embedded harness table is stale relative to authoritative
  #379 (which partitions by issue number, not `area:` label); noted on the
  issue, not in any repo file. `[F]`

## Verification commands (reproducible)

- `git ls-tree -r HEAD` in the pinned vendor clone → 33 blob IDs, 7,013,239 B.
- Per-file `curl --retry 4` from pinned raw URLs + `git hash-object`/SHA-1
  comparison → 33/33 match.
- `python3 -I` stdlib script: `hashlib.sha256` per blob, path-token family rule,
  4-byte magic probe, CSV writer; no comments in code; output CSV sha256
  `f5cfb6055b41e65d41298d8d1350a4106f0755a42fc36969c19f2e3aab58cfa2`. `[F]`

Clean-room: all artifacts are facts derived from public source trees; no
proprietary payload, no code comments in generated code, stdlib-only
`python3 -I`, every number verified by command output. `[F]`
