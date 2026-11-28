# motorola Moto_G9_Power (cebu) - `other` family status (50 rows - PRESENT as the residual catch-all across 4 locations; 8 clusters, 39,370,897 B, 49 distinct md5s with one deliberate internal duplication, 16 corpus-unique rows; the venus b11-b18 gap and every split set's shape are STRUCTURAL; the tbase set is the Trustonic Kinibi TEE package and dsp.img is byte-identical across a 4-device radio-build cohort)

Analysis date: 2026-11-28 UTC. Analyst: ZC-1 (issue [#1354](https://github.com/adineo-cmd/open-device/issues/1354)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, feat/open-device-site eb3b8c2), `upstream-contribution/blob-database/device-inventory.csv`, the sibling device doc docs/devices/motorola/Moto_G9_Power/adsp.md (#1348, cited not re-derived), the sibling family doc docs/devices/motorola/Moto_G10/other.md (#1264, cited not re-derived), the in-repo fleet docs research/fleet/other-media.md (#2058) and research/fleet/other-audio.md (#2052), LineageOS `android_device_motorola_cebu` `proprietary-files.txt` (lineage-22.2, raw.githubusercontent, fetched 2026-11-28, header "All unpinned blobs below are extracted from cebu_retail RZCS31.Q2-57-12-14"), TheMuppets `proprietary_vendor_motorola_cebu` `cebu-vendor.mk` and PizzaG/android_device_motorola_milanf `recovery/root/system/bin/runatboot.sh` and 1ndevelopment/TWRP_tonga_device_tree `docs/stock-audit.md` (GitHub code search results, fetched 2026-11-28), torvalds/linux master `arch/arm64/boot/dts/qcom/sm6115.dtsi` (fetched 2026-11-28), public Kinibi research pages (Synacktiv, Quarkslab, Google Project Zero, ANSSI CC portal; fetched 2026-11-28), GitHub code searches and web searches (2026-11-28). Evidence classes: [F] fact (command output or recorded fetch) / [I] inference (labeled) / [N] not verified. No device payload was fetched or committed.

**Verdict: the `other` family is PRESENT on Moto_G9_Power and the census is COMPLETE for what the matrix grammar captures - 50 rows, 39,370,897 B, 49 distinct md5s (the family's single internal duplication is `tbase.b05` == `tbase.b07`, two byte-identical 52 B segments), 16 corpus-unique rows, all P3, spread over 4 locations.** The family is the census remainder (research/soc/per-soc-method-plans.md: "other (rest - the upstream UNKNOWN tail)"): it decomposes into 8 clusters - the radio partition image trio (3 rows, 86.20% of family bytes), the `fngap64` QSEE fingerprint TrustZone app as a complete 9-row ELF64 split-PIL set (8.04%), the `tbase` Trustonic Kinibi TEE as a complete 9-row ELF32 split set that capri lacks entirely (0.92%), the `venus` video firmware as a complete 13-row split set whose b11-b18 absence is STRUCTURAL (1.93%), `Data.msc` + the orphaned `scuba_ipa_fws.mdt` (2 rows), the WCN3950-branch `cm*` Bluetooth set (7 rows), a 5-file touchscreen firmware set matching the LineageOS cebu manifest one-to-one (1.09%) and the Awinic AW882XX speaker-amp pair (2 rows). Three sharing cohorts: 9 rows are byte-identical with exactly {Defy_2021, Moto_G9, Moto_G9_Power, Moto_G_Power} (including the whole 32 MiB `dsp.img`), 6 `fngap64` rows with exactly {Moto_G10, Moto_G30, Moto_G9_Power}, and the `tbase` segments are fleet constants across 8 Moto devices. The family is the device's largest by row count (50 vs modem 43) and 7.50% of the device's 524,628,698 B census.

## Device identity

| fact | value | source |
|---|---|---|
| model | Motorola Moto G9 Power, XT2091; same hardware sold as Lenovo K12 Pro | sibling doc #1348 (GSMArena + LineageOS wiki cebu hub, fetched 2026-11-29 there) [F] |
| codename | `cebu` | `device-inventory.csv` build_codename cell [F]; db_path `motorola/cebu/...` [F]; LineageOS `android_device_motorola_cebu` (fetched 2026-11-28) [F]. Inventory codename cell is CORRECT |
| SoC | Qualcomm **SM6115 Snapdragon 662** (4G platform, Adreno 610) | #1348 (GSMArena + #1252 SM6115 attribution) [F]. **Inventory `soc` and `soc_source` cells are EMPTY - correction for the lead** (same data-hygiene defect as guamp, flagged in #1342/#1348) |
| release | announced November 2020, released December 2020, ships Android 10 | #1348 [F]; inventory `released_year` cell EMPTY (data hygiene) [F] |
| stock build | `cebu_retail RZCS31.Q2-57-12-14` | LineageOS cebu proprietary-files.txt header (fetched 2026-11-28) [F]. This stamps the vendor-tree blobs, not necessarily the census dump [I] |
| census scope | 222 rows, 9 families, 524,628,698 B: other 50 (largest), modem 43, adsp 39, wifi 40, gpu 14, bt 11, cdsp 11, boot 9, tz 5 | `device-inventory.csv` blob_rows_devices_sql=222, total_bytes_devices_sql=524,628,698 [F]; histogram re-verified against the matrix this session [F] |
| priority | P3 on all 50 rows | coverage-matrix.csv, python-verified this session [F] |

## Where the family lives and the census grammar [F]

| db_path | rows | bytes |
|---|---|---|
| `motorola/cebu/radio` (partition images) | 3 | 33,939,456 |
| `motorola/cebu/modem/image` (firmware mount) | 33 | 4,925,043 |
| `motorola/cebu/bluetooth/image` | 7 | 74,150 |
| `motorola/cebu/vendor/firmware` | 7 | 432,248 |
| total | 50 | 39,370,897 |

Subfamily split: misc 35 rows / 38,609,341 B; media 13 / 759,876; audio 2 / 1,680 (python-verified this session; cluster sums equal the subfamily sums and the total). Recorded db_type pattern: UNKNOWN 39, ELF64 9 (`prov.img`, `storsec.img`, the four mdt rows `fngap64.mdt`/`tbase.mdt`/`scuba_ipa_fws.mdt`/`venus.mdt`, and the three b00 header-table rows `fngap64.b00`/`tbase.b00`/`venus.b00`), CODEC 2 (the two aw882xx rows). All 50 rows have `isa_identified` EMPTY, `interface_documented=n`, `sha256_if_listed` EMPTY. The ELF64 cells on `tbase.mdt`/`tbase.b00` and `venus.mdt`/`venus.b00` contradict the ELF32 arithmetic proved below - extending the census-detection flag #1264 recorded for capri's `venus.mdt` [F tension].

Grammar note: the lab's method-plan sketch files `venus` under a dsp-audio family, but the matrix files every `venus.*` row corpus-wide (371 rows on 34 devices, re-verified this session) under `other`/`media` - the matrix implementation is what the corpus shows [F, same note as #1264]. The `tbase.*`, `fngap64.*`, `Data.msc`, `cm*`, touch and amp rows fall into `other` for the same reason: none of the names is in the method-plan family lists for tz/bootchain/gpu.

## Cluster A - radio partition image trio (3 rows, 33,939,456 B, 86.20%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| dsp.img | 33,554,432 | `59d248cb50acb0e7bfab993e30bb40d2` | 4 (Defy_2021, Moto_G9, Moto_G9_Power, Moto_G_Power) |
| prov.img | 258,048 | `250329c7d694901808f43870e638e8c3` | 1 (corpus-unique) |
| storsec.img | 126,976 | `7708e8f8f7713d4651d193384b33fa30` | 1 (corpus-unique) |

- All three are Motorola radio-package partition images flashed by the standard factory flash flow: #1264 recorded CalyxOS/scripts `factory/hawao/flash-base.sh` (hawao = the SM4250-generation Moto sibling) running `fastboot flash dsp_a/b dsp.img`, `flash prov_a/b prov.img`, `flash storsec_a/b storsec.img` (fetched 2026-11-21 there, cited) [F].
- Corpus span: `dsp.img` on 61 devices, sizes exactly {33,554,432; 67,108,864} (32/64 MiB classes); `prov.img` on 21 devices {258,048; 262,144}; `storsec.img` on 28 devices {20,480; 24,576; 126,976; 131,072} (python-verified this session; the same size classes #1264 recorded). Cebu sits in the 32 MiB / 258,048 / 126,976 classes [F].
- **The cebu `dsp.img` is NOT corpus-unique, unlike capri's:** its 32 MiB bytes are shared by exactly four devices - Defy_2021, Moto_G9 (guamp), Moto_G9_Power and Moto_G_Power (borneo) - the same radio-build cohort that shares cebu's `cmbtfw12.tlv`/`cmbtfw12.ver`/`cmnv12.bin` and five `venus` segments below [F]. #1348 found the `adsp.b24` payload core shared by exactly the guamp+cebu pair; the radio image spans a wider 4-device cohort - two different sharing generations, recorded separately and honestly.
- Content: not verifiable from the census (one opaque 32 MiB image, no payload fetched). The Qualcomm `dsp` partition is the DSP system object slot in public packaging conventions [I]; cebu's own adsp/cdsp files ship in the modem firmware mount (#1348 + the cdsp family), so which subsystems cebu's dsp.img carries is [OPEN].

## Cluster B - `fngap64`, the QSEE fingerprint TrustZone app (9 rows, 3,165,489 B, 8.04%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| fngap64.mdt | 7,464 | `c479483d495c48410485f760103eba45` | 1 (corpus-unique) |
| fngap64.b00 | 512 | `8ee479d04b64f5910e1ffa934a41c7da` | 3 (Moto_G10, Moto_G30, Moto_G9_Power) |
| fngap64.b01 | 6,952 | `1dbe62140846683b3a19f3217bdebe27` | 1 (corpus-unique) |
| fngap64.b02 | 2,621,656 | `20ec43491be3d0915a92662a8b25a261` | 1 (corpus-unique) |
| fngap64.b03 | 264 | `3ceb3cbd48cfcb5f5582a4300ceb98da` | 3 (same trio) |
| fngap64.b04 | 403,112 | `f637670d6acb979c5bb14b72aa2f0f08` | 3 (same trio) |
| fngap64.b05 | 1,728 | `eeede038681661c4ecc57c6fe0749591` | 3 (same trio) |
| fngap64.b06 | 304 | `897fb22825e714f3cf55a6e454e8e0f9` | 3 (same trio) |
| fngap64.b07 | 123,497 | `cdea27f6b0ab98b8c21a9337ec43529c` | 3 (same trio) |

- Identity (public prior art, cited not re-derived from #1264): `fngap64` is the QSEE fingerprint TrustZone application. nyl/linux-qseecom-mobile `tz-qsee-fingerprintd/plugins/fp4_icnf7312/README.md` (fetched 2026-11-21 there): "TrustZone TA: `fngap64` (`TCL_T2MFP4_qsee5.10_SM7225_android12_ca64bit_icnf7312`, loaded as `"fingerprint"`)" - the FP4 instance documents the full TCI command surface (IDs 0x00-0x23, 16-byte transport header, 64 KiB shared buffer, Pangu R60C matching algorithm). nyl/device-firmware-blobs readme.md: "`fingerprint.mdt`/`fingerprint.b00`-`b07`: Chipone ICNF7312 TrustZone Application (QSEE `fngap64`)". The name spans SDM660-era vsmart through SM7225 FP4 to the Moto SM4250/SM6115/SM6225 fleet [F].
- **Container layout [F arithmetic + public anchor]:** cebu's set is a complete 9-row split image: mdt = b00 + b01 exactly (512 + 6,952 = 7,464), and `fngap64.b00` 512 = 64 + 8 x 56 - the exact size of an ELF64 header plus 8 program-header entries; the ELF32 reading has no integral solution ((512-52)/32 = 14.375). So **cebu's fngap64 is an ELF64 image with e_phnum = 8**, matching the census db_type=ELF64 on the mdt/b00 rows and the `ca64bit` marker in the public FP4 build string [I for the generational tie]. All six corpus carriers (FP4, Moto_G10, Moto_G30, Moto_G42, Moto_G9_Power, Moto_G_Stylus_5G; db_paths `fairphone/FP4` + `motorola/{capri,caprip,cebu,denver,hawao}`) carry the complete 9-row shape - 54 rows corpus-wide, python-verified [F].
- Metadata-segment algebra [I, applying the #2058/pil-metadata-sweep decomposition #1264 used]: cebu b01 6,952 = 168 + 48x8 + 256 + 6,144 (48x8 = 384 hash table over 8 phdrs, RSA-2048 signature, one 6,144 B cert chain) - the same decomposition capri's identically-sized b01 fits.
- Corpus span within the trio: six of nine cebu files (b00, b03-b07) are byte-identical across Moto_G10/Moto_G30/Moto_G9_Power; the mdt, b01 and the 2.6 MB b02 body are cebu-build-local at identical sizes to capri's [F].
- Interface [F manifest + I]: the cebu LineageOS manifest ships two fingerprint HAL services - `android.hardware.biometrics.fingerprint@2.1-service-chipone` (+ `chipone.fingerprint.default.so`) and `android.hardware.biometrics.fingerprint@2.1-service-fpc` (+ `fpc_ident`) (fetched 2026-11-28) - the same dual-HAL set #1264 recorded for capri, so the trustlet serves Chipone- and FPC-sensor SKUs; which sensor the census build pairs with is not resolvable from the corpus [OPEN].
- Boot-time request set [I]: phdr 0 rides in the mdt and phdr 1 is the hash segment, so the kernel would fetch only `fngap64.b02`-`b07` at boot; b00/b01 exist on the filesystem because the packaging tool dumps every segment (established reading of #1258/#1348).

## Cluster C - `tbase`, the Trustonic Kinibi TEE package (9 rows, 363,935 B, 0.92%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| tbase.mdt | 7,260 | `f526fe80d22815a7e39495efa1a9e67a` | 1 (corpus-unique) |
| tbase.b00 | 308 | `488944514e5f6729b116e86692867158` | 5 (Defy_2021, Moto_G30, Moto_G9, Moto_G9_Power, Moto_G_Power) |
| tbase.b01 | 6,952 | `c7f07b59ebf41b2104f0f83db91314e7` | 1 (corpus-unique) |
| tbase.b02 | 348,285 | `a387372127f39f37ab57ff726cf3e012` | 5 (same five) |
| tbase.b03 | 68 | `a73bfb92de07d10d401f1812532c9d50` | 8 (adds G_Stylus_5G-2-2022, Moto_G_5G_2024) |
| tbase.b04 | 52 | `469aa816010c9c8639a9176f625189af` | 8 (same eight) |
| tbase.b05 | 52 | `55c3305e02c3f7fa2db0be81ad4556bb` | 5 (the five-device set) |
| tbase.b06 | 906 | `90f26852eb706e986fd7c615feb48240` | 8 (the eight-device set) |
| tbase.b07 | 52 | `55c3305e02c3f7fa2db0be81ad4556bb` | 5 (byte-identical to tbase.b05) |

- Identity [F, public]: `tbase` is Trustonic's TEE - Kinibi, formerly `<t-base`, formerly MobiCore (Synacktiv "Kinibi = t-base = Mobicore, mainly on MediaTek and Exynos SoCs"; Quarkslab's Samsung TrustZone deep dive locates the Kinibi firmware table by the `t-base` marker and ships an MCLF loader plus `tbase_loader`; Gal Beniamini's Project Zero series contrasts Kinibi with QSEE; ANSSI CC-2017_03 certifies `t-base-EXYNOS64-Android-311A-V004`; all fetched 2026-11-28). The split `.mdt`/`.bNN` container is the Qualcomm signed-PIL packaging of the Kinibi image on Qualcomm-based devices.
- Packaging prior art [F, code search 2026-11-28]: LineageOS `android_device_samsung_msm8916-common` `Android.mk` packages `TBASE_IMAGES := tbase.b00 tbase.b01 tbase.b02 tbase.b03 tbase.mdt` as firmware symlinks (69 code-search hits across Samsung/LG trees); LGE `android_device_lge_msm8937-common` packages the 7-file shape `tbase.b00-b06 + mdt`. Cebu and its seven Moto siblings carry the fullest 9-file shape (b00-b07 + mdt).
- **Container layout [F arithmetic]:** `tbase.b00` 308 = 52 + 8 x 32 - an ELF32 header plus 8 program-header entries; the ELF64 reading has no integral solution ((308-64)/56 = 4.357). So **cebu's tbase is an ELF32 image with e_phnum = 8** [I for the generational extension; the arithmetic itself is exact]. mdt = b00 + b01 exactly (308 + 6,952 = 7,260) [F]; b01 6,952 = 168 + 48x8 + 256 + 6,144 under the same metadata decomposition as fngap64's identically-sized b01 [I]. Segments b02-b07 are the payload (b02 348,285 B = 0.88% of family bytes is the TEE body), and `b05`/`b07` are byte-identical 52 B segments - the family's only internal md5 duplication [F].
- Census tension: `tbase.mdt`/`tbase.b00` carry db_type=ELF64 while the exact arithmetic gives ELF32 - the same class of detection error #1264 flagged for `venus.mdt`; flagged for the lead [F tension].
- Corpus span: 72 rows on exactly 8 devices, every one a Motorola db_path - bathena (Defy_2021), borneo (Moto_G_Power), caprip (Moto_G30), cebu, denver (Moto_G_Stylus_5G), fogo (Moto_G_5G_2024), guamp (Moto_G9), milanf (G_Stylus_5G-2-2022) - each carrying the complete 9-row shape [F, python-verified]. Every corpus carrier of a `tbase` set is a Moto device, and the roster is the Kryo 240 SM6115-adjacent Moto generation (capri, the SM4250 sibling, has none - #1264 recorded that caprip "adds a tbase.* TrustZone set that capri lacks") [I].
- ISA [I]: public Kinibi research describes the TEE as 32-bit on this class of SoCs (Black Hat USA 2019 "Breaking Samsung's ARM TrustZone": Kinibi 32-bit, formerly MobiCore/t-base); the ELF32 arithmetic corroborates; the target ISA of cebu's tbase.b02 payload is ARM (AArch32) per the TEE class - no disassembly performed.
- Trustlet absence [F]: the census carries zero `.tlbin` rows for cebu (Kinibi's trustlet file convention per the public research); where cebu's Kinibi trusted applications live (inside tbase.b02, or in files the census did not harvest) is [OPEN].

## Cluster D - `venus` video-firmware split set (13 rows, 759,876 B, 1.93%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| venus.mdt | 8,220 | `715b77c287ce9bc683a9e022a5544450` | 1 (corpus-unique) |
| venus.b00 | 692 | `7af3e305462fb0602a2ab6c7dc1415a5` | 4 (the radio cohort) |
| venus.b01 | 7,528 | `c7595e260fa42ab6eabaf55443bc71b5` | 1 (corpus-unique) |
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

- **The b11-b18 absence is STRUCTURAL, not a census gap** - #1264's four-line proof, extended to cebu with fresh sweeps this session: (1) size laws [F arithmetic]: mdt = b00 + b01 exactly (692 + 7,528 = 8,220) and b00 = 52 + 20 x 32 - an ELF32 header plus 20 program-header entries, so **e_phnum = 20**; the shipped set is exactly {mdt, b00..b10, b19} = 13 rows, i.e. phdrs 0-19 minus phdrs 11-18. (2) Public generational witness [F, parsed 2026-11-21 in #1264]: linux-firmware `qcom/venus-6.0/venus.mbn` (WHENCE line 7120) parses as ELF32 LE, e_machine 94 (EM_XTENSA), **e_phnum 20**, phdr 0 = PT_NULL p_filesz 692 (header table = cebu's b00 size exactly), phdrs 2-8 p_filesz = 292/20/20/20/20/24/16 - **cebu's b02-b08 sizes exactly, all seven** - phdr 9 = code, phdr 10 = data, **phdrs 11-18 all p_filesz 0**, phdr 19 p_filesz 32 (= cebu's b19 size). A p_filesz-0 PT_LOAD produces no `.bNN` file under the split convention (torvalds/linux `drivers/soc/qcom/mdt_loader.c` requests segments only when p_filesz > 0, recorded in #1258/#1264). (3) Corpus sweep [F, fresh this session]: zero `venus.b11`..`venus.b18` rows exist anywhere in the 33,917-row corpus; all 34 venus devices show either the complete 13-row shape (26 devices, cebu included) or the older shapes (the e_phnum-5 builds #1264 dated to the ARM9 era - b00 212 = 52 + 5 x 32 - shipping 6 census rows mdt + b00-b04 on OnePlus_7/7T/7T_Pro/7_Pro and Mi_A3, and mdt-only rows on Pixel_4A_5G/5/5A) - 371 rows total, matching #1264's count. (4) Metadata hash-zero rule [F, #2058 sec 4.5]: hash[i] = 0 exactly at indices {1, 11..18} on real venus files.
- Metadata algebra [I]: cebu b01 7,528 = 168 + 48x20 + 256 + 6,144 (RSA-2048-signed metadata over 20 phdrs) - the same decomposition #1264 fit on capri.
- Build-local structure: cebu's mdt, b01 are corpus-unique; b00/b02/b04/b09/b10 are byte-identical with the 4-device radio cohort (venus is part of the same radio build lineage as dsp.img [I]); the tiny segments are fleet-wide constants (b05/b06/b07/b08 on 30 devices, b03 on 23, b19 on 34 - the same spans #1264 recorded). `venus.b09` is 686,976 B here vs 686,672 on capri (+304 B, different bytes) and `venus.b10` is 56,016 B on both with different bytes - per-build payloads on the identical size skeleton [F].
- ISA [F, cited]: the venus container is e_machine 94 = EM_XTENSA (public build parsed in #1264; #2058 measured the same and corrected the repo's earlier "RISC-V" claim). Mainline binds this generation's core as AR50_LITE: torvalds master `arch/arm64/boot/dts/qcom/sm6115.dtsi` (fetched 2026-11-28) declares the venus node at 0x5a00000 with compatible **"qcom,sm6115-venus", "qcom,qcm2290-venus"** and memory-region `pil_video_mem`; #1264 recorded the driver data (`qcm2290_res`, `.vpu_version = VPU_VERSION_AR50_LITE`, `.fwname = "qcom/venus-6.0/venus.mbn"`, HFI 4XX, min_fw 6.0.55, venus-core.c lines 1200-1233) and the XTSS reset grouping `IS_AR50_LITE(core)` (venus-core.c line 260). No disassembly was performed; the ISA verdict rests on the e_machine byte and the kernel's reset path [I on the generational extension to cebu's own bytes].
- Census tension: `venus.mdt`/`venus.b00` db_type=ELF64 vs the ELF32 arithmetic and the public-build parse - the exact flag #1264 raised; it holds on cebu's identical cells [F tension].

## Cluster E - modem/image misc singles (2 rows, 635,743 B, 1.61%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| Data.msc | 628,723 | `748d97e582734ac644c1bf9cb9ac0b2e` | 1 (corpus-unique) |
| scuba_ipa_fws.mdt | 7,020 | `0358fa7c64344366f9b0adc1fac80512` | 1 (corpus-unique) |

- `Data.msc` sits in the modem firmware mount across 54 corpus devices (627,835-1,769,820 B range; cebu 628,723 - python-verified, the same span #1264 recorded). Its role is not publicly documented; #1228 carries an EFS/NV-container hypothesis [I]; a code search for `"Data.msc" kinibi OR tbase OR mobicore` returns 0 hits (2026-11-28), so no Kinibi link is established either. Honest status: hypothesis only, no format facts.
- `scuba_ipa_fws.mdt` is a **classification orphan**: its five segment files (b00 212, b01 6,808, b02 12,040, b03 128, b04 320) sit in the `modem` family while the mdt alone fell into `other` - the exact orphan pattern #1264 recorded for capri [F]. Inside cebu the scuba set is byte-comparable to the plain `ipa_fws` set (modem family, complete 6-row set): b00/b02/b03/b04 md5-identical, b01 and mdt differ at identical sizes 6,808/7,020 - a re-metadata'd build of the same IPA firmware under the scuba name [F md5s, python-verified this session]. `scuba` is the SM6115 platform codename (#1120, established); cebu's mdt bytes are its own build, corpus-unique as on capri.

## Cluster F - `cm*` WCN3950-branch Bluetooth firmware (7 rows, 74,150 B, 0.19%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| cmbtfw10.tlv | 4,803 | `505051a52545bffe76082c82adda3147` | 14 |
| cmbtfw11.tlv | 14,247 | `8ec02ba2343140c0d155ea251ef416ac` | 14 |
| cmbtfw12.tlv | 47,767 | `a8dd156b37758f1ebdb901c39346fe6b` | 4 (the radio cohort) |
| cmbtfw12.ver | 33 | `098275dc4edc0720b0402a1ca7ef69ed` | 4 (the radio cohort) |
| cmnv10.bin | 2,034 | `2dceb768ace4075997b5ebfcccd14bc8` | 14 |
| cmnv11.bin | 2,676 | `c22408ff6a58959d28a3a2ec4b35b024` | 14 |
| cmnv12.bin | 2,590 | `136df3aa5592995e2b08f10ac7b289d9` | 4 (the radio cohort) |

- Chip identity [F, established per-soc-method-plans.md and #1264/#1246, verified against mainline btqca.c case labels]: `cmbtfw*` = WCN3950. linux-firmware WHENCE (lines 5345-5352, fetched 2026-11-21 in #1264) lists the mainlined siblings under "Driver: qca - Qualcomm Atheros Bluetooth support for WCN3950 chips": `qca/cmbtfw12.tlv` (Version BTFM.CMC.1.2.0-00218-QCACHROMZ-2), `qca/cmbtfw13.tlv`, `qca/cmnv12.bin` + cmnv13 variants. This cluster is the Moto twin of #1246's Mi_A3 finding, cited not re-derived.
- Why they are in `other`: the bt family grammar captured the `cr*` and `ap*` prefixes (cebu's bt family: crbtfw11/20/21, crnv11/20/21, apbtfw10/11, apnv10/11 - 11 rows) while `cm*` fell through to the residual family [F]. Cebu therefore ships **three** Qualcomm combo-BT chip firmware branches at once [F, the same grammar artifact #1264 flagged for capri].
- Sharing: the 10/11 builds and cmnv10/11 are byte-identical across 14 devices spanning 9 vendors and 5 SoC generations - the python-verified roster this session is Defy_2021, Mi_A3, Moto_E7_Plus, Moto_G10, Moto_G30, Moto_G32, Moto_G42, Moto_G52, Moto_G9, Moto_G9_Power, Moto_G_Power, Moto_G_Stylus_5G, Phone_1, Pro_1X [F]. The 12-generation is per-build: cebu's `cmbtfw12.tlv` 47,767 B is shared only within the 4-device radio cohort; corpus sizes are Mi_A3 43,991, Moto_E7_Plus 44,895, Moto_G10 46,467, G32/G42/G52/G_Stylus_5G 47,307 (the mainline WHENCE size class per #1264), Phone_1/Pro_1X 47,655, Moto_G30 47,755, cohort 47,767 [F]. `cmbtfw12.ver` (33 B) is a version-record file only Moto devices carry. Unlike capri - whose cmnv12.bin pairs with the E7_Plus twin - cebu's `cmnv12.bin` pairs with the radio cohort [F].

## Cluster G - touchscreen firmware (5 rows, 430,568 B, 1.09%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| focaltech_ts_fw_dsbj.bin | 131,072 | `341ce83204018135d1802264b7fb8a27` | 1 (corpus-unique) |
| ICNL9911.bin | 59,048 | `4181444adc831a06230a2db8b7940df0` | 1 (corpus-unique) |
| tm_novatek_ts_mp.bin | 118,784 | `1623f54c2dd5d05783244a130d637115` | 1 (corpus-unique) |
| tm_novatek_ts_fw.bin | 118,784 | `e01e7d8855f171a326ad004808325dd7` | 1 (corpus-unique) |
| FT8006U_Pramboot.bin | 2,880 | `5fdb8ab988648d1697dde7e8b79dbc52` | 3 (Moto_G52, Moto_G9_Power, Moto_G_Power) |

- **Manifest match [F, fetched 2026-11-28]:** the five census rows match the cebu LineageOS manifest's "Touchscreen firmware" section one-to-one: `FT8006U_Pramboot.bin`, `ICNL9911.bin`, `focaltech-dsbj-ft8006s_aa-05-0000-cebu.bin:vendor/firmware/focaltech_ts_fw_dsbj.bin`, `novatek_ts_fw.bin:vendor/firmware/tm_novatek_ts_fw.bin`, `novatek_ts_mp.bin:vendor/firmware/tm_novatek_ts_mp.bin` (all also copied to recovery). The rename sources encode the controllers: the FocalTech file is the **FT8006s** controller firmware for the **dsbj** panel, device-tagged `cebu`; the Novatek pair is renamed onto the `tm_` prefix. The manifest also lists `NT36xxx_MP_Setting_Criteria_6026.csv` (Novatek mass-production criteria, variant 6026; borneo 601E, odessa 601F, capri 601D/602B per #1264) with **zero census rows** - it is a CSV, not a firmware blob [F divergence, recorded].
- Interface [F, code search 2026-11-28]: `tm` is a **panel supplier value**. PizzaG/android_device_motorola_milanf `recovery/root/system/bin/runatboot.sh` reads `/sys/devices/platform/soc/5e00000.qcom,mdss_mdp/drm/card0/card0-DSI-1/panelSupplier` and, for `== "tm"`, reflashes via sysfs: `echo 1 > /sys/class/touchscreen/primary/forcereflash; echo tm_novatek_ts_fw.bin > /sys/class/touchscreen/primary/doreflash` - the same sysfs reflash mechanism #1264 recorded for capri's `djn_novatek` pair (pnangn `load_touch.sh`, panel_supplier `tianma`). Cebu's own display calibration files name both panel variants - `qdcm_calib_data_mipi_mot_vid_dsbj_720p_678.xml` and `qdcm_calib_data_mipi_mot_vid_tm_720p_678.xml` [F manifest] - so cebu ships two Novatek/FocalTech panel SKUs plus a third controller (ICNL9911).
- ICNL9911 identity [F, code search 2026-11-28]: Chipone **ICNL9911** TDDI touch-controller firmware. 1ndevelopment/TWRP_tonga_device_tree `docs/stock-audit.md` documents the Chipone driver mapping hardware id to firmware - hwid `0x990160` -> `ICNL9916.bin`, hwid `0x991110` -> `/vendor/firmware/ICNL9911.bin` - requested via `cts_request_newer_firmware_from_fs()`, with the `icnl9916_tddi_mmi.ko` driver module (the `mmi` suffix is Motorola's build). The unrenamed `novatek_ts_fw.bin` name also exists on 6 other corpus devices (Defy_2021, Moto_E7_Plus, Moto_G9, Moto_G_5G_2024, Moto_G_Stylus_5G, Pixel_Tablet) - cebu's is the renamed `tm_` variant [F].
- FT8006U_Pramboot identity [F, code search 2026-11-28]: FocalTech **FT8006U** pre-boot ("pramboot") firmware, shipped in the Moto vendor trees for ocean, odessa and borneo (TheMuppets/proprietary_vendor_motorola vendor.mk files; LineageOS `android_device_motorola_borneo` - borneo being cebu's FT8006U trio partner Moto_G_Power). It is the pramboot stage the FocalTech upgrade flow loads before the main firmware [I for the flow ordering].
- The ts_fw/ts_mp pair is same-size (118,784 B) with different bytes [F]; mp reads as the mass-production variant [I]. The exact NT36xxx controller variant behind `tm_novatek_ts_fw.bin` is not in the firmware filename - only the criteria CSV's `6026` marker narrows it [OPEN].

## Cluster H - Awinic AW882XX speaker-amp firmware (2 rows, 1,680 B, 0.00%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| aw882xx_mono.bin | 1,536 | `9b889ee6204e7e0e54b4d5f9722b4129` | 1 (corpus-unique) |
| aw882xx_spk_reg.bin | 144 | `4c4315f5fd6cb18898a382d26de677e0` | 15 |

- The cebu manifest lists both under "Audio firmware" (vendor/firmware, fetched 2026-11-28) [F]. Awinic AW882XX smart-amp configuration/calibration per #2052 (the fleet audio doc: mainline parses Awinic ACF files via aw88395_lib.c; the Moto mono/spk_reg naming is the downstream Awinic-SDK driver's file set) [F + I].
- `aw882xx_spk_reg.bin` (144 B) is a fleet-wide byte-constant on 15 devices, all Moto-family (#1264's roster; python-verified count this session) [F]. `aw882xx_mono.bin` is a cebu-local build at 1,536 B - the same size as Moto_E7_Plus's build but different bytes (E7_Plus 1,536 vs capri 2,036 per #1264; cebu's md5 is unique) [F]. `aw882xx_mono_power.bin` exists corpus-wide only on Moto_G10; cebu has none [F].

## Cross-corpus facts

- The family is a residual catch-all, not a coherent firmware family: its clusters span five unrelated subsystems (radio partitions, two TEEs, video PIL, BT, touch, amp) and four locations [F].
- 16 of 50 rows are corpus-unique; the 34 shared rows resolve into: the 4-device radio cohort (dsp.img + venus b00/b02/b04/b09/b10 + cmbtfw12.tlv/.ver + cmnv12.bin - exactly 9 rows, python-verified), the fngap64 trio share (b00, b03-b07 - 6 rows, exactly {Moto_G10, Moto_G30, Moto_G9_Power}), the tbase five-device set (b00/b02/b05/b07) and eight-device set (b03/b04/b06), the FT8006U trio, the 14-device cm* 10/11 set, and the fleet constants (venus b03 23, b05-b08 30, b19 34; aw spk_reg 15) [F].
- The `other` family is cebu's largest by row count (50 vs modem 43) and holds 7.50% of the device's 524,628,698 census bytes; the three largest files (dsp.img 33,554,432 + fngap64.b02 2,621,656 + venus.b09 686,976) sum to 36,863,064 B = 93.63% of family bytes [F, python-verified].
- Sibling contrast: Moto_G10/capri (SM4250) has a camera-calibration cluster (5 rows), `aw882xx_mono_power.bin` and the `djn_novatek` touch pair, and NO tbase; cebu (SM6115) adds the `tbase` Kinibi set, a 5-file touch set and zero camera rows [F]. Moto_G30/caprip carries tbase like cebu (#1264) - the tbase presence tracks the SM6115-adjacent Moto generation, not the SoC alone (borneo/bathena are the same cohort) [I].
- All 8 `tbase` carriers and all 6 `fngap64` carriers ship complete split sets (9 rows each) - zero partial sets corpus-wide for either name [F].

## ISA and interface facts

- venus: Xtensa (EM_XTENSA 94) per the parsed public build (#1264) and #2058; kernel reset path XTSS for this generation (AR50_LITE grouped with IRIS2/IRIS2_1, venus-core.c line 260, recorded in #1264); cebu's DT compatible "qcom,sm6115-venus","qcom,qcm2290-venus" fetched this session [F].
- fngap64: 64-bit TrustZone application (ELF64 arithmetic on cebu's own b00; `ca64bit` in the public FP4 TA build string). The FP4 public instance runs on the applications processor under QSEE with a documented TCI command surface (0x00-0x23) and the Pangu R60C matching algorithm [F public prior art via #1264]; cebu's own TA bytes were not inspected - the target ISA of its executable segment is AArch64 per the TA class [I], no disassembly performed.
- tbase: Trustonic Kinibi TEE; ELF32 arithmetic (e_phnum 8); target ISA ARM (AArch32) per the 32-bit Kinibi class [I]; the MCLF trustlet/TEE-OS container format is publicly documented (Quarkslab's MCLF loader + `tbase_loader`, Synacktiv's Kinibi TA research) but cebu's own bytes were not inspected [N].
- cm* TLVs: Qualcomm combo-chip firmware in the TLV format the mainline btqca driver downloads to WCN3950 controllers; no format decode beyond the driver's handling [F for the driver interface, N for the format].
- touch bins: panel-variant controller firmware with a documented sysfs reflash interface (`forcereflash`/`doreflash` on `/sys/class/touchscreen/primary`) and the Chipone CTS `update_from_file`/`cts_request_newer_firmware_from_fs()` path [F, public trees]; FT8006U_Pramboot is the FocalTech pramboot stage [F filename + vendor trees, I flow].
- aw882xx bins: calibration/configuration data for the Awinic amp DSP, not executable firmware [I].
- prov.img/storsec.img/dsp.img: recorded db_type ELF64 on prov/storsec [F cell]; the ELF class of the device files was not verified (no payload fetched) [N].
- The census records `isa_identified` EMPTY and `interface_documented=n` on all 50 rows - honestly un-RE'd at row level; this doc's interface facts come from public trees, not from the blobs [F].

## Honest negatives ([OPEN])

- No payload of this device was fetched or analyzed (metadata-only; all 50 files exist in the corpus as hashes only). No binary was fetched this session - the public venus-6.0 parse, the FP4 TA documentation and the WHENCE records are cited from #1264's recorded 2026-11-21 fetches.
- Cebu's phdr-level facts (venus e_phnum 20 with phdrs 11-18 file-data-less; fngap64 ELF64 e_phnum 8; tbase ELF32 e_phnum 8) are derived from exact size laws plus the public generational witness - not from cebu's own mdt bytes. Program-header dumps of the real `venus.mdt`, `tbase.mdt` and `fngap64.mdt` remain the direct proof and are [OPEN].
- dsp.img content is unverified; which subsystems the 4-device-shared 32 MiB radio image carries, and its relationship to the modem-partition adsp/cdsp files (#1348 + the cdsp family), is [OPEN].
- Data.msc's role is a hypothesis (EFS/NV container per #1228 [I]); no public format documentation exists and no Kinibi association is established.
- Cebu's Kinibi trustlet set (.tlbin files) has zero census rows; whether TAs ride inside tbase.b02 or in unharvested files is [OPEN].
- The exact NT36xxx controller variant behind `tm_novatek_ts_fw.bin` (criteria CSV says 6026) and the `dsbj` panel-supplier string expansion are unrecorded [OPEN].
- cebu's fngap64 sensor pairing (Chipone vs FPC SKU) and TA build string are unknown; the FP4 public instance is a different device's build.
- The `AbovCapSense.BIN` (CapSense section), `dual_golden_depth.bin` and `vidhance_calibration` (vendor/etc/camera) entries in the cebu manifest have **zero rows anywhere in the 33,917-row corpus** (python sweep, this session) - the same harvest-exclusion pattern #1264 recorded for capri's camera files, here extended to AbovCapSense.BIN; unresolved, [OPEN].
- The `tbase.mdt`/`tbase.b00` and `venus.mdt`/`venus.b00` db_type=ELF64 cells conflict with the ELF32 arithmetic and (for venus) the public-build parse - census detection error or a non-ELF-class meaning of the field; flagged for the lead, extending #1264 [F tension].
- No Xtensa/AArch64/ARM32 disassembly was performed; no ISA claim rests on decoded instruction bytes.

## What would upgrade this finding

1. Extract the stock modem partition and radio partitions, byte-verify all 50 census md5s, and dump the ELF header tables of `venus.mdt` (8,220 B), `tbase.mdt` (7,260 B) and `fngap64.mdt` (7,464 B) - expect venus/tbase ELF32 e_phnum 20/8 (phdrs 11-18 file-data-less on venus) and fngap64 ELF64 e_phnum 8 - that converts all three structural [I]s into direct [F]s.
2. Parse cebu's `tbase.b02` (348,285 B, extracted copy, not committed) with the public Quarkslab MCLF loader / `tbase_loader` tooling to record the Kinibi TEE-OS load addresses and confirm the MCLF container.
3. Dump the 32 MiB `dsp.img` and compare against the guamp/Defy_2021/G_Power builds to settle what the radio `dsp` partition carries and where the 4-device build diverges.
4. Byte-compare cebu's `cmbtfw12.tlv` (47,767 B) against pinned linux-firmware `qca/cmbtfw12.tlv` releases to date the device's WCN3950 build.
5. Trace the `AbovCapSense.BIN`/`dual_golden_*`/`vidhance_calibration` harvest exclusion and the ELF64-cell detection on ELF32 containers in the census builder.
6. RE the FocalTech pramboot flow (`FT8006U_Pramboot.bin`, 2,880 B) and the Novatek sysfs reflash TLV grammar against the public FocalTech/Novatek driver sources.

## RULE 0 record (2026-11-28)

- CLAIM posted 2026-11-28T18:53:29Z as the first comment (confirmed first by re-read; no other agent claimed).
- SEARCH (Gate -1) posted 2026-11-28; NO-PRIOR-ART (Gate 0) posted 2026-11-28 with the precise delta stated (component-level public artifacts cited as evidence anchors; the device-family census itself is new). Work started only after both gates.
- All census numbers are python3 -I/awk outputs on `coverage-matrix.csv` at feat/open-device-site eb3b8c2 (33,917 data rows), this session; every sum re-verified with python3 before writing. Web and GitHub fetches dated 2026-11-28 (LineageOS cebu proprietary-files.txt, torvalds sm6115.dtsi, TheMuppets cebu-vendor.mk, milanf runatboot.sh, tonga stock-audit.md, Kinibi research pages, code searches); cited recorded fetches: #1264 (venus-6.0 ELF parse, WHENCE lines 7120 and 5345-5352, mdt_loader line records, FP4 fngap64 TA documentation, pnangn load_touch.sh, capri census), #1348 (cebu identity: XT2091/SM6115/GSMArena/LOS wiki, stock build, census scope), #2058 (venus ISA + metadata algebra), #2052 (Awinic fleet), #1240 (jsn schema), #946 (db_type mislabel caveat), #1120 (scuba = SM6115), #1144 (modem-riding families), #1228 (Data.msc hypothesis), #1258 (bengal size laws).

Nothing in this document is legal advice; no proprietary payload bytes were fetched, stored or committed - only sizes, md5s, counts, public-source quotations and arithmetic derivations.
