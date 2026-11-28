# motorola Moto_G_Power (borneo) - `other` family status (41 rows - PRESENT as the residual catch-all across 4 locations; 7 clusters, 36,554,872 B, 40 distinct md5s with one deliberate internal duplication, 13 corpus-unique rows; the venus b11-b18 gap and every split set's shape are STRUCTURAL; the tbase set is the Trustonic Kinibi TEE package; the family carries NO fingerprint TA - borneo's Egis/FPC trustlets ride the mislabelled gpu family and the fngap64 Chipone TA is corpus-wide absent for borneo; dsp.img is byte-identical across the 4-device SM6115 radio-build cohort)

Analysis date: 2026-11-28 UTC. Analyst: ZC-1 (issue [#1372](https://github.com/adineo-cmd/open-device/issues/1372)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, feat/open-device-site b3fbbcd), `upstream-contribution/blob-database/device-inventory.csv`, the sibling device doc docs/devices/motorola/Moto_G_Power/adsp.md (#1366, cited not re-derived), the sibling family doc docs/devices/motorola/Moto_G9_Power/other.md (#1354, cited not re-derived - borneo appears in six of its sharing rosters), LineageOS wiki `borneo` page (fetched 2026-11-28), GSMArena borneo page (fetched 2026-11-28), LineageOS/`android_device_motorola_borneo` `proprietary-files.txt` lineage-22.2 (raw.githubusercontent, fetched 2026-11-28, header "All unpinned blobs below are extracted from borneo_retail RZBS31.Q2-143-27-25"), TheMuppets/`proprietary_vendor_motorola_borneo` lineage-22.2 tree listing (GitHub API, fetched 2026-11-28), XDA TWRP borneo thread 4354855 (fetched 2026-11-28), XDA stock-firmware thread 4227231 and the lolinet borneo RETUS mirror pointer (search results only, 2026-11-28, nothing downloaded), GitHub code searches and web searches (2026-11-28). Established in-repo findings cited, not re-derived: #1354 (Moto_G9_Power `other` - the tbase Kinibi public anchors, the venus-6.0 public-build ELF parse, WHENCE lines 5345-5352, the fngap64 QSEE-TA identity, the radio-cohort roster, the 14-device cm* roster), #1264 (Moto_G10 `other`, via #1354), #1366 (borneo `adsp` - bengal platform DT/kernel anchors, #1258 size laws), #2024/#1000 (fpctzapp/egtzappf are fingerprint TZ apps mislabelled gpu), #1120 (scuba = SM6115 platform codename), #1228 (Data.msc EFS/NV hypothesis), #2052 (Awinic fleet), #946 (db_type mislabel caveat), #1144 (modem-riding family packaging), #1240 (jsn schema). Evidence classes: [F] fact (command output or recorded fetch) / [I] inference (labeled) / [N] not verified. No device payload was fetched or committed.

**Verdict: the `other` family is PRESENT on Moto_G_Power and the census is COMPLETE for what the matrix grammar captures - 41 rows, 36,554,872 B, 40 distinct md5s (the single internal duplication is `tbase.b05` == `tbase.b07`, two byte-identical 52 B segments), 13 corpus-unique rows, all P3, spread over 4 locations.** The family is the census remainder (research/soc/per-soc-method-plans.md: "other (rest - the upstream UNKNOWN tail)"): it decomposes into 7 clusters - the radio partition image trio (3 rows, 92.85% of family bytes), the `tbase` Trustonic Kinibi TEE as a complete 9-row ELF32 split-PIL set (1.00%), the `venus` video firmware as a complete 13-row split set whose b11-b18 absence is STRUCTURAL (2.08%), a 5-file touchscreen firmware set matching the LineageOS borneo manifest one-to-one (2.13%), `Data.msc` + the orphaned `scuba_ipa_fws.mdt` (2 rows, 1.74%), the WCN3950-branch `cm*` Bluetooth set (7 rows, 0.20%) and the Awinic AW882XX speaker-amp pair (2 rows, 0.01%). Three sharing generations: 9 rows are byte-identical with exactly {Defy_2021, Moto_G9, Moto_G9_Power, Moto_G_Power} (including the whole 32 MiB `dsp.img`), the `tbase` segments split into a five-device set and an eight-device set, and the 10/11 `cm*` builds are byte-identical across 14 devices spanning 9 vendors. The family is borneo's SECOND largest by row count (41 vs modem 43 - on the SM6115 sibling Moto_G9_Power it is first) and holds 6.52% of the device's 560,367,829 B census. Unlike sibling cebu, borneo has zero `fngap64` rows: its fingerprint trustlets are the Egis/FPC pair riding the mislabelled `gpu` family (#2024/#1000), and borneo is not one of the six corpus carriers of the Chipone `fngap64` TA.

## Device identity

| fact | value | source |
|---|---|---|
| model | Motorola Moto G Power (2021), models XT2117-1 / XT2117-2 / XT2117-3 / XT2117-4 | LineageOS wiki borneo page (fetched 2026-11-28) [F] |
| codename | `borneo` | `device-inventory.csv` build_codename cell [F]; db_path `motorola/borneo/...` [F]; LineageOS `android_device_motorola_borneo` (fetched 2026-11-28) [F]. Inventory codename cell is CORRECT |
| SoC | Qualcomm **SM6115 Snapdragon 662** (4G platform, Adreno 610, Kryo 260) | GSMArena borneo page + LineageOS wiki (both fetched 2026-11-28) [F]. Inventory `soc` cell "Qualcomm SM6115 Snapdragon 662" (soc_source builds.csv) is CORRECT - no correction needed, unlike the empty cells #1348 flagged for guamp/cebu. Borneo sits on the bengal platform: `bengal-borneo-*` DT overlays (#1366) and `bengal_power_0.json` in the vendor sensor config (TheMuppets borneo tree, fetched 2026-11-28) [F] |
| release | announced 2021-01-08, released 2021-01-14, ships Android 10 | GSMArena (fetched 2026-11-28) [F]. Inventory `released_year` cell EMPTY (data hygiene, flag for the lead) [F] |
| stock build | `borneo_retail RZBS31.Q2-143-27-25` | LineageOS borneo proprietary-files.txt header (fetched 2026-11-28) [F]. This stamps the vendor-tree blobs, not necessarily the census dump [I] |
| census scope | 222 rows, 9 families, 560,367,829 B: modem 43, **other 41 (2nd)**, wifi 40, adsp 39, gpu 23, bt 11, cdsp 11, boot 9, tz 5 | `device-inventory.csv` blob_rows_devices_sql=222, total_bytes_devices_sql=560,367,829 [F]; histogram re-verified against the matrix this session [F] |
| priority | P3 on all 41 rows | coverage-matrix.csv, python-verified this session [F] |

## Where the family lives and the census grammar [F]

| db_path | rows | bytes |
|---|---|---|
| `motorola/borneo/radio` (partition images) | 3 | 33,939,456 |
| `motorola/borneo/modem/image` (firmware mount) | 24 | 1,759,653 |
| `motorola/borneo/bluetooth/image` | 7 | 74,150 |
| `motorola/borneo/vendor/firmware` | 7 | 781,613 |
| total | 41 | 36,554,872 |

Subfamily split: misc 26 rows / 35,792,816 B; media 13 / 759,876 (all 13 `venus` rows); audio 2 / 2,180 (both `aw882xx` rows) - python-verified this session; cluster sums equal the subfamily sums and the total. Recorded db_type pattern: UNKNOWN 32, ELF64 7 (`prov.img`, `storsec.img`, the three mdt rows `tbase.mdt`/`scuba_ipa_fws.mdt`/`venus.mdt`, and the two b00 header-table rows `tbase.b00`/`venus.b00`), CODEC 2 (the two aw882xx rows). All 41 rows have `isa_identified` EMPTY, `interface_documented=n`, `sha256_if_listed` EMPTY. The ELF64 cells on `tbase.mdt`/`tbase.b00` and `venus.mdt`/`venus.b00` contradict the ELF32 arithmetic proved below - the same census-detection flag #1264 recorded and #1354 extended to cebu's identical cells [F tension].

Grammar note: the method-plan sketch files `venus` under a dsp-audio family, but the matrix files every `venus.*` row corpus-wide (371 rows on 34 devices, re-verified this session) under `other`/`media` - the matrix implementation is what the corpus shows [F, same note as #1264/#1354]. The `tbase.*`, `Data.msc`, `cm*`, touch and amp rows fall into `other` for the same reason: none of the names is in the method-plan family lists for tz/bootchain/gpu. Borneo's `gpu` family (23 rows) is exactly `a610_zap` (4) + `a630_sqe.fw` (1) + `egtzappf` (9) + `fpctzapp` (9) - the latter two are the fingerprint TZ apps mislabelled gpu (#2024/#1000), which is why no fingerprint TA appears in `other` on borneo [F].

## Cluster A - radio partition image trio (3 rows, 33,939,456 B, 92.85%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| dsp.img | 33,554,432 | `59d248cb50acb0e7bfab993e30bb40d2` | 4 (Defy_2021, Moto_G9, Moto_G9_Power, Moto_G_Power) |
| prov.img | 258,048 | `fc5276aceeff0aa899bdadaef4288fd2` | 1 (corpus-unique) |
| storsec.img | 126,976 | `881c7deb4d795c84923327bce5e69ef0` | 1 (corpus-unique) |

- All three are Motorola radio-package partition images flashed by the standard factory flow: #1264 recorded CalyxOS/scripts `factory/hawao/flash-base.sh` running `fastboot flash dsp_a/b dsp.img`, `flash prov_a/b prov.img`, `flash storsec_a/b storsec.img` (fetched 2026-11-21 there, cited) [F]. The XDA borneo stock-firmware thread (4227231) and the lolinet `firmware/motorola/borneo/official/RETUS` mirror are the public distribution pointers for these radio packages (search result 2026-11-28, nothing downloaded) [F].
- Corpus span: `dsp.img` on 61 devices, sizes exactly {33,554,432; 67,108,864} (32/64 MiB classes, #1264's classes re-verified on cebu in #1354); `prov.img` on 21 devices {258,048; 262,144}; `storsec.img` on 28 devices {20,480; 24,576; 126,976; 131,072} (#1354's python-verified spans). Borneo sits in the 32 MiB / 258,048 / 126,976 classes [F].
- **Borneo is a full member of the 4-device SM6115 radio-build cohort** {Defy_2021 (bathena), Moto_G9 (guamp), Moto_G9_Power (cebu), Moto_G_Power (borneo)}: its `dsp.img` md5 equals cebu's (#1354 recorded the same 4-device span from the cebu side; this session confirms it from the borneo row) [F]. Like cebu, borneo's `prov.img` and `storsec.img` are corpus-unique at the class sizes - per-build radio payloads on a shared 32 MiB `dsp.img` [F].
- Content: not verifiable from the census (one opaque 32 MiB image, no payload fetched). The Qualcomm `dsp` partition is the DSP system object slot in public packaging conventions [I]; which subsystems borneo's dsp.img carries is [OPEN].

## Cluster B - `tbase`, the Trustonic Kinibi TEE package (9 rows, 363,935 B, 1.00%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| tbase.mdt | 7,260 | `704869b839b52f8443d60af31ec04e47` | 1 (corpus-unique) |
| tbase.b00 | 308 | `488944514e5f6729b116e86692867158` | 5 (Defy_2021, Moto_G30, Moto_G9, Moto_G9_Power, Moto_G_Power) |
| tbase.b01 | 6,952 | `3a1c05a5bf811ec78a7c28592ece4a64` | 1 (corpus-unique) |
| tbase.b02 | 348,285 | `a387372127f39f37ab57ff726cf3e012` | 5 (the five-device set) |
| tbase.b03 | 68 | `a73bfb92de07d10d401f1812532c9d50` | 8 (adds G_Stylus_5G-2-2022, Moto_G_5G_2024, Moto_G_Stylus_5G) |
| tbase.b04 | 52 | `469aa816010c9c8639a9176f625189af` | 8 (the eight-device set) |
| tbase.b05 | 52 | `55c3305e02c3f7fa2db0be81ad4556bb` | 5 (the five-device set) |
| tbase.b06 | 906 | `90f26852eb706e986fd7c615feb48240` | 8 (the eight-device set) |
| tbase.b07 | 52 | `55c3305e02c3f7fa2db0be81ad4556bb` | 5 (byte-identical to tbase.b05) |

- Identity [F, cited from #1354's public anchors, not re-derived]: `tbase` is Trustonic's TEE - Kinibi, formerly `<t-base`, formerly MobiCore (Synacktiv, Quarkslab's Samsung TrustZone deep dive with the `t-base` marker and `tbase_loader`, Gal Beniamini's Project Zero series, ANSSI CC-2017_03 `t-base-EXYNOS64-Android-311A-V004`; all fetched 2026-11-28 there). The split `.mdt`/`.bNN` container is the Qualcomm signed-PIL packaging of the Kinibi image.
- Packaging prior art [F, #1354's 2026-11-28 code search]: LineageOS `android_device_samsung_msm8916-common` packages `TBASE_IMAGES := tbase.b00 tbase.b01 tbase.b02 tbase.b03 tbase.mdt`; LGE `android_device_lge_msm8937-common` packages the 7-file shape. The Moto fleet carries the fullest 9-file shape (b00-b07 + mdt).
- **Container layout [F arithmetic]:** `tbase.b00` 308 = 52 + 8 x 32 - an ELF32 header plus 8 program-header entries; the ELF64 reading has no integral solution ((308-64)/56 = 4.357). So **borneo's tbase is an ELF32 image with e_phnum = 8** [I for the generational extension; the arithmetic is exact]. mdt = b00 + b01 exactly (308 + 6,952 = 7,260) [F]; b01 6,952 = 168 + 48x8 + 256 + 6,144 under the #1264/#1354 metadata decomposition (48x8 = 384 hash table over 8 phdrs, RSA-2048 signature, one 6,144 B cert chain) [I]. b02 (348,285 B = 0.95% of family bytes) is the TEE body, and `b05`/`b07` are byte-identical 52 B segments - the family's only internal md5 duplication [F].
- Build-local structure: borneo's `tbase.mdt` and `tbase.b01` are corpus-unique builds on the identical size skeleton cebu carries (7,260/6,952 with different bytes - #1354's cebu mdt/b01 md5s differ); the seven shared segments tie borneo to the SM6115-adjacent Moto generation [F].
- Corpus span: 72 rows on exactly 8 devices, every one a Motorola db_path - bathena (Defy_2021), borneo (Moto_G_Power), caprip (Moto_G30), cebu (Moto_G9_Power), denver (Moto_G_Stylus_5G), fogo (Moto_G_5G_2024), guamp (Moto_G9), milanf (G_Stylus_5G-2-2022) - each the complete 9-row shape; re-verified this session [F]. Every corpus carrier of a `tbase` set is a Moto device; the SM4250 sibling capri has none (#1264 via #1354) [I].
- ISA [I, cited]: public Kinibi research describes the TEE as 32-bit on this SoC class (Black Hat USA 2018/2019 era analyses); the ELF32 arithmetic corroborates; the target ISA of borneo's tbase.b02 payload is ARM (AArch32) per the TEE class - no disassembly performed.
- Trustlet absence [F]: the census carries zero `.tlbin` rows for borneo (Kinibi's trustlet convention); where borneo's Kinibi trusted applications live is [OPEN].

## Cluster C - `venus` video-firmware split set (13 rows, 759,876 B, 2.08%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| venus.mdt | 8,220 | `a4c104151fa10eeaab3ee8cf001126eb` | 1 (corpus-unique) |
| venus.b00 | 692 | `7af3e305462fb0602a2ab6c7dc1415a5` | 4 (the radio cohort) |
| venus.b01 | 7,528 | `bdd0aef4db29473e92a88b681ed0fda7` | 1 (corpus-unique) |
| venus.b02 | 292 | `ba2237c96baccc7e618114e1c3d14c98` | 4 (the radio cohort) |
| venus.b03 | 20 | `4344e840708282eccd554f7d244c7e63` | 23 |
| venus.b04 | 20 | `18a395f2bf0c78002db5edd8b462e456` | 4 (the radio cohort) |
| venus.b05 | 20 | `f05c4f03a9283589091c31be065c6fed` | 30 |
| venus.b06 | 20 | `d81a5c71adbe6aae61e4b4a8e121e446` | 30 |
| venus.b07 | 24 | `eb667b725e1602ba8b9300293a4a2272` | 30 |
| venus.b08 | 16 | `ec2d6ced2030acafa2b680b83eb3ab63` | 30 |
| venus.b09 | 686,976 | `6dbfe0811df7384859e98f77ee30065e` | 4 (the radio cohort) |
| venus.b10 | 56,016 | `08be15a07f2faf0fdf9a7818b94f09bc` | 4 (the radio cohort) |
| venus.b19 | 32 | `0d68af0904dd698b16ffc9cd28b9b0c8` | 34 |

- **The b11-b18 absence is STRUCTURAL, not a census gap** - #1264's four-line proof, re-run on borneo with fresh sweeps this session: (1) size laws [F arithmetic]: mdt = b00 + b01 exactly (692 + 7,528 = 8,220) and b00 = 52 + 20 x 32 - an ELF32 header plus 20 program-header entries, so **e_phnum = 20**; the shipped set is exactly {mdt, b00..b10, b19} = 13 rows, i.e. phdrs 0-19 minus phdrs 11-18. (2) Public generational witness [F, parsed 2026-11-21 in #1264, cited in #1354]: linux-firmware `qcom/venus-6.0/venus.mbn` (WHENCE line 7120) parses as ELF32 LE, e_machine 94 (EM_XTENSA), **e_phnum 20**, phdr 0 p_filesz 692 (= borneo's b00 size), phdrs 2-8 p_filesz = 292/20/20/20/20/24/16 - **borneo's b02-b08 sizes exactly, all seven** - phdr 9 = code, phdr 10 = data, **phdrs 11-18 all p_filesz 0**, phdr 19 p_filesz 32 (= borneo's b19 size). A p_filesz-0 PT_LOAD produces no `.bNN` file under the split convention (torvalds/linux `drivers/soc/qcom/mdt_loader.c` requests segments only when p_filesz > 0, recorded in #1258/#1264). (3) Corpus sweep [F, fresh this session]: zero `venus.b11`..`venus.b18` rows exist anywhere in the 33,917-row corpus; all 34 venus devices show either the complete 13-row shape (26 devices, borneo included) or the older shapes (the 6-row e_phnum-5 builds on OnePlus_7/7T/7T_Pro/7_Pro and Mi_A3, and mdt-only rows on Pixel_4A_5G/5/5A) - 371 rows total, matching #1264's count. (4) Metadata hash-zero rule [F, #2058 sec 4.5]: hash[i] = 0 exactly at indices {1, 11..18} on real venus files.
- Metadata algebra [I]: borneo b01 7,528 = 168 + 48x20 + 256 + 6,144 (RSA-2048-signed metadata over 20 phdrs) - the same decomposition #1264/#1354 fit.
- Build-local structure: borneo's mdt and b01 are corpus-unique; b00/b02/b04/b09/b10 are byte-identical with the 4-device radio cohort (venus rides the same radio build lineage as dsp.img [I]); the tiny segments are fleet-wide constants (b05/b06/b07/b08 on 30 devices, b03 on 23, b19 on 34 - the same spans #1264/#1354 recorded). `venus.b09` is 686,976 B here vs 686,672 on capri (+304 B, different bytes) and `venus.b10` is 56,016 B on both with different bytes - per-build payloads on the identical size skeleton [F]. `venus.b09` alone is 1.88% of family bytes [F].
- ISA [F, cited]: e_machine 94 = EM_XTENSA (public build parsed in #1264; #2058 measured the same); mainline binds this generation's core as AR50_LITE - torvalds master `arch/arm64/boot/dts/qcom/sm6115.dtsi` (fetched 2026-11-28 in #1354) declares the venus node at 0x5a00000 with compatible **"qcom,sm6115-venus", "qcom,qcm2290-venus"** and memory-region `pil_video_mem`; #1264 recorded the driver data (`qcm2290_res`, `.fwname = "qcom/venus-6.0/venus.mbn"`, HFI 4XX, min_fw 6.0.55, XTSS reset grouping). No disassembly performed; the ISA verdict rests on the e_machine byte and the kernel's reset path [I on the extension to borneo's own bytes].
- Census tension: `venus.mdt`/`venus.b00` db_type=ELF64 vs the ELF32 arithmetic and the public-build parse - the #1264 flag; it holds on borneo's identical cells [F tension].

## Cluster D - touchscreen firmware (5 rows, 779,433 B, 2.13%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| djn_novatek_ts_fw.bin | 118,784 | `c82c811ec9e41bb1bb277045459dd632` | 1 (corpus-unique) |
| djn_novatek_ts_mp.bin | 118,784 | `4a7048b6f2f72d5955d2781aef4a5496` | 1 (corpus-unique) |
| focaltech_ts_fw_djnboe.bin | 180,224 | `65702e77d56dfb5478b0aac4571fe855` | 1 (corpus-unique) |
| ilitek_fw.bin | 358,761 | `2dbb00e4e67ed0895e6cc7406640076a` | 1 (corpus-unique) |
| FT8006U_Pramboot.bin | 2,880 | `5fdb8ab988648d1697dde7e8b79dbc52` | 3 (Moto_G52, Moto_G9_Power, Moto_G_Power) |

- **Manifest match [F, fetched 2026-11-28]:** the five census rows match the borneo LineageOS manifest's "Touchscreen firmware" section one-to-one: `FT8006U_Pramboot.bin`, `focaltech-djnboe-ft8009-07-000-borneo.bin:vendor/firmware/focaltech_ts_fw_djnboe.bin`, `ilitek_fw.bin`, `novatek_ts_fw.bin:vendor/firmware/djn_novatek_ts_fw.bin`, `novatek_ts_mp.bin:vendor/firmware/djn_novatek_ts_mp.bin` (all five also copied to recovery). The rename sources encode the controllers: FocalTech **FT8009** for the **djnboe** panel, device-tagged `borneo`; the Novatek pair renamed onto the `djn_` prefix.
- **Controller/panel decode [F, XDA TWRP borneo thread 4354855, fetched 2026-11-28]:** owners' `fastboot getvar` outputs name borneo's three panel SKUs exactly: `primary-display: djn_nt36672a_video_display` (Novatek **NT36672A** on a DJN panel - borneo's `djn_novatek` pair), `primary-display: djnboe_ft8009_video_display` (FocalTech **FT8009** on a DJN+BOE panel - `focaltech_ts_fw_djnboe.bin`), `primary-display: tm_ili9881x_video_display` (Tianma panel with an **ILITEK ILI9881x** TDDI - `ilitek_fw.bin`). The same thread records the three sysfs class dirs observed in the wild under `/sys/class/touchscreen`: `ilitek`, `NVT-ts`, `ft8009` - one per controller - and the maintainer's "changing the name in the firmware loading script" fix (a firmware loading script exists in borneo's tree; its exact name is [OPEN]). `djn` and `tm` are panel-supplier values in the Moto touch grammar - the same grammar #1264 recorded for capri's `djn` pair and #1354 for cebu's `tm` pair [F].
- ILITEK identity [F, corpus sweep this session]: borneo's `ilitek_fw.bin` is the only `.bin`-named ILITEK build corpus-wide; the sibling Moto trees carry `ILITEK_FW_TM.hex` and `ILITEK_FW_HLT.hex` (Moto_E7_Plus, Moto_G9, Defy_2021) at the **identical 358,761 B** size with different bytes - a fleet size skeleton with per-device/panel builds; TM/HLT read as panel-supplier tags [I].
- Size-class contrast [F]: borneo's FocalTech build is 180,224 B - the same size class as Moto_G32's `focaltech_ts_fw_txd.bin` (txd panel) and larger than cebu's `focaltech_ts_fw_dsbj.bin` (131,072 B); the Novatek pair is the 118,784 B class shared by capri's `djn_` pair (different bytes) and cebu's `tm_` pair (different bytes). Per-panel builds on shared size classes [F].
- FT8006U_Pramboot identity [F, cited from #1354]: FocalTech **FT8006U** pre-boot ("pramboot") firmware, shipped in the Moto vendor trees for ocean, odessa and borneo; it is the pramboot stage loaded before the main FocalTech firmware [I for the flow ordering]. Borneo's md5 is shared with exactly {Moto_G52, Moto_G9_Power, Moto_G_Power} [F].
- The manifest also lists `NT36xxx_MP_Setting_Criteria_601E.csv` (Novatek mass-production criteria, variant **601E**) with zero census rows - it is a CSV, not a firmware blob [F divergence, recorded]; variant 601E vs the NT36672A controller identification is a naming-convention gap, not a contradiction [I].
- The ts_fw/ts_mp pair is same-size (118,784 B) with different bytes [F]; mp reads as the mass-production variant [I].

## Cluster E - modem/image misc singles (2 rows, 635,842 B, 1.74%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| Data.msc | 628,822 | `5a69c385156e1da1c2ab384ac1c7497d` | 1 (corpus-unique) |
| scuba_ipa_fws.mdt | 7,020 | `beb9af20e7b36fa31d8f69ed18b6406d` | 1 (corpus-unique) |

- `Data.msc` sits in the modem firmware mount across 54 corpus devices (627,835-1,769,820 B range, python-verified this session - the span #1354 recorded). Borneo's build is 628,822 B, +99 B over cebu's 628,723, corpus-unique bytes. Its role is not publicly documented; #1228 carries an EFS/NV-container hypothesis [I]; no Kinibi link is established (#1354's code search returned 0 hits). Honest status: hypothesis only, no format facts.
- `scuba_ipa_fws.mdt` is a **classification orphan**: its five segment files (b00 212, b01 6,808, b02 12,040, b03 128, b04 320) sit in the `modem` family while the mdt alone fell into `other` - the exact orphan pattern #1264/#1354 recorded; 13 corpus carriers (11 Moto devices with the 6-row orphan shape, 2 Galaxy_Tab_A7 with an mdt-only 1-row shape; python-verified this session) [F]. Inside borneo the scuba set is byte-comparable to the plain `ipa_fws` set (modem family, complete 6-row set): b00/b02/b03/b04 md5-identical, b01 and mdt differ at identical sizes 6,808/7,020 - a re-metadata'd build of the same IPA firmware under the scuba name [F md5s, python-verified this session]. `scuba` is the SM6115 platform codename (#1120, established); borneo's mdt bytes are its own build, corpus-unique as on capri and cebu.

## Cluster F - `cm*` WCN3950-branch Bluetooth firmware (7 rows, 74,150 B, 0.20%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| cmbtfw10.tlv | 4,803 | `505051a52545bffe76082c82adda3147` | 14 |
| cmbtfw11.tlv | 14,247 | `8ec02ba2343140c0d155ea251ef416ac` | 14 |
| cmbtfw12.tlv | 47,767 | `a8dd156b37758f1ebdb901c39346fe6b` | 4 (the radio cohort) |
| cmbtfw12.ver | 33 | `098275dc4edc0720b0402a1ca7ef69ed` | 4 (the radio cohort) |
| cmnv10.bin | 2,034 | `2dceb768ace4075997b5ebfcccd14bc8` | 14 |
| cmnv11.bin | 2,676 | `c22408ff6a58959d28a3a2ec4b35b024` | 14 |
| cmnv12.bin | 2,590 | `136df3aa5592995e2b08f10ac7b289d9` | 4 (the radio cohort) |

- Chip identity [F, cited from #1264/#1354]: `cmbtfw*` = WCN3950 combo-chip firmware. linux-firmware WHENCE (lines 5345-5352, fetched 2026-11-21 in #1264) lists the mainlined siblings under the WCN3950 driver entry: `qca/cmbtfw12.tlv` (Version BTFM.CMC.1.2.0-00218-QCACHROMZ-2), `qca/cmbtfw13.tlv`, `qca/cmnv12.bin` + variants; the mainline btqca driver downloads them in TLV form.
- Why they are in `other`: borneo's `bt` family captured the `cr*` and `ap*` prefixes plus `bluetooth.img` (11 rows: crbtfw11/20/21, crnv11/20/21, apbtfw10/11, apnv10/11, bluetooth.img) while `cm*` fell through to the residual family [F]. Borneo therefore ships three Qualcomm combo-BT chip firmware branches at once [F, the same grammar artifact #1264/#1354 flagged].
- Sharing: the 10/11 builds and cmnv10/11 are byte-identical across 14 devices spanning 9 vendors and 5 SoC generations - roster re-verified this session: Defy_2021, Mi_A3, Moto_E7_Plus, Moto_G10, Moto_G30, Moto_G32, Moto_G42, Moto_G52, Moto_G9, Moto_G9_Power, Moto_G_Power, Moto_G_Stylus_5G, Phone_1, Pro_1X [F]. The 12-generation is per-build: borneo's `cmbtfw12.tlv` 47,767 B is shared only within the 4-device radio cohort (corpus sizes: Mi_A3 43,991, Moto_E7_Plus 44,895, Moto_G10 46,467, G32/G42/G52/G_Stylus_5G 47,307, Phone_1/Pro_1X 47,655, Moto_G30 47,755, cohort 47,767 - #1354's python-verified list) [F]. `cmbtfw12.ver` (33 B) is a version-record file only Moto devices carry [F].

## Cluster G - Awinic AW882XX speaker-amp firmware (2 rows, 2,180 B, 0.01%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| aw882xx_mono.bin | 2,036 | `39c0ee012262192072ae12748059e7dc` | 1 (corpus-unique) |
| aw882xx_spk_reg.bin | 144 | `4c4315f5fd6cb18898a382d26de677e0` | 15 |

- The borneo manifest lists both under "Audio firmware" (vendor/firmware, fetched 2026-11-28) [F]. Awinic AW882XX smart-amp configuration/calibration per #2052/#1354 (mainline parses Awinic ACF files via aw88395_lib.c; the Moto mono/spk_reg naming is the downstream Awinic-SDK driver's file set) [F + I].
- `aw882xx_spk_reg.bin` (144 B) is a fleet-wide byte-constant on 15 devices, all Motorola-brand - roster re-verified this session: Defy_2021, Edge_2021, Edge_30, Edge_30_Fusion, Moto_E7_Plus, Moto_G10, Moto_G200, Moto_G30, Moto_G32, Moto_G42, Moto_G52, Moto_G9, Moto_G9_Power, Moto_G_Power, Moto_G_Stylus_5G [F]. `aw882xx_mono.bin` is corpus-wide 4 size classes - 1,536 B (Moto_E7_Plus, Moto_G9, Moto_G9_Power), 2,036 B (Moto_G10, Moto_G_Power, Moto_G30), 2,956 B (Defy_2021), 4,520 B (Moto_G200, Moto_G32, Moto_G42, Moto_G52, Moto_G_Stylus_5G); borneo's is a 2,036 B build with unique bytes, pairing with capri/caprip's size class, not with its SM6115 sibling cebu (1,536 B) [F, python-verified this session]. `aw882xx_mono_power.bin` exists corpus-wide only on Moto_G10; borneo has none [F].

## Cross-corpus facts

- The family is a residual catch-all, not a coherent firmware family: its 7 clusters span five unrelated subsystems (radio partitions, TEE, video PIL, touch, BT, amp, modem misc) and four locations [F].
- 13 of 41 rows are corpus-unique (Data.msc, aw882xx_mono.bin, both djn_novatek bins, focaltech_ts_fw_djnboe.bin, ilitek_fw.bin, prov.img, storsec.img, scuba_ipa_fws.mdt, tbase.mdt, tbase.b01, venus.mdt, venus.b01); the 28 shared rows resolve into exactly 6 groups, python-verified this session: the 4-device radio cohort (dsp.img + venus b00/b02/b04/b09/b10 + cmbtfw12.tlv/.ver + cmnv12.bin - 9 rows), the tbase five-device set (b00/b02/b05/b07 - 4), the tbase eight-device set (b03/b04/b06 - 3), the 14-device cm* 10/11 set (4), the FT8006U trio (1) and the fleet constants (venus b03 23 / b05-b08 30 / b19 34; aw spk_reg 15 - 7) [F].
- Every one of borneo's 28 shared rows is also shared by Moto_G9_Power (cebu) - borneo's sharing set is a strict subset of cebu's; the reverse does not hold (cebu shares 6 fngap64 rows borneo lacks) [F, python-verified].
- The family is borneo's second-largest by row count (41 vs modem 43) and third by bytes; 6.52% of the 560,367,829 B census. `dsp.img` alone is 91.79% of family bytes; the three largest files (dsp.img 33,554,432 + venus.b09 686,976 + Data.msc 628,822) sum to 34,870,230 B = 95.39% of family bytes [F, python-verified].
- Sibling contrast, borneo vs cebu (both SM6115, 41 vs 50 rows): cebu carries a complete 9-row `fngap64` QSEE fingerprint TA; **borneo carries none** - borneo's fingerprint HALs are Egistec (`ets`) and FPC (`fpc_ident` + the fpc service), per the borneo manifest (fetched 2026-11-28), matching the `egtzappf` + `fpctzapp` trustlet sets that sit mislabelled in borneo's `gpu` family (#2024/#1000); the Chipone `fngap64` TA appears corpus-wide only on {FP4, Moto_G10, Moto_G30, Moto_G42, Moto_G9_Power, Moto_G_Stylus_5G} - a sensor-choice structural absence, not a census gap [F + I]. Touch grammar differs (`tm_` vs `djn_` renames; ICNL9911 vs ILITEK; FT8006s/dsbj vs FT8009/djnboe), `aw882xx_mono` builds sit in different size classes (1,536 vs 2,036), and borneo's tbase/venus mdt+b01 are borneo-local on identical size skeletons; everything else the two devices share, they share byte-for-byte [F].
- All 8 `tbase` carriers corpus-wide ship complete split sets (9 rows each) - zero partial sets [F].

## ISA and interface facts

- venus: Xtensa (EM_XTENSA 94) per the parsed public build (#1264) and #2058; kernel reset path XTSS for this generation (AR50_LITE, venus-core.c line 260, recorded in #1264); the SM6115 DT compatible "qcom,sm6115-venus","qcom,qcm2290-venus" fetched in #1354 [F].
- tbase: Trustonic Kinibi TEE; ELF32 arithmetic (e_phnum 8); target ISA ARM (AArch32) per the 32-bit Kinibi class [I]; the MCLF trustlet/TEE-OS container format is publicly documented (Quarkslab's MCLF loader + `tbase_loader`, Synacktiv's Kinibi TA research, via #1354) but borneo's own bytes were not inspected [N].
- cm* TLVs: Qualcomm combo-chip firmware in the TLV format the mainline btqca driver downloads to WCN3950 controllers; no format decode beyond the driver's handling [F for the driver interface, N for the format].
- touch bins: three controller SKUs (Novatek NT36672A, FocalTech FT8009 + FT8006U pramboot, ILITEK ILI9881x) with sysfs class dirs `ilitek` / `NVT-ts` / `ft8009` observed on real borneo units (XDA TWRP thread 4354855, fetched 2026-11-28) and a firmware loading script referenced by the maintainer; the sysfs reflash mechanism (`forcereflash`/`doreflash` on `/sys/class/touchscreen/primary`) is the one #1264 recorded for the Moto generation [F for the class dirs, I for the mechanism extension to borneo].
- aw882xx bins: calibration/configuration data for the Awinic amp DSP, not executable firmware [I].
- prov.img/storsec.img/dsp.img: recorded db_type ELF64 on prov/storsec [F cell]; the ELF class of the device files was not verified (no payload fetched) [N].
- The census records `isa_identified` EMPTY and `interface_documented=n` on all 41 rows - honestly un-RE'd at row level; this doc's interface facts come from public trees and community reports, not from the blobs [F].

## Honest negatives ([OPEN])

- No payload of this device was fetched or analyzed (metadata-only; all 41 files exist in the corpus as hashes only). Nothing was downloaded from the XDA threads or the lolinet mirror.
- Borneo's phdr-level facts (venus e_phnum 20 with phdrs 11-18 file-data-less; tbase ELF32 e_phnum 8) are derived from exact size laws plus the public generational witness - not from borneo's own mdt bytes. Program-header dumps of the real `venus.mdt` (8,220 B) and `tbase.mdt` (7,260 B) remain the direct proof and are [OPEN].
- dsp.img content is unverified; which subsystems the 4-device-shared 32 MiB radio image carries, and its relationship to the modem-partition adsp image (#1366), is [OPEN].
- Data.msc's role is a hypothesis (EFS/NV container per #1228 [I]); no public format documentation exists and no Kinibi association is established.
- Borneo's Kinibi trustlet set (.tlbin files) has zero census rows; whether TAs ride inside tbase.b02 or in unharvested files is [OPEN].
- The exact userspace script that loads borneo's touch firmware (the TWRP maintainer references "the firmware loading script") and the mapping of criteria variant 601E onto NT36672A are unrecorded [OPEN].
- Which ILITEK panel build (TM/HLT lineage) borneo's unique `ilitek_fw.bin` corresponds to beyond the observed `tm_ili9881x` panel value is [OPEN].
- The `AbovCapSense.BIN` and `AbovCapSense_4.BIN` entries in the borneo manifest and vendor tree have **zero rows anywhere in the 33,917-row corpus** (python sweep, this session) - the harvest-exclusion pattern #1354 recorded for cebu's single AbovCapSense.BIN, extended to borneo's doubled pair; unresolved, [OPEN].
- The `tbase.mdt`/`tbase.b00` and `venus.mdt`/`venus.b00` db_type=ELF64 cells conflict with the ELF32 arithmetic and (for venus) the public-build parse - census detection error or a non-ELF-class meaning of the field; flagged for the lead, extending #1264/#1354 [F tension].
- Inventory `released_year` cell is EMPTY for borneo (data hygiene, flag for the lead) [F].
- No Xtensa/AArch32/AArch64 disassembly was performed; no ISA claim rests on decoded instruction bytes.

## What would upgrade this finding

1. Extract the stock modem and radio partitions (lolinet borneo RETUS package), byte-verify all 41 census md5s, and dump the ELF header tables of `venus.mdt` (8,220 B) and `tbase.mdt` (7,260 B) - expect venus ELF32 e_phnum 20 (phdrs 11-18 file-data-less) and tbase ELF32 e_phnum 8 - that converts both structural [I]s into direct [F]s.
2. Parse borneo's `tbase.b02` (348,285 B, extracted copy, not committed) with the public Quarkslab MCLF loader / `tbase_loader` tooling to record the Kinibi TEE-OS load addresses and confirm the MCLF container.
3. Dump the 32 MiB `dsp.img` and compare against the guamp/Defy_2021/cebu builds to settle what the radio `dsp` partition carries and where the 4-device build diverges.
4. Byte-compare borneo's `cmbtfw12.tlv` (47,767 B) against pinned linux-firmware `qca/cmbtfw12.tlv` releases to date the device's WCN3950 build.
5. Trace the AbovCapSense harvest exclusion and the ELF64-cell detection on ELF32 containers in the census builder.
6. Pull borneo's kernel touch drivers (the bengal kernel tree per #1366) and the userspace loading script to record the exact firmware request paths for the ilitek / NVT-ts / ft8009 classes.

## RULE 0 record (2026-11-28)

- CLAIM posted 2026-11-28T20:01:41Z as the first comment (confirmed first by re-read; no other agent claimed).
- SEARCH (Gate -1) posted 2026-11-28; NO-PRIOR-ART (Gate 0) posted 2026-11-28 with the precise delta stated (component-level public artifacts cited as evidence anchors; the device-family census itself is new). Work started only after both gates.
- All census numbers are python3 -I/awk outputs on `coverage-matrix.csv` at feat/open-device-site b3fbbcd (33,917 data rows), this session; every sum re-verified with python3 before writing. Web and GitHub fetches dated 2026-11-28 (GSMArena borneo page, LineageOS wiki borneo page, LineageOS borneo proprietary-files.txt lineage-22.2, TheMuppets borneo vendor-tree listing, XDA TWRP thread 4354855, code searches, web searches; XDA thread 4227231 and lolinet mirror recorded from search results only); cited recorded fetches: #1354 (cebu other - Kinibi anchors, venus-6.0 ELF parse, WHENCE lines 7120 and 5345-5352, mdt_loader line records, fngap64 identity, radio-cohort and cm* rosters, sm6115.dtsi), #1264 (capri census, via #1354), #1366 (borneo adsp - bengal DT/kernel anchors), #1258 (bengal size laws), #2058 (venus ISA + metadata algebra), #2052 (Awinic fleet), #946 (db_type mislabel caveat), #1120 (scuba = SM6115), #1144 (modem-riding families), #1228 (Data.msc hypothesis), #1240 (jsn schema), #2024/#1000 (fpctzapp/egtzappf mislabels).

Nothing in this document is legal advice; no proprietary payload bytes were fetched, stored or committed - only sizes, md5s, counts, public-source quotations and arithmetic derivations.
