# motorola Moto_G84_5G (bangkk) - `other` family status (61 rows - PRESENT as the residual catch-all across 6 locations; 11 clusters, 56,127,445 B, 61 distinct md5s with zero internal duplication, 24 corpus-unique rows; three complete 8-phdr TrustZone-app split sets fell through the tz grammar; the venus b11-b18 absence is STRUCTURAL; the evass/vpu20 mdt-only quintet is the PROVEN 5-of-110 census gap of #1300 re-witnessed on bangkk's own dependency manifest)

Analysis date: 2026-11-28. Analyst: ZC-1 (issue [#1336](https://github.com/adineo-cmd/open-device/issues/1336)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, feat/open-device-site b557846, verified byte-identical at 0694ee8), `upstream-contribution/blob-database/device-inventory.csv`, sibling device docs docs/devices/motorola/Moto_G84_5G/adsp.md (#1330, same device, identity table cited), docs/devices/motorola/Moto_G34_5G/other.md (#1300, same-generation twin - TA identities, container laws and the evass/vpu20 census-gap proof cited, not re-derived), docs/devices/motorola/Moto_G10/other.md (#1264, venus structural proof), docs/devices/motorola/Moto_G30/other.md (#1282, radio-trio fleet constants), in-repo fleet research research/fleet/other-misc.md, other-media.md, other-nfc.md, other-camera.md (the #2058 set, all [F] measured, cited via #1300/#1282) and research/laptop/qualcomm-adsp-mdt-hash-attestation.md (#828, public mdt anchors), LineageOS `android_device_motorola_bangkk` `proprietary-files.txt` and `lineage.dependencies` (lineage-22.2, raw.githubusercontent, fetched 2026-11-28; manifest header "All unpinned blobs are extracted from bangkk_g V1TC35H.88-16"), `android_device_motorola_sm6375-common` `proprietary-files.txt` (fetched 2026-11-28; header fogos build), TheMuppets `proprietary_vendor_motorola` odessa/nairo vendor.mk fragments (GitHub code search, fetched 2026-11-28), public spec pages (GSMArena, PhoneArena, Motorola spec sheets via web search 2026-11-28), LWN article 1085569 and LKML 2611.2/00120 (s3fwrn5 S3NRN4V patch discussion, web 2026-11-28), egistec.com (web 2026-11-28). No device payload was fetched or committed; no binary was parsed beyond what the cited in-repo research already measured. Every number is command output or a recorded fetch; sums re-verified with python3 this session.

**Verdict: the `other` family is PRESENT on Moto_G84_5G as the census remainder - 61 rows, 56,127,445 B, 61 distinct md5s (zero internal duplication), 24 corpus-unique rows (39.34%), all P3, spread over 6 locations and 11 clusters of unrelated subsystems.** The three modem firmware-mount TrustZone-app split sets (`egisfod64`, `eseservice`, `gpqese`, 27 rows, 13.85%) are each structurally complete 9-row sets - mdt = b00 + b01 exactly, b00 sizes giving two ELF64 e_phnum 8 containers and one ELF32 e_phnum 8 container by the in-repo b00 law. The radio partition trio (3 rows, 60.48%) carries a 32 MiB `dsp.img` that is byte-identical across the four-device Moto mid-tier generation set. The `venus` video firmware (13 rows, 1.36%) is complete with the b11-b18 absence STRUCTURAL per the #1264 public-build proof. The evass/evass-lt/vpu20 mdt-only quintet (5 rows, 0.07%) is the **proven census gap** of #1300 re-witnessed on bangkk: bangkk's device-tree dependency `android_device_motorola_sm6375-common` packages 110 files for these five stems and the census holds 5. The camera/AI cluster (4 rows, 22.19%, dominated by the 11,658,568 B `SwadAIMod.bin`) and the peripheral clusters (touch pair, Samsung NFC triple, Awinic amp + SAR pair, WLAN debug pair) complete the family. Three census-grammar artifacts are recorded: three of bangkk's eight TrustZone-app split sets live in `other` because no grammar keyword matches their stems, the evass/vpu20 harvest captured the mdt shells only, and `unified_ksqs.bin` carries the camera subfamily inside the GPU kernel-cache directory with db_type FIRMWARE6.

## Device identity

| fact | value | source |
|---|---|---|
| model | Motorola Moto G84 5G, XT2347 | #1330 identity table [F]; public spec pages (GSMArena, PhoneArena; fetched 2026-11-28) [F] |
| codename | `bangkk` (db_path `motorola/bangkk/...`, LineageOS wiki, device tree agree) | coverage-matrix.csv + device-inventory.csv [F]; #1330 [F] |
| SoC | Qualcomm **SM6375 Snapdragon 695 5G** (6 nm), Adreno 619 | inventory cell [F]; #1330 identity verification [F]. **The inventory SoC cell is CORRECT for this device**; `android_device_motorola_bangkk/lineage.dependencies` lists exactly one dependency, `android_device_motorola_sm6375-common` (re-fetched 2026-11-28) [F] |
| display | 6.5" pOLED, 120 Hz, FHD+ | public spec pages (GSMArena, PhoneArena; fetched 2026-11-28) [F] |
| fingerprint | **under-display optical** reader | public spec pages (GSMArena, PhoneArena, Motorola spec sheet; web search 2026-11-28) [F] - decisive for the `egisfod64` cluster below |
| stock build | `bangkk_g V1TC35H.88-16` | LineageOS bangkk proprietary-files.txt header (fetched 2026-11-28) [F]; agrees with #1330 |
| census scope | 345 rows in 9 families (wifi 99, other 61, tz 50, modem 47, adsp 44, bt 14, cdsp 12, gpu 10, boot 8; sum 345 = inventory `blob_rows_devices_sql`) | coverage-matrix.csv + device-inventory.csv [F]; #1330 |
| priority | P3 on all 61 `other` rows | coverage-matrix.csv [F] |

Inventory flags for the lead: (a) `released_year` EMPTY for bangkk (data hygiene, already flagged in #1330) [F]; (b) `extract_status_22.2` = "fails" while the matrix carries the complete 345-row census - the same data-hygiene question #1276/#1282 raised, unresolved [F]; (c) no new wrong SoC cells discovered among this doc's sharing cohorts (the empty/ambiguous cells of G_Stylus_5G-2-2022, Moto_G_Stylus_5G, Moto_G_5G_2024 were adjudicated in #1330/#1294 and are re-cited, not re-derived) [F].

## Where the family lives and the census grammar [F]

| db_path | rows | bytes |
|---|---|---|
| `motorola/bangkk/radio` (partition images) | 3 | 33,947,648 |
| `motorola/bangkk/modem/image` (firmware mount) | 42 | 9,180,302 |
| `motorola/bangkk/vendor/firmware` | 10 | 540,800 |
| `motorola/bangkk/vendor/etc/camera` | 3 | 11,658,770 |
| `motorola/bangkk/vendor/etc` | 2 | 3,568 |
| `motorola/bangkk/vendor/gpu/kbc` | 1 | 796,357 |
| total | 61 | 56,127,445 |

Subfamily split: misc 36 rows, media 16, camera 4, nfc 3, touch 1, audio 1 (python-verified, this session). All 61 rows have `isa_identified` EMPTY, `interface_documented=n`, `sha256_if_listed` EMPTY. Recorded db_type distribution: 15 rows carry `ELF64` - the nine mdt files of clusters B/C/D/E/F (egisfod64, eseservice, gpqese, venus, vpu20 x3, evass, evass-lt), the four split-set b00 header files (egisfod64, eseservice, gpqese, venus) and prov.img + storsec.img; the NFC triple carries `NFC`, `unified_ksqs.bin` carries `FIRMWARE6`, `aw87xxx_acf.bin` carries `AUDIOAMP`, `aw963xx_reg_0.bin` carries `PROXIMITY`, and the remaining 40 rows carry `UNKNOWN`. Per the lead's corrections recorded in #1300 (in-repo commits 8e23de3, 3b7e74d): `ELF64` is a 4-byte `\x7FELF` prefix sniff (librephone/device_files.py:222), not an ELF-class read, and `UNKNOWN` is the classifier's fallback return - neither is a class claim. The label is demonstrably a sniff here too: venus.b00 (692 = 52 + 20 x 32) and gpqese.b00 (308 = 52 + 8 x 32) are ELF32-shaped by the exact size law yet carry the `ELF64` cell [F tension, third instance after #1282/#1300].

Grammar note: the lab's family grammar (research/soc/per-soc-method-plans.md:415) files tz = tz/keymaster/qsee/cmnlib/hyp/devcfg/uefisecapp/featenabler/hdcp/widevine/soter/smplap. bangkk's tz family (50 rows) captured exactly five 9-row split TrustZone-app sets (featenabler, loadalgota64, dxhdcp2, hdcpsrm, soter64) plus the tz/devcfg/uefisecapp/keymaster/hyp image shells (python stem count, this session) - bangkk ships **eight** TrustZone-app split sets and three of them (`egisfod64`, `eseservice`, `gpqese`) match no grammar keyword and fell into `other` [F; the same fall-through pattern as #1300's four-of-nine on fogos and #1264's cm* Bluetooth finding]. modem/image is where the trustlets live corpus-wide (research/fleet/other-misc.md sec 2.2, cited via #1300) [F].

## Cluster A - radio partition image trio (3 rows, 33,947,648 B, 60.48%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| dsp.img | 33,554,432 | `ea72c373bb045e2976e388b3b6a7df30` | 4 (Edge_30_Neo, Moto_G34_5G, Moto_G84_5G, Moto_G_5G_2024) |
| prov.img | 262,144 | `e6a07da9033eb138198c56d4c8a0a925` | 1 (corpus-unique) |
| storsec.img | 131,072 | `c2458bc89e34c131879f25888f1042d9` | 1 (corpus-unique) |

- The three size classes are the #1282 fleet constants, re-swept at the current commit this session: `dsp.img` exists on 61 corpus devices - exactly 32 MiB on 23 devices of the SD425/SM6115/SM6225/SM6375 class and 64 MiB on 38; `prov.img` on 21 (10 at 258,048, 11 at 262,144); `storsec.img` on 28 (10 at 126,976, 11 at 131,072, 6 at 24,576, 1 at 20,480). bangkk rides the 32 MiB / 262,144 / 131,072 classes [F]. Flash flow per #1282/#1264: CalyxOS `factory/hawao/flash-base.sh` runs `fastboot flash dsp_a/b dsp.img` etc. - Motorola radio-package partition images [F cited].
- **bangkk's dsp.img is NOT corpus-unique** - it is byte-identical across {Edge_30_Neo (miami, SM6450), G34 (fogos, SM6375), G_5G_2024 (fogo, SM4375)}: exactly the 4-device Moto mid-tier generation set #1300 already recorded for fogos' dsp.img, with bangkk as its fourth member. This refines #1264's per-device-uniqueness reading for the SM4250/SM6115 generation: the 2022-2024 mid-tier generation ships one shared 32 MiB factory DSP image across devices and SoCs [F md5s; I packaging reading]. Content is not verifiable from the census (one opaque image, no payload fetched) - the same [OPEN] as #1282/#1300.
- prov.img and storsec.img are corpus-unique builds of fleet-standard sizes - the per-device pattern of #1264/#1282 holds for the two smaller radio images [F].

## Cluster B - `egisfod64`, the Egis fingerprint (FOD) TrustZone app (9 rows, 7,677,109 B, 13.68%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| egisfod64.mdt | 7,464 | `f2a1dbf9869440b93ec38668c0891bd1` | 1 (corpus-unique) |
| egisfod64.b00 | 512 | `6d77e504b1e5ade432d45a47c0308c29` | 1 (corpus-unique) |
| egisfod64.b01 | 6,952 | `59e53820fdc356e815f06a3483bb4d01` | 1 (corpus-unique) |
| egisfod64.b02 | 3,526,272 | `24236dab022f57a989288d37ef0b2b59` | 1 (corpus-unique) |
| egisfod64.b03 | 210 | `148d245231ff9f8a3e6bf6731b5b4db6` | 1 (corpus-unique) |
| egisfod64.b04 | 4,015,072 | `59e29a6134c6375784578e9bed225b8e` | 1 (corpus-unique) |
| egisfod64.b05 | 2,216 | `a96a2f4a1a96852d581d752d5fd20f11` | 1 (corpus-unique) |
| egisfod64.b06 | 304 | `b2380387725436da9a533510e5132944` | 1 (corpus-unique) |
| egisfod64.b07 | 118,107 | `696f72b32ae241611a9dc82a3698f56e` | 1 (corpus-unique) |

- **Container layout [F arithmetic + in-repo law]:** a complete 9-row split image - mdt = b00 + b01 exactly (512 + 6,952 = 7,464; python, this session), and `egisfod64.b00` 512 = 64 + 8 x 56 - the exact size of an ELF64 header (64 B) plus 8 program header entries (56 B each); the ELF32 reading has no integral solution ((512-52)/32 = 14.375). By the in-repo b00 law (research/fleet/other-misc.md sec 3.2: `b00 == e_ehsize + e_phnum x e_phentsize`, verified 76/76 on disk, no b00 size admits both readings; cited via #1300) this is an **ELF64 image with e_phnum = 8**, the "eight-part AArch64 TA" class; in-repo measurement (other-misc.md sec 3.1) put e_machine 183 (AArch64) on 35/35 ELF64-class mdts on disk [I class extension]. bangkk's 9-row set is structurally complete for its build [I via the shipped-set equality of the 8 file-backed phdrs + the header-riding mdt, the same argument #1264 applies to fngap64].
- **Identity [I, public witnesses]:** `egisfod64` is the Egis Technology fingerprint TrustZone application - "fod" is Egis' fingerprint-on-display product line (egistec.com lists under-display FOD sensors, fetched 2026-11-28), and the G84 5G carries an under-display OPTICAL fingerprint reader per public spec pages (GSMArena, PhoneArena, 2026-11-28) [F]. The bangkk LineageOS manifest packages `android.hardware.biometrics.fingerprint@2.1-service-ets` + its .rc (lines 237-238) and NO other fingerprint HAL (no fpc, no goodixservice - grep, this session) [F]. The `-ets` service is Motorola's Egis fingerprint HAL: TheMuppets `proprietary_vendor_motorola` odessa and nairo vendor.mk ship `biometrics.fingerprint@2.1-service-ets` paired with `vendor/bin/hw/egis_ident` (GitHub code search, fetched 2026-11-28) [F]. The manifest-to-TA linkage is the same pattern #1264 evidences for fngap64 and #1300 for goodixfp [I linkage]. This is bangkk's fingerprint trustlet, not a modem/TZ os image.
- **Fleet context [F]:** the stem exists on exactly 4 corpus devices - bangkk plus Edge_30 (dubai), Edge_30_Fusion (tundra), Edge_30_Neo (miami), all OLED-display Moto devices with under-display readers [I on the display reading] - and every one of bangkk's nine rows is corpus-unique (per-device signature over the whole set; the payload-bearing b02 3,526,272 + b04 4,015,072 = 7,541,344 B = 98.23% of the cluster). GitHub code search for `egisfod64` returns zero hits (2026-11-28) - no public device tree, dump list or decode; the census is the only public record of bangkk's build [F negative].
- Metadata-segment algebra [I, applying #1264/#1300's 6,952 decomposition]: b01 = 168 + 48 x 8 + 256 + 6,144 (48-byte hash entries over 8 phdrs, RSA-2048 signature, one 6,144 B cert chain; python-verified) - identical size to the eseservice.b01 below and to capri's ELF64 fngap64.b01 (#1282).

## Cluster C - `eseservice`, the eSE service TrustZone app (9 rows, 54,641 B, 0.10%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| eseservice.mdt | 7,464 | `8c0465b2f541827ff8d4a414a21b5ef2` | 1 (corpus-unique) |
| eseservice.b00 | 512 | `02d53c297e0b47f409dddf9824562212` | 4 (Edge_30_Neo, Moto_G34_5G, Moto_G84_5G, Moto_G_5G_2024) |
| eseservice.b01 | 6,952 | `1c821e91b0e16b48c6f8949b0ee467a0` | 1 (corpus-unique) |
| eseservice.b02 | 29,340 | `7a5edd1017536addd1b4f06e948046d7` | 4 (same Moto set) |
| eseservice.b03 | 230 | `5f451fa4f86de4d5a628652b7a6abfff` | 15 |
| eseservice.b04 | 3,200 | `3325bfba3bf5a39a8782e0a46c0a5c09` | 4 (same Moto set) |
| eseservice.b05 | 360 | `59b42847718e0041d916f56118133f90` | 4 (same Moto set) |
| eseservice.b06 | 304 | `20e41775882815349a7a089dcbfa47d4` | 4 (same Moto set) |
| eseservice.b07 | 6,279 | `e264a14f14f5d39465a2686f0bbcca5e` | 4 (same Moto set) |

- **Container layout [F arithmetic + law]:** complete 9-row set; mdt = b00 + b01 (512 + 6,952 = 7,464) and b00 512 = 64 + 8 x 56 -> **ELF64, e_phnum = 8** [F; I AArch64 class as cluster B].
- **Identity [F public trees + I linkage]:** the eSE (embedded Secure Element) service TA. research/qualcomm/docs/trustzone-census.md (cited via #1300) identifies the corpus TA `05B04A44-...` by its `CESEService_*` strings as a GlobalPlatform SE service TA; a Xiaomi myron recovery script `secure-element-ta-setup.sh` (GitHub code search, fetched 2026-11-28) verifies `st_eseservice.b00 eseservice.b00 gpqese.b00` as its key secure-element TAs [F]. bangkk pairs this TA with the Samsung S3NRN4V NFC/SE controller (cluster J) - the TA services the secure element over the NFC silicon [I linkage].
- **Sharing structure [F]:** identical to fogos' (#1300): the mdt and b01 (signature-bearing shell + hash segment) are build-local, while b00/b02/b04/b05/b06/b07 are byte-identical across the Moto 4-set {Edge_30_Neo, G34, G_5G_2024, G84_5G} and b03 reaches 15 devices (Moto + OnePlus_9 generation + Realme + FP5, roster swept this session). The stem itself is carried by 26 corpus devices spanning Motorola, Xiaomi, OnePlus, Realme, Fairphone and Poco [F].

## Cluster D - `gpqese`, the GlobalPlatform SE TrustZone app (9 rows, 39,867 B, 0.07%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| gpqese.mdt | 7,260 | `1735b7c97f0cad120334e67d80ff2668` | 1 (corpus-unique) |
| gpqese.b00 | 308 | `7b9ab1d2fe451b980b5afa214de4413f` | 6 (Edge_30_Neo, G_Stylus_5G-2-2022, Moto_G34_5G, Moto_G82_5G, Moto_G84_5G, Moto_G_5G_2024) |
| gpqese.b01 | 6,952 | `c7c7171f0bd3d122ccdfa2551e22dbe9` | 1 (corpus-unique) |
| gpqese.b02 | 20,720 | `c77bcca40abcd12abcae380dc956de6d` | 10 (the Moto 6-set + Nord_CE2, Nord_CE3, Realme_10_Pro, Realme_9_Pro) |
| gpqese.b03 | 196 | `3fa41f550656b39dd116c97a1fca2bc7` | 16 (that 10-set + Edge_30_Fusion, FP5, Moto_G200, OnePlus_9, OnePlus_9_Pro, OnePlus_9RT) |
| gpqese.b04 | 556 | `79bdebbb78bc5eb40027744b255fad11` | 10 (same 10-set) |
| gpqese.b05 | 248 | `a66722cdb5c3893d0a3c4137fe73a91c` | 10 (same 10-set) |
| gpqese.b06 | 152 | `10aab9887cb29bf6c53393f6336fef0f` | 10 (same 10-set) |
| gpqese.b07 | 3,475 | `ca0ad6405754f506af7d307a0198c845` | 10 (same 10-set) |

- **Container layout [F arithmetic + law]:** complete 9-row set; mdt = b00 + b01 (308 + 6,952 = 7,260) and b00 308 = 52 + 8 x 32 -> **ELF32, e_phnum = 8** (the ELF64 reading has no integral solution, (308-64)/56 = 4.36). Note the census db_type on mdt/b00 is `ELF64` - contradicted by the exact 52+8x32 arithmetic; the sniff-not-class tension above [F tension]. The interior layout of the ELF32 b01 (also exactly 6,952 B) is [OPEN] per #1300.
- **Identity [F public trees + I linkage]:** the GlobalPlatform-qualified SE service TA - trustzone-census.md (via #1300) ties corpus TA `FD719D50-...` to `GPQESE_Open/Transceive` strings; a public Qualcomm sdm660 trustzone_images build tree carries `trustzone_images/build/ms/bin/PIL_IMAGES/SPLITBINS_KAJAANAA/unsigned/gpqese.flist` (GitHub code search, fetched 2026-11-28) - gpqese is a standard Qualcomm-built PIL SPLITBIN trustlet, not a Moto-specific artifact [F]. The exact SE runtime it serves on bangkk is [OPEN].
- **Sharing structure [F]:** b02/b04/b05/b06/b07 byte-identical across a 10-device Moto+OnePlus+Realme set, b03 on 16 devices spanning the OnePlus_7/9 generations, Xiaomi 12S class, FP5 and Moto flagships; b00 on the Moto 6-set (adds milanf and G82 to the 4-set); mdt and b01 build-local. The stem is carried by 28 corpus devices - the widest-shared TA in bangkk's `other` [F].

## Cluster E - `venus` video-firmware split set (13 rows, 762,500 B, 1.36%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| venus.mdt | 8,220 | `ccb632e545261a5e06d772d723a24e4a` | 1 (corpus-unique) |
| venus.b00 | 692 | `2159951a62cef6c2beb4cdb48a2fbf5b` | 4 (Edge_30_Neo, Moto_G34_5G, Moto_G84_5G, Moto_G_5G_2024) |
| venus.b01 | 7,528 | `3dad35ca7cd5afa0e9d711ecaf6f68c3` | 1 (corpus-unique) |
| venus.b02 | 292 | `21d3e0d95b3268d264c7064738c9f3ee` | 8 (the 695-class set) |
| venus.b03 | 20 | `4344e840708282eccd554f7d244c7e63` | 23 |
| venus.b04 | 20 | `65528c869d267519dd7acbd3f3076f74` | 8 (same set) |
| venus.b05 | 20 | `f05c4f03a9283589091c31be065c6fed` | 30 |
| venus.b06 | 20 | `d81a5c71adbe6aae61e4b4a8e121e446` | 30 |
| venus.b07 | 24 | `eb667b725e1602ba8b9300293a4a2272` | 30 |
| venus.b08 | 16 | `ec2d6ced2030acafa2b680b83eb3ab63` | 30 |
| venus.b09 | 689,472 | `7f88c4db221fc59173248db0749b916d` | 8 (same set) |
| venus.b10 | 56,144 | `c3fc25b6703a35fcf04f4c87a29e31af` | 8 (same set) |
| venus.b19 | 32 | `0d68af0904dd698b16ffc9cd28b9b0c8` | 34 |

- **Container layout [F arithmetic]:** mdt = b00 + b01 exactly (692 + 7,528 = 8,220) and b00 = 52 + 20 x 32 - ELF32 header + 20 program headers -> **e_phnum = 20** (ELF64 reading has no integral solution, (692-64)/56 = 11.21). mdt = b00 + b01 is the split-PIL metadata law (mdt keeps phdr 0 + the hash segment; torvalds/linux `drivers/soc/qcom/mdt_loader.c` `qcom_mdt_read_metadata()`, public anchors per #828) [F].
- **The b11-b18 absence is STRUCTURAL, not a census gap** (established in #1264 for capri, re-proven for fogos in #1300; bangkk's build has the identical shape and the identical public anchors). (1) Size laws above [F]. (2) Public generational witness [F, #1264's parse]: linux-firmware `qcom/venus-6.0/venus.mbn` is ELF32 LE, e_machine 94 (EM_XTENSA), e_phnum 20, phdrs 2-8 p_filesz 292/20/20/20/20/24/16 - bangkk's b02-b08 sizes match all seven exactly [F sizes] - phdrs 11-18 all p_filesz 0 (a filesz-0 PT_LOAD produces no `.bNN` file per the loader rule), phdr 19 = 32 B (= b19). (3) Corpus sweep re-verified: zero `venus.b11`..`venus.b18` rows exist anywhere in the 33,917-row matrix (grep -c 0, this session) [F]. (4) The #1264/#2058 metadata hash-zero rule {1, 11-18} [F cited]. The 13-row census is the complete shipped set.
- **ISA [F, cited]:** Xtensa (EM_XTENSA 94) per the public build parse in #1264 and #2058; the SM6375 video core is the AR50 Lite generation - the downstream driver patch (14sea/sunstone-linux 0039, cited via #1300) registers `qcom,sm6375-venus` with `.fwname = "qcom/venus-6.0/venus.mbn"`, HFI 4XX, `VPU_VERSION_AR50_LITE`; mainline sm6375.dtsi reserves `pil_video_mem` 0x500000 = 5,242,880 B (cited via #1300) [F; no disassembly performed here].
- **Sharing is generational [F]:** bangkk rides the same 695-class build as #1300's fogos: payload segments b02/b04/b09/b10 byte-identical across the 8-device three-OEM set {Edge_30_Neo, G34, G_5G_2024, G84_5G, Nord_CE2, Nord_CE3, Realme_10_Pro, Realme_9_Pro}; b00 only inside the Moto 4-subset; mdt/b01 build-local; tiny segments fleet constants (b05-b08 on 30, b03 on 23, b19 on 34). venus.b09 (689,472 B, 90.42% of the cluster) is the largest non-radio, non-TA payload. Metadata algebra [I, #1264 decomposition]: b01 7,528 = 168 + 48 x 20 + 256 + 6,144 (RSA-2048-signed metadata over 20 phdrs; python-verified).

## Cluster F - evass/evass-lt/vpu20 mdt-only quintet (5 rows, 40,340 B, 0.07%) - the proven 5-of-110 census gap, re-witnessed on bangkk

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| evass.mdt | 8,068 | `2475ccea0aad83d9cd92aaeee3432d7a` | 13 |
| evass-lt.mdt | 8,068 | `1a5a853c7fae82a58effe0e86d865002` | 13 (different set: Edge_20/2021/30, Edge_30_Fusion, Edge_30_Neo, G_Stylus_5G-2-2022, Moto_G200, Moto_G34_5G, Moto_G82_5G, Moto_G84_5G, Moto_G_5G_2024, Moto_G_Stylus_5G, Xperia_5_III) |
| vpu20_1v.mdt | 8,068 | `fc7c6aa3fcfad7d21f4b981f3e50948e` | 7 (Edge_30_Neo, G_Stylus_5G-2-2022, Moto_G34_5G, Moto_G82_5G, Moto_G84_5G, Moto_G_5G_2024, Moto_G_Stylus_5G) |
| vpu20_2v.mdt | 8,068 | `612c2f6d7dbbe57b3d0bf7a5f54945b1` | 7 (same 7-set) |
| vpu20_4v.mdt | 8,068 | `7f0db1fcb677464666f0916249d474ad` | 7 (same 7-set) |

- All five mdts are 8,068 = 692 + 7,376 exactly (python, this session) - the 20-phdr ELF32 P-384 shell class of #1300's decomposition (692 + 168 + 960 + 104 + 6,144). Corpus-wide evass.b00 rows are 692 = 52 + 20 x 32, so **e_phnum = 20** for the evass container (other-misc.md sec 3.2 groups evass.b00 with the adsp/cvpss/venus 692 law, cited via #1300) [F cited]. All evass/vpu20 rows corpus-wide sit in the `other` family (sweep, this session).
- **THE CENSUS GAP IS PROVEN, NOT HYPOTHESIZED, AND IT APPLIES TO BANGKK.** bangkk's `lineage.dependencies` pulls in `android_device_motorola_sm6375-common` (fetched 2026-11-28) [F], whose `proprietary-files.txt` (header: fogos' own stock build; fetched 2026-11-28) packages under `vendor/firmware/` exactly 110 files for these five stems: `evass.b00`-`b19` + `evass.mbn` + `evass.mdt` (22), `evass-lt.b00`-`b19` + `evass-lt.mbn` + `evass-lt.mdt` (22), and `vpu20_1v/2v/4v` each as `b01`-`b19` + `.mbn` + `.mdt` + `_unsigned.mbn` (22 each; 22 x 5 = 110, line counts re-grepped and re-composed this session). The census holds **5 of those 110 rows** - the stock build demonstrably ships 105 further files (20-segment split sets + signed monolithic `.mbn` builds + unsigned monoliths) that the matrix does not record. This is a **census gap** (harvest captured the mdt shells only), not a structural absence - the opposite polarity of cluster E's b11-b18 proof. Full evass segment sets exist in the matrix only on 3 devices (Edge_30_Fusion, Edge_40_Pro, Moto_G200) and full vpu20 segment sets only on 3 (Edge_30, Edge_30_Fusion, Moto_G200) - the harvest pattern is fleet-wide (#1300, re-swept this session) [F]. Flagged for the lead.
- **Identity [F container, I role, per #1300]:** vpu20 is the VPU 2.0 video-processing-unit firmware family; #2058 measures the vpu20 containers as ELF32 with e_machine 94 (EM_XTENSA) and corrects the repo's earlier RISC-V label. evass: 20-phdr ELF32 PIL container; the role reading is less settled (other-misc.md sec 2.2's name-based table says "motor/VAD TA" while sec 3.2's ELF law groups evass.b00 with the DSP-image class; Qualcomm documents an EVA subsystem with firmware CVEs) [I]; the exact runtime consumer on SM6375 is [OPEN]. Public device trees (Fairphone FP5, Xiaomi garnet/veux/sky, Nothing Phone 2, Lenovo halo; GitHub code search 2026-11-28) package the full sets - standard Qualcomm vendor-firmware stems [F].
- Why the sm6375-common manifest ships no vpu20 `b00` while evass ships one (and corpus vpu20 b00 rows exist for dubai/xpeng/tundra) is [OPEN] per #1300, still unresolved.

## Cluster G - modem/image misc pair (2 rows, 646,185 B, 1.15%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| Data.msc | 640,729 | `d8113c18f808c5254e2e81c3749e451e` | 3 (Edge_30_Neo, Moto_G84_5G, Moto_G_5G_2024) |
| gptauuid.xml | 5,456 | `0c0febcdcf732239e177f19849b34365` | 12 (Edge_30_Fusion, Edge_30_Neo, G_Stylus_5G-2-2022, Moto_G200, Moto_G34_5G, Moto_G82_5G, Moto_G84_5G, Moto_G_5G_2024, Moto_G_Stylus_5G, OnePlus_9, OnePlus_9RT, OnePlus_9_Pro) |

- `Data.msc` is a WLAN debug-message string catalog, format `<id>,<severity-flags>,[ <source-file> : <line> ] <format string>`, measured in-repo on the FP6 copy (other-misc.md sec 4.5, cited via #1300) [F cited]. Corpus span 54 devices in the modem mount, sizes 627,835-1,769,820 B (#1264/#1300; re-swept this session) [F]. bangkk's 640,729 B build is shared with the Moto 4-set's miami and fogo members (fogos' own copy is corpus-unique - the per-build drift inside a shared-format fleet file) [F].
- `gptauuid.xml` is the GPT partition-to-UUID map of the modem mount, decoded in-repo (other-misc.md sec 4.3: FP6 copy 10,888 B, 63 `<image>` entries, 59 of 63 UUIDs not RFC 4122; cited via #1300) [F cited]. bangkk's 5,456 B copy is the Moto mid-tier build shared byte-identically across 12 devices (same md5 as fogos'; Moto 9 + OnePlus_9-generation 3) [F]. The 12-device boundary has no established explanation [OPEN per #1300].

## Cluster H - touchscreen firmware pair (2 rows, 312,804 B, 0.56%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| focaltech_ts_fw_csot.bin | 113,636 | `4b407dec4fe97d51f361aa4ea61973ed` | 1 (corpus-unique) |
| goodix-tm-gt9916S-23062705-649a9b6c-bangkk.bin | 199,168 | `744dd1b0381f04e7949b51846601b14b` | 1 (corpus-unique) |

- **Dual touch-controller sourcing [F from filenames + manifest]:** the bangkk manifest (fetched 2026-11-28) packages both files under "# Touchscreen firmware" (lines 328-329): `vendor/firmware/focaltech-csot-ft3681-26-0000-bangkk.bin:vendor/firmware/focaltech_ts_fw_csot.bin` - the source filename names the FocalTech **FT3681** controller, the CSOT panel build and the device - and `vendor/firmware/goodix-tm-gt9916S-23062705-649a9b6c-bangkk.bin` - the Goodix **GT9916S** touch controller with a date-stamped build id (23062705 reads as 2023-06-27 [I]) and the device codename. bangkk ships two touch firmware builds for two panel suppliers; which SKU pairs with which panel is not resolvable from the corpus [OPEN]. The `touch` subfamily census grammar captured only the goodix row - the focaltech row is filed `misc` [F grammar artifact].
- Both files are corpus-unique (device-specific firmware builds) [F]. The manifest also lists `tm_goodix_cfg_group.bin` (line 330) and `csot_focal_test_limits.ini` (line 327) with **zero rows anywhere in the 33,917-row corpus** (sweep, this session) - the same manifest-vs-census divergence class #1264/#1282 recorded [F].

## Cluster I - camera AI/calibration + GPU kbc (4 rows, 12,455,127 B, 22.19%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| SwadAIMod.bin | 11,658,568 | `c3ffc13dc156f7a3188ce7f5b41dd099` | 4 (G_Stylus_5G-2-2022, Moto_G32, Moto_G82_5G, Moto_G84_5G) |
| unified_ksqs.bin | 796,357 | `dae8b801cf355844ec0f0d6d36569deb` | 25 |
| SwadCalib.bin | 192 | `415d996f89641b2fd8607d91b42392c5` | 2 (G_Stylus_5G-2-2022, Moto_G84_5G) |
| aec_golden_wide.bin | 10 | `d016d00b90c2e0cf778791a3379afd85` | 1 (corpus-unique) |

- **SwadAIMod.bin** (11,658,568 B - 20.77% of the whole family): a Motorola camera-stack AI module. Manifest witness [F]: bangkk lines 159-160 package it under "# Camera - etc" alongside `SwadCalib.bin`, `SwadParamList.txt`, `aec_golden_wide.bin`, `dual_golden_wide.bin` and the Vidhance node libraries (`com.vidhance.node.ica.so`, `com.vidhance.node.processing.so`, `vidhance.lic`; Vidhance = Imint's video-enhancement stack licensed by Motorola, per public vendor pages cited via #1282's camera context). The 11.6 MB payload is byte-identical across four Moto devices of the 2022-2023 generation (milanf, G32, G82, bangkk - one shared AI model, not a per-device build) [F md5s]. No public decode or format documentation exists for any Swad* file (web + GitHub code search 2026-11-28: device-tree listings only); the "Swad" prefix is unexpanded [I role from manifest placement; OPEN].
- **unified_ksqs.bin** (796,357 B, `vendor/gpu/kbc`, db_type FIRMWARE6): the in-repo camera-fleet research (other-camera.md sec 7.1, cited via #1300) measures it corpus-wide - 50 rows across 50 devices, 5 size classes (209,153 / 211,997 / 318,222 / 390,660 / 796,357, the largest class here), all at `vendor/gpu/kbc` next to the GPU kernel-cache family's `sequence_manifest.bin`; "ksqs" is read as a kernel-sequence queue/scheduler table [I cited]; GPU-side vs shared GPU/camera consumer [U per #2058]. bangkk's md5 is the 25-device byte-identical constant (roster swept this session; identical to fogos') [F]. Packaged by sm6375-common line 437 [F re-grepped].
- **SwadCalib.bin** (192 B) and **aec_golden_wide.bin** (10 B): the camera calibration pair. `aec_golden_*` is the golden-reference AEC calibration naming of #1282's cluster I [I cited]; bangkk censuses only the wide variant, corpus-unique (the 10-B golden bins were per-device there too). The manifest additionally lists `dual_golden_wide.bin`, `anc_detect_model`, `anc_track_model` and `SwadParamList.txt` (lines 159-164) with zero rows corpus-wide [F divergence; same class as cluster H].

## Cluster J - Samsung S3NRN4V NFC triple (3 rows, 188,188 B, 0.34%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| sec_s3nrn4v_firmware.bin | 184,620 | `dbe509cb5e799d71a83827f1dbf533f5` | 2 (Moto_G34_5G, Moto_G84_5G) |
| sec_s3nrn4v_hwreg.bin | 3,232 | `3519e9c5dfef8cb9da2c56022aa6f2ed` | 1 (corpus-unique) |
| sec_s3nrn4v_swreg.bin | 336 | `e1174f7d66a8f7a7e06d9b469df4c400` | 1 (corpus-unique) |

- **Silicon identity [F, public]:** Samsung S3NRN4V - an NCI NFC controller in the s3fwrn5 driver line. Mainline has no driver support yet, but the patch series adding it (LWN article 1085569, LKML 2611.2/00120, fetched 2026-11-28) states the upstream driver looks for `samsung/s3nrn4v/{hwreg,swreg}.bin` while stock Samsung firmware ships them as `sec_s3nrn4v_hwreg.bin` / `sec_s3nrn4v_swreg.bin` - exactly bangkk's two register-image rows; the `sec_` prefix is Samsung-device packaging [F]. The 184,620 B `firmware.bin` is the controller firmware by the same naming family [I from the stem + the register-image witnesses].
- Fleet data (other-nfc.md secs 1.2/1.3/2, cited via #1300): the coherent triple rides on 8 corpus devices; the firmware rows are all 184,620 B in 5 distinct builds; **bangkk's firmware build is shared ONLY with fogos** (other-nfc.md sec 2.2 records the same 2-row identity) [F]. bangkk's hwreg (3,232 B) and swreg (336 B) are corpus-unique builds of fleets whose 10 rows carry 8 and 6 distinct md5s respectively [F]. Manifest witness: bangkk lines 259-261 package all three (`vendor/etc/sec_s3nrn4v_{hwreg,swreg}.bin`, `vendor/firmware/sec_s3nrn4v_firmware.bin`) [F]. No decode exists corpus-wide [N].

## Cluster K - Awinic amp + SAR pair (2 rows, 3,036 B, 0.01%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| aw87xxx_acf.bin | 2,348 | `0d101444127a150e4baf0eec3d69ead9` | 1 (corpus-unique) |
| aw963xx_reg_0.bin | 688 | `0c282a17af20184d9436bbdbdb1ea9ba` | 1 (corpus-unique) |

- **aw87xxx_acf.bin** (2,348 B, db_type AUDIOAMP): the Awinic AW87XXX smart-amp configuration file. The ACF container is the format the mainline Awinic amp drivers parse (aw88395_lib.c, per #2052 via #1282's cluster H) [F cited]. bangkk's build is corpus-unique (fogos does not census this file at all - it is a bangkk-specific amp build, manifest line 23 `vendor/firmware/aw87xxx_acf.bin`) [F].
- **aw963xx_reg_0.bin** (688 B, db_type PROXIMITY): the Awinic AW963xx SAR/proximity sensor register-initialization container. The Moto Awinic SAR driver flow (recorded in #1300 from `LineageOS/android_kernel_motorola_lamu-modules` `oem/sensors/aw_sar/aw_sar.c`): the driver builds the name `"%s_%u.bin"` from the DTS bin-name + sar-num, `request_firmware()`s it, parses it via `aw_sar_parsing_bin_file` and writes the register array over I2C - a register map, not executable firmware [F cited]. Corpus rows: exactly 3 - G34 700 B, fogo 700 B (byte-identical), bangkk 688 B (corpus-unique; a different register set, 12 B smaller) [F]. Manifest line 267 under "# SAR firmware" [F].

## Cross-corpus facts

- The family is a residual catch-all, not a coherent firmware family: its 11 clusters span unrelated subsystems (radio partitions, fingerprint TA, secure-element TAs, video PIL, video-variant shells, WLAN debug tooling, touch, camera AI/calibration, NFC, amp/SAR) across 6 locations [F].
- 24 of 61 rows are corpus-unique (39.34%); the 37 shared rows split into fleet-wide constants (venus tiny segments 23-34 devices, unified_ksqs 25, gptauuid.xml 12, evass/vpu20 shells 7-13), the Moto 4-set {Edge_30_Neo, G34, G_5G_2024, G84_5G} (dsp.img, Data.msc, venus.b00, eseservice segments), the 695-class 8-set spanning three OEMs (venus b02/b04/b09/b10), the gpqese 10/16-device SE fleet, the 5+1 pair shares (SwadCalib with milanf; sec_s3nrn4v_firmware with fogos), and the fogo twin share absent here (bangkk carries NO faceauth_ta, goodixfp or chipone_firmware rows - those are fogos/fogo-generation TA sets; bangkk's fingerprint TA is egisfod64 instead) [F].
- bangkk ships **eight** TrustZone-app split sets: five keyword-matched stems in `tz` (featenabler, loadalgota64, dxhdcp2, hdcpsrm, soter64; 45 rows) and three fall-through stems in `other` (egisfod64, eseservice, gpqese; 27 rows) [F]. The three fall-through sets are exactly the ones serving bangkk's own peripheral silicon (Egis fingerprint, eSE/NFC secure element) while the five tz sets are the generic Qualcomm HDCP/soter/load-algo set - the grammar keyword list, not device function, decides the family [I].
- The four complete split sets of this family (egisfod64 phnum 8 ELF64, eseservice phnum 8 ELF64, gpqese phnum 8 ELF32, venus phnum 20 ELF32) each satisfy mdt = b00 + b01 exactly, and every set is complete for its build - the only interior index gaps in the family (venus b11-b18) are the proven file-less program headers, so no shipped file is missing from the census anywhere in these split sets [F, python model checks this session].
- Sibling contrast with fogos (#1300, same generation): identical venus build cohort, identical eseservice Moto-4-set sharing, identical gpqese fleet, identical radio trio classes, identical evass/vpu20 shells and identical Data.msc/gptauuid/unified_ksqs/NFC/aw963xx rows - bangkk swaps fogos' faceauth_ta (9 rows) + goodixfp (9) + chipone_firmware (1) for egisfod64 (9) + the focaltech/goodix touch pair (2) + the Swad pair (2) + aec_golden_wide (1) + aw87xxx_acf (1); 65 - 19 + 15 = 61 rows (python, this session) [F per-census].

## ISA and interface facts

- venus and vpu20: Xtensa (EM_XTENSA 94) per the in-repo public-build parses (#1264/#2058); the SM6375 video core is the AR50 Lite (QCM2290-class) generation per the downstream driver patch cited in #1300; the kernel reset path for AR50_LITE groups with IRIS2/IRIS2_1 (venus-core.c, cited in #1264) [F public + cited]. No Xtensa disassembly was performed here [N].
- egisfod64 and eseservice: ELF64, e_phnum 8 - the "eight-part AArch64 TA" class of the in-repo b00 law (other-misc.md sec 3.1 measured 35/35 ELF64 mdts on disk with e_machine 183 AArch64) [I class extension from the law; the device bytes were not inspected]. Loaded as QSEE TrustZone apps through QSEECOM [I]. egisfod64's user-space driver is the `biometrics.fingerprint@2.1-service-ets` HAL (bangkk manifest lines 237-238; Egis identity via odessa/nairo `egis_ident` pairing) [F].
- gpqese: ELF32, e_phnum 8 TA container; a Qualcomm-built SPLITBIN trustlet (public sdm660 trustzone_images tree) serving the GlobalPlatform SE interface (GPQESE_ strings via trustzone-census.md) [I linkage]; the target ISA of its code segments is not established by any in-repo measurement and no payload was fetched [N; honestly un-RE'd].
- sec_s3nrn4v pair: the hwreg/swreg register images are downloaded to the S3NRN4V NFC controller by the (pending-mainline) s3fwrn5 flow (LKML 2611.2/00120) [F]; the TLV/register container format itself is un-RE'd [N].
- aw87xxx_acf.bin / aw963xx_reg_0.bin: Awinic ACF configuration and SAR register-map containers parsed by public driver code (aw88395_lib.c; aw_sar.c request_firmware flow, both cited via #1282/#1300) - configuration data, not executable firmware for the AP [F + I].
- SwadAIMod/SwadCalib/aec_golden_wide: camera HAL calibration and AI-module data (CamX stack) [I]; not executable firmware for the applications processor [I].
- prov.img/storsec.img/dsp.img: recorded db_type ELF64 [F cell]; the ELF class of the device files was not verified (no payload fetched) [N].
- The census records `isa_identified` EMPTY and `interface_documented=n` on all 61 rows - honestly un-RE'd at row level; every interface fact in this doc comes from public trees, in-repo measurement or the cited sibling docs, not from the blobs [F].

## Honest negatives ([OPEN])

- No payload of this device was fetched or analyzed (metadata-only; all 61 files exist in the corpus as hashes only). No binary was parsed in this session; every container fact rests on in-repo measured laws plus public-tree witnesses.
- All phdr-level facts (e_phnum 8/20, BSS-only phdrs, hash-segment compositions) are derived from exact size laws and public generational witnesses, not from bangkk's own mdt bytes. Program-header dumps of `venus.mdt` (8,220 B), `egisfod64.mdt`/`eseservice.mdt` (7,464 B), `gpqese.mdt` (7,260 B) and the 8,068 B evass/vpu20 shells remain the direct proofs [OPEN].
- The 105-file evass/evass-lt/vpu20 census gap is proven against the public sm6375-common manifest but not closed: the matrix still holds 5 of 110 for bangkk. Re-harvesting and md5-verifying the segment sets would fill cluster F's payload [OPEN].
- evass's role (DSP-class vision/analytics image vs the "motor/VAD TA" reading) is unresolved; other-misc.md carries both readings internally [OPEN].
- The ELF32 gpqese's target ISA and the interior layout of the three same-size 6,952 B TA b01 segments (egisfod64, eseservice, gpqese) are [OPEN].
- `egisfod64` is publicly un-documented outside device firmware: zero GitHub code hits, no decode, no vendor documentation. The Egis FOD TA identity rests on the ets-HAL pairing (`egis_ident` witnesses), the G84's under-display optical fingerprint, the "fod" stem, and the split-TA container grammar - strong but name/string-level [I]. The TCI/command surface of bangkk's build is unknown.
- The interior of the 32 MiB `dsp.img` and the reason for its 4-way byte-identity across the Moto generation set (shared factory image vs placeholder) are unverified - refining #1264's per-device reading, flagged in #1300, still [OPEN].
- The "Swad" prefix semantics and the runtime consumer of `SwadAIMod.bin` are un-documented; no public decode exists [OPEN].
- `unified_ksqs.bin`'s consumer (GPU kernel-cache machinery vs shared GPU/camera table) is [U] per other-camera.md sec 7.1; its FIRMWARE6 db_type and camera-subfamily-in-GPU-directory labeling are unresolved grammar artifacts [OPEN].
- The NFC triple's firmware.bin container format is un-RE'd; hwreg/swreg are publicly witnessed only as file names in the s3fwrn5 patch discussion, not decoded [OPEN].
- The manifest-listed but census-absent files (`SwadParamList.txt`, `dual_golden_wide.bin`, `anc_detect_model`, `anc_track_model`, `tm_goodix_cfg_group.bin`, `csot_focal_test_limits.ini`) are unexplained (harvest scope vs matrix filter) - same divergence class as #1264/#1282, [OPEN].
- Which panel supplier (CSOT vs the Goodix GT9916S pairing) pairs with which touch controller on retail SKUs is not resolvable from the corpus [OPEN].
- Why bangkk's aw963xx register map is 688 B where G34/fogo carry 700 B (a different sensor config) is unexplained beyond the size delta [OPEN].

## What would upgrade this finding

1. Extract the stock radio partitions (dsp/prov/storsec) and modem partition of V1TC35H.88-16, byte-verify all 61 census md5s, and dump the ELF header tables of the nine mdt files - converting every structural [I] into a direct [F].
2. Re-harvest the 105 missing evass/evass-lt/vpu20 files from an sm6375-common or bangkk vendor dump, record their md5s/sizes, and parse `evass.mbn`'s e_machine to settle the evass ISA question the way #1264 settled venus.
3. RE `egisfod64` from the public FP4/Edge-30-class QSEE TA research pattern (TCI header, command IDs) once any dump of the 3,526,272 B b02 payload becomes available - it is the only under-display-fingerprint TA body on a publicly identified Egis device in the corpus.
4. Dump the 32 MiB dsp.img and test whether the 4-way Moto byte-identity is a real shared DSP payload or a same-size placeholder.
5. Trace the census builder's evass/vpu20 harvest path and the unified_ksqs FIRMWARE6/camera-vs-gpu labeling to fix both grammar artifacts at the source; extend the tz grammar keyword list (or re-file by container class) so TA split sets stop falling into `other`.
6. Fetch the mainlined s3fwrn5 S3NRN4V patch once merged and record the register-image download flow as a full [F] interface witness for the hwreg/swreg pair.

## RULE 0 record

- CLAIM posted 2026-11-28T17:55:48Z as the first comment (confirmed first by re-read at 17:55:53Z; no other agent claimed).
- SEARCH (Gate -1) posted 2026-11-28; GATE 0 DELTA posted 2026-11-28 before any work. Work started only after both.
- All census numbers are awk/python3 outputs on coverage-matrix.csv at feat/open-device-site b557846 (33,917 data rows), verified byte-identical to the CSV at 0694ee8 before writing, this session (2026-11-28); every cluster sum, path sum, size law, expected-set model check and share roster re-verified with python3 before writing. Web fetches and searches dated 2026-11-28 with queries recorded in the SEARCH/GATE 0 comments: LineageOS android_device_motorola_bangkk proprietary-files.txt (lines 23, 237-238, 259-261, 267, 327-330 cited) and lineage.dependencies, android_device_motorola_sm6375-common proprietary-files.txt (110 evass/vpu20 lines, unified_ksqs line 437), TheMuppets proprietary_vendor_motorola odessa/nairo vendor.mk fragments (GitHub code search), GSMArena/PhoneArena/Motorola spec pages, LWN 1085569, LKML 2611.2/00120, egistec.com - all fetched as public text/metadata only. No proprietary payload was fetched, stored or committed - sizes, md5s, public-source quotations and arithmetic derivations only.

Nothing in this document is legal advice; no proprietary payload bytes were fetched, stored or committed - only sizes, md5s, container arithmetic from public-source laws, and quotations from public code.
