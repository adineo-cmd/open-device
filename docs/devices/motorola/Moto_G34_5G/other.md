# motorola Moto_G34_5G (fogos) - `other` family status (65 rows - PRESENT as the residual catch-all across 5 locations; 6 clusters, 64,633,745 B, 65 distinct md5s with zero internal duplication, 18 corpus-unique rows; the four modem/image TrustZone-app split sets are structurally complete 9-row sets and the venus 13-row set is complete with the b11-b18 absence proven fleet-wide; the evass/evass-lt/vpu20 mdt-only census is a PROVEN CENSUS GAP - the stock build's public packaging manifest ships 105 further files for those five stems that the matrix does not hold)

Analysis date: 2026-11-28. Analyst: ZC-1 (issue [#1300](https://github.com/adineo-cmd/open-device/issues/1300)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, feat/open-device-site 0eb37af), `upstream-contribution/blob-database/device-inventory.csv`, sibling device docs docs/devices/motorola/Moto_G34_5G/adsp.md (#1294, same device), docs/devices/motorola/Moto_G10/other.md (#1264, venus split-ELF structural proof and fngap64 TA container law, cited not re-derived), docs/devices/motorola/Moto_G30/other.md (#1282), in-repo fleet research research/fleet/other-misc.md, other-media.md, other-nfc.md, other-camera.md (the #2058 set, all [F] measured), the lead's db_type corrections (in-repo commits 8e23de3 "db_type=ELF64 is a 4-byte magic sniff, not a class" and 3b7e74d "UNKNOWN is a fallback return, not a format label", via `git show` 2026-11-28), LineageOS `android_device_motorola_fogos` and `android_device_motorola_sm6375-common` `proprietary-files.txt` (lineage-22.2 branch, raw.githubusercontent, fetched 2026-11-28; both headers "All unpinned blobs are extracted from fogos_g V1UGS35H.75-14-13-1"), the Moto Awinic SAR kernel driver `LineageOS/android_kernel_motorola_lamu-modules` `oem/sensors/aw_sar/aw_sar.c` (fetched 2026-11-28), a downstream SM6375 venus driver patch `14sea/sunstone-linux` `kernel/patches/0039-media-venus-sm6375.patch` (fetched 2026-11-28), torvalds/linux master `arch/arm64/boot/dts/qcom/sm6375.dtsi` (fetched 2026-11-28), public spec pages as verified in #1294 (cited, not re-derived). No device payload was fetched or committed; no binary was parsed beyond what the cited in-repo research already measured. Every number is command output or a recorded fetch; sums re-verified with python3 -I this session.

**Verdict: the `other` family is PRESENT on Moto_G34_5G as the census remainder - 65 rows, 64,633,745 B, 65 distinct md5s (zero internal duplication), 18 corpus-unique rows, all P3, spread over 5 locations and 6 unrelated subsystems.** The family decomposes into 6 clusters: the radio partition image trio (3 rows, 52.52% of family bytes; `dsp.img` here is byte-identical across a 4-device Moto generation set), four complete 9-row TrustZone-app split sets in the modem firmware mount (36 rows, 43.59%; two ELF64 AArch64-class, two ELF32; the 18,828,736 B `faceauth_ta.b04` is the largest non-radio payload at 29.13%), the `venus` video firmware as a complete 13-row split set whose b11-b18 absence is STRUCTURAL per the #1264 public-build proof (13 rows, 1.18%), an mdt-only evass/evass-lt/vpu20 quintet whose incompleteness is a **proven census gap, not structural absence** - the public LineageOS manifest extracted from fogos' own stock build packages 110 files for these five stems and the census holds 5 (5 rows, 0.06%), the WLAN/debug misc pair (`Data.msc`, `gptauuid.xml`, 2 rows, 1.00%), and a peripheral sextet (camera calibration bin, Samsung NFC triple, ChipOne touch firmware, Awinic proximity register map; 6 rows, 1.65%). Two census-grammar artifacts are recorded: fogos ships nine TrustZone-app split sets and four of them (eseservice, faceauth_ta, goodixfp, gpqese) fell into `other` instead of `tz`, and the evass/vpu20 segment harvest captured the mdt shells only.

## Device identity

| fact | value | source |
|---|---|---|
| model | Motorola Moto G34 5G, XT2363 (XT2363-1/-2/-3) | public spec pages verified in #1294 (fetched 2026-11-21) [F] |
| codename | `fogos` (db_path, LineageOS device tree, PhoneDB agree) | `device-inventory.csv` [F]; #1294 [F] |
| SoC | Qualcomm **SM6375 Snapdragon 695 5G** (6 nm), Kryo 660, Adreno 619; video core AR50 Lite (QCM2290-class) | inventory cell [F]; #1294 [F]; downstream venus patch 0039 "SM6375 (holi) has QCM2290's AR50 Lite video core" [F] |
| stock build | `fogos_g V1UGS35H.75-14-13-1` | LineageOS fogos and sm6375-common proprietary-files.txt headers (fetched 2026-11-28) [F] |
| census scope | 358 rows in 9 families (wifi 99, other 65, tz 50, modem 47, adsp 44, gpu 19, bt 14, cdsp 12, boot 8; sum 358 = inventory count, python-verified this session) | coverage-matrix.csv + device-inventory.csv [F] |
| priority | P3 on all 65 rows | coverage-matrix.csv [F] |

The inventory SoC cell is correct for this device (unlike the known-wrong dubai/tundra cells, per #1294).

## Where the family lives and the census grammar [F]

| db_path | rows | content |
|---|---|---|
| `motorola/fogos/modem/image` (firmware mount) | 51 | 4 TA split sets (36), venus (13), Data.msc, gptauuid.xml |
| `motorola/fogos/vendor/firmware` | 8 | chipone_firmware.bin, sec_s3nrn4v_firmware.bin, aw963xx_reg_0.bin, evass.mdt, evass-lt.mdt, vpu20_1v/2v/4v.mdt |
| `motorola/fogos/radio` (partition images) | 3 | dsp.img, prov.img, storsec.img |
| `motorola/fogos/vendor/etc` | 2 | sec_s3nrn4v_hwreg.bin, sec_s3nrn4v_swreg.bin |
| `motorola/fogos/vendor/gpu/kbc` | 1 | unified_ksqs.bin |
| total | 65 | 64,633,745 B |

Subfamily split: misc 36 rows, media 16, touch 9, nfc 3, camera 1 (awk, this session; the earlier SEARCH comment on #1300 recorded media 18 / touch 3 from an unverified eyeball count and was corrected to these awk figures before this doc was written). All 65 rows have `isa_identified` EMPTY, `interface_documented=n`, `sha256_if_listed` EMPTY. Recorded db_type distribution (awk/python, this session): 17 rows carry `ELF64` - all ten mdt files, the five split-set b00 header files (eseservice, faceauth_ta, goodixfp, gpqese, venus), and prov.img + storsec.img; `unified_ksqs.bin` carries `FIRMWARE6`, the NFC triple carries `NFC`, `aw963xx_reg_0.bin` carries `PROXIMITY`, and the remaining 43 rows carry `UNKNOWN` - including the 32 MiB dsp.img. The label is demonstrably a sniff, not a class: venus.b00 (692 = 52 + 20 x 32) and the two 308 B TA b00s are ELF32-shaped by the exact size law, yet carry the `ELF64` cell - the corpus has only one reachable label for every ELF magic (other-misc.md sec 3.1: `librephone/typedefs.py` defines `ELF64` and no `ELF32`). Per the lead's corrections (8e23de3, 3b7e74d) and research/drivers/elf64.md: `ELF64` is a 4-byte `\x7FELF` prefix sniff (librephone/device_files.py:222), not an ELF-class read - it states only that the file opens with the ELF magic; and `UNKNOWN` is the classifier's fallback return, not a format label. Neither is a class claim here.

Grammar note: the lab's family grammar (research/soc/per-soc-method-plans.md:415) files tz = tz/keymaster/qsee/cmnlib/hyp/devcfg/uefisecapp/featenabler/hdcp/widevine/soter/smplap. fogos' tz family (50 rows) captured exactly five split TrustZone-app sets (soter64, loadalgota64, hdcpsrm, featenabler, dxhdcp2) plus the .img shells; the four remaining modem/image TrustZone-app sets (eseservice, faceauth_ta, goodixfp, gpqese) match no grammar keyword and fell into `other` - fogos ships **nine** TrustZone-app split sets, four of which this family holds [F; the same fall-through pattern as #1264's cm* Bluetooth finding]. modem/image is where the trustlets live corpus-wide (research/fleet/other-misc.md sec 2.2, 6,391 rows over 63 devices) [F].

## Cluster A - radio partition image trio (3 rows, 33,947,648 B, 52.52%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| dsp.img | 33,554,432 | `ea72c373bb045e2976e388b3b6a7df30` | 4 (Edge_30_Neo, Moto_G34_5G, Moto_G_5G_2024, Moto_G84_5G) |
| prov.img | 262,144 | `f47883db13052f533f0025e13a3bc4ac` | 1 (corpus-unique) |
| storsec.img | 131,072 | `92bee4004bb92735ad7acb549c669726` | 1 (corpus-unique) |

- dsp.img is exactly 32 MiB (33,554,432) and is **byte-identical across four Moto devices of the 2023-24 mid-tier generation** (Edge_30_Neo SM6375, G34 SM6375, G_5G_2024 SM4375, G84_5G SM6375) [F]. This refines #1264's recorded observation ("every device's bytes are its own build" for capri at matrix state c717d6b): the current matrix holds shared dsp.img identities corpus-wide (one on 5 devices, four on 4, one on 3, several on 2 of 61 dsp.img devices; awk sweep, this session) - byte-sharing is real on this Moto generation even though capri's build was unique. Flagged for the lead as a correction to that generalization [F tension].
- prov.img (262,144 B) and storsec.img (131,072 B) sit exactly on the 695/8550-generation size classes #1264 recorded (capri's 4250-generation sizes are smaller: 258,048 / 126,976) [F; #1264]. Both are corpus-unique here.
- Content is not verifiable from the census (opaque partition images, no payload fetched). The Motorola factory flash flow flashes these to A/B partitions - `fastboot flash dsp_a/b dsp.img`, `flash prov_a/b prov.img`, `flash storsec_a/b storsec.img` per CalyxOS/scripts `factory/hawao/flash-base.sh` (hawao = the SM6225-generation Moto sibling, cited from #1264) [F public tree + I generational extension to fogos; a fogos-specific flash script is not cited here]. The Qualcomm `dsp` partition is the DSP system object slot in public packaging conventions [I]; which subsystems fogos' dsp.img carries is [OPEN].

## Cluster B - four TrustZone-app split sets in modem/image (36 rows, 28,171,395 B, 43.59%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| eseservice.mdt | 7,464 | `7c4c75dca5b65da9798e3f802fdd955c` | 1 (corpus-unique) |
| eseservice.b00 | 512 | `02d53c297e0b47f409dddf9824562212` | 4 (Edge_30_Neo, G34, G_5G_2024, G84_5G) |
| eseservice.b01 | 6,952 | `1932b4b4aa25d94e940e011483ea9cb4` | 1 (corpus-unique) |
| eseservice.b02 | 29,340 | `7a5edd1017536addd1b4f06e948046d7` | 4 (same Moto set) |
| eseservice.b03 | 230 | `5f451fa4f86de4d5a628652b7a6abfff` | 15 |
| eseservice.b04 | 3,200 | `3325bfba3bf5a39a8782e0a46c0a5c09` | 4 (same Moto set) |
| eseservice.b05 | 360 | `59b42847718e0041d916f56118133f90` | 4 (same Moto set) |
| eseservice.b06 | 304 | `20e41775882815349a7a089dcbfa47d4` | 4 (same Moto set) |
| eseservice.b07 | 6,279 | `e264a14f14f5d39465a2686f0bbcca5e` | 4 (same Moto set) |
| faceauth_ta.mdt | 7,464 | `999a160ed04b436ee6345c12a522d478` | 1 (corpus-unique) |
| faceauth_ta.b00 | 512 | `327301520582d7a03dea2d9077def853` | 2 (G34, G_5G_2024) |
| faceauth_ta.b01 | 6,952 | `bf30c54952e57f9b7bca194706a62b30` | 1 (corpus-unique) |
| faceauth_ta.b02 | 2,437,376 | `a2778c67e0f51e495a49e0cb5e9c389b` | 1 (corpus-unique) |
| faceauth_ta.b03 | 212 | `273ed9ff21c89c0b97ea6e11f9f93bd5` | 2 (G34, G_5G_2024) |
| faceauth_ta.b04 | 18,828,736 | `d3a93aab4a4821246a51e3f6fbed82b4` | 2 (G34, G_5G_2024) |
| faceauth_ta.b05 | 3,880 | `80efc32b05e5c64665b54fd45e19ab5c` | 2 (G34, G_5G_2024) |
| faceauth_ta.b06 | 304 | `22c44cdd69bb9effadddcc12c64929f4` | 2 (G34, G_5G_2024) |
| faceauth_ta.b07 | 335,578 | `670c9599570c525d951c7ad95beee2ce` | 2 (G34, G_5G_2024) |
| goodixfp.mdt | 7,260 | `9b9d77e928be170c7acd2ecb18761154` | 1 (corpus-unique) |
| goodixfp.b00 | 308 | `8dd7ea8073e0f402fc1242dbfdbf899e` | 2 (G34, G_5G_2024) |
| goodixfp.b01 | 6,952 | `54a7998e4fd821243905a226cf436239` | 1 (corpus-unique) |
| goodixfp.b02 | 3,639,034 | `b59dcc3ac4a59190625f5fed84f465e3` | 1 (corpus-unique) |
| goodixfp.b03 | 155 | `3463593a0b4e4c57e97bc60292b86903` | 2 (G34, G_5G_2024) |
| goodixfp.b04 | 2,664,776 | `a57cd46c6d4635c75c3f651db0bba625` | 2 (G34, G_5G_2024) |
| goodixfp.b05 | 1,112 | `798b29edd08e4a7ffafbe537d7cff65a` | 2 (G34, G_5G_2024) |
| goodixfp.b06 | 168 | `b2d7529b21f843d912f35de79b7254f7` | 2 (G34, G_5G_2024) |
| goodixfp.b07 | 136,108 | `6731010d210db98e6b8b9016757d3a39` | 2 (G34, G_5G_2024) |
| gpqese.mdt | 7,260 | `b3a7ead949c1d2d892e064e529d77d9d` | 1 (corpus-unique) |
| gpqese.b00 | 308 | `7b9ab1d2fe451b980b5afa214de4413f` | 6 (Edge_30_Neo, G_Stylus_5G-2-2022, G34, G_5G_2024, G82, G84) |
| gpqese.b01 | 6,952 | `721a8bd187a8e2dfc99b2fad6d48704f` | 1 (corpus-unique) |
| gpqese.b02 | 20,720 | `c77bcca40abcd12abcae380dc956de6d` | 10 (the Moto 6-set + Nord_CE2, Nord_CE3, Realme_10_Pro, Realme_9_Pro) |
| gpqese.b03 | 196 | `3fa41f550656b39dd116c97a1fca2bc7` | 16 (that 10-set + Edge_30_Fusion, FP5, Moto_G200, OnePlus_9, OnePlus_9_Pro, OnePlus_9RT) |
| gpqese.b04 | 556 | `79bdebbb78bc5eb40027744b255fad11` | 10 (same 10-set) |
| gpqese.b05 | 248 | `a66722cdb5c3893d0a3c4137fe73a91c` | 10 (same 10-set) |
| gpqese.b06 | 152 | `10aab9887cb29bf6c53393f6336fef0f` | 10 (same 10-set) |
| gpqese.b07 | 3,475 | `ca0ad6405754f506af7d307a0198c845` | 10 (same 10-set) |

- **Container layout [F arithmetic + in-repo law]:** all four sets are complete 9-row split images - mdt = b00 + b01 exactly on all four (512 + 6,952 = 7,464 twice; 308 + 6,952 = 7,260 twice; python, this session) - and the b00 sizes give the container class by the in-repo b00 law (research/fleet/other-misc.md sec 3.2: `b00 == e_ehsize + e_phnum x e_phentsize`, verified 76/76 on disk, and "no b00 size admits both an ELF32 and an ELF64 reading"): eseservice.b00 512 = 64 + 8 x 56 -> **ELF64, e_phnum 8** ("eight-part AArch64 TAs" row of the sec 3.2 table); faceauth_ta.b00 512 -> same; goodixfp.b00 308 = 52 + 8 x 32 -> **ELF32, e_phnum 8** ("generic ELF32 TA set" row, 83 groups corpus-wide); gpqese.b00 308 -> same. Each stem's shipped set {mdt, b00..b07} is exactly e_phnum 8 file-backed program headers plus the header-riding mdt, so the census sets are structurally complete by the same argument #1264 applies to fngap64 [I via the law + shipped-set equality].
- **Metadata-segment algebra [I, applying #1264's decomposition of capri's fngap64]:** all four b01 segments are exactly 6,952 B - the same size as capri's ELF64 fngap64.b01, whose decomposition is 168 + 48 x 8 + 256 + 6,144 (48-byte hash entries over 8 phdrs - the 48 x e_phnum invariant research/fleet/other-media.md sec 2 records on media images - RSA-2048 signature, one 6,144 B cert chain; python-verified 168+384+256+6,144 = 6,952). The identical size on the ELF32 pair is consistent with the same header/hash/cert composition (the media-family invariant uses 48-byte entries regardless of ELF class) [I]; the exact interior layout of the ELF32 pair's b01 is [OPEN].
- **Identity [F public trees + I linkage]:** the fogos manifest packages `android.hardware.biometrics.fingerprint@2.1-goodixservice`, `goodix_ident`, `fingerprint.goodix.default.so` and `vendor.goodix.hardware.biometrics.fingerprint@3.0.so` (lines 243-257, fetched 2026-11-28) - goodixfp is the Goodix fingerprint TrustZone app those HALs drive [I linkage; the same manifest-to-TA pattern #1264 evidences for fngap64]. research/qualcomm/docs/trustzone-census.md (cited via other-misc.md sec 4.4) identifies the GUID-named corpus TAs `05B04A44-...` (strings `CESEService_*`) and `FD719D50-...` (strings `GPQESE_Open/Transceive`) as GlobalPlatform SE service TAs - the named stems here are the eSE service TA (eseservice) and the GlobalPlatform qualified SE TA (gpqese) [I name/string linkage]. faceauth_ta is the face-authentication TA [I from the stem name]; its 18,828,736 B b04 payload is 29.13% of the whole family.
- **Sharing structure:** the mdts, all four b01 hash segments and the big b02 payloads are build-local (G34-unique corpus-wide) - the signature-bearing shell is always per-build [F]. The shared material splits three ways: gpqese's segment set is the widest fleet share (b02/b04-b07 on a 10-device Moto+OnePlus+Realme set, b03 on 16, b00 on 6); eseservice's segments share inside the Moto 4-set {Edge_30_Neo, G34, G_5G_2024, G84_5G} (b03 reaches 15 devices); faceauth_ta and goodixfp payload segments share **only with Moto_G_5G_2024** (fogo, SM4375) - cross-SoC byte sharing inside one Motorola packaging generation [F md5s; I generational reading].

## Cluster C - `venus` video-firmware split set (13 rows, 762,500 B, 1.18%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| venus.mdt | 8,220 | `795277318fda60fddca8305200a57ce5` | 1 (corpus-unique) |
| venus.b00 | 692 | `2159951a62cef6c2beb4cdb48a2fbf5b` | 4 (Edge_30_Neo, G34, G_5G_2024, G84_5G) |
| venus.b01 | 7,528 | `3d7a46da34523bf596a530c689abc9d8` | 1 (corpus-unique) |
| venus.b02 | 292 | `21d3e0d95b3268d264c7064738c9f3ee` | 8 (the 695-class set) |
| venus.b03 | 20 | `4344e840708282eccd554f7d244c7e63` | 23 |
| venus.b04 | 20 | `65528c869d267519dd7acbd3f3076f74` | 8 (same set as b02) |
| venus.b05 | 20 | `f05c4f03a9283589091c31be065c6fed` | 30 |
| venus.b06 | 20 | `d81a5c71adbe6aae61e4b4a8e121e446` | 30 |
| venus.b07 | 24 | `eb667b725e1602ba8b9300293a4a2272` | 30 |
| venus.b08 | 16 | `ec2d6ced2030acafa2b680b83eb3ab63` | 30 |
| venus.b09 | 689,472 | `7f88c4db221fc59173248db0749b916d` | 8 (same set as b02) |
| venus.b10 | 56,144 | `c3fc25b6703a35fcf04f4c87a29e31af` | 8 (same set as b02) |
| venus.b19 | 32 | `0d68af0904dd698b16ffc9cd28b9b0c8` | 34 |

- **The b11-b18 absence is STRUCTURAL, not a census gap.** #1264 proves this shape for capri's identical venus build: (1) size laws [F arithmetic]: mdt = b00 + b01 exactly (692 + 7,528 = 8,220) and b00 = 52 + 20 x 32 - an ELF32 header plus 20 program headers, so **e_phnum = 20**; the shipped set {mdt, b00..b10, b19} = 13 rows is phdrs 0-19 minus phdrs 11-18. (2) Public generational witness [F, #1264's parse]: linux-firmware `qcom/venus-6.0/venus.mbn` is ELF32 LE, e_machine 94 (EM_XTENSA), **e_phnum 20**, with phdrs 2-8 p_filesz 292/20/20/20/20/24/16 - G34's b02-b08 sizes match all seven exactly [F sizes] - phdrs 11-18 all p_filesz 0 (a filesz-0 PT_LOAD produces no `.bNN` file per torvalds/linux `drivers/soc/qcom/mdt_loader.c`, cited in #1264), phdr 19 = 32 B (= b19). (3) Corpus sweep re-verified this session: **zero `venus.b11`..`venus.b18` rows exist anywhere in the 33,917-row matrix** (awk, 2026-11-28) [F]. (4) The #1264/#2058 metadata hash-zero rule {1, 11-18} [F cited]. So the 13-row census is the complete shipped set.
- **ISA [F, cited not re-derived]:** the venus container is e_machine 94 = EM_XTENSA (#2058 measured the public build; no disassembly of device bytes). The downstream SM6375 venus driver patch (14sea/sunstone-linux 0039, fetched 2026-11-28) states SM6375 (holi) carries **QCM2290's AR50 Lite video core**, registers compatible `qcom,sm6375-venus` with `.fwname = "qcom/venus-6.0/venus.mbn"`, HFI 4XX, `VPU_VERSION_AR50_LITE`, min_fw 6.0.52 [F patch text] - the same fwname whose public build #1264 parsed, one version-step below QCM2290's minimum. Mainline sm6375.dtsi reserves the video carve-out `pil_video_mem: pil-video@8a500000` size 0x500000 = 5,242,880 B (fetched 2026-11-28) [F]; the SM6375 video node's mainline status is [OPEN].
- **Sharing is generational, not per-device [F]:** the tiny segments are fleet constants - b05/b06/b07/b08 on 30 devices each, b03 on 23, b19 on 34 (the same identities #1264 records as capri's fleet-constant segments). The payload segments b02/b04/b09/b10 are byte-identical across a **695-class 8-device set** {Edge_30_Neo, G34, G_5G_2024, G84_5G, Nord_CE2, Nord_CE3, Realme_10_Pro, Realme_9_Pro} spanning three OEMs - the SM6375-generation venus build is a common platform build, whereas #1264 records capri's SM4250-generation b02/b04/b09/b10 as corpus-unique (Moto-era-local builds). b00 shares only inside the Moto 4-subset; b01 and the mdt (header table + signed hash segment) remain G34-local [F].
- Metadata algebra [I, #1264 decomposition]: G34 b01 7,528 = 168 + 48 x 20 + 256 + 6,144 (RSA-2048-signed metadata over 20 phdrs; python-verified) - capri's mdt is the same 8,220 B RSA-2048 shell, while the 8,068 B mdt class (Cluster D) is the P-384 shell 692 + 7,376 = 168 + 960 + 104 + 6,144 (python-verified) [I].
- venus.b09 (689,472 B) is the family's largest non-radio, non-TA payload - 1.07% of family bytes [F].

## Cluster D - evass/evass-lt/vpu20 mdt-only quintet (5 rows, 40,340 B, 0.06%) and the proven 105-file census gap

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| evass.mdt | 8,068 | `2475ccea0aad83d9cd92aaeee3432d7a` | 13 |
| evass-lt.mdt | 8,068 | `1a5a853c7fae82a58effe0e86d865002` | 13 (different set: Edge_20/2021/30, Edge_30_Fusion, Edge_30_Neo, G_Stylus_5G-2-2022, G200, G34, G_5G_2024, G82, G84, G_Stylus_5G, Xperia_5_III) |
| vpu20_1v.mdt | 8,068 | `fc7c6aa3fcfad7d21f4b981f3e50948e` | 7 (Edge_30_Neo, G_Stylus_5G-2-2022, G34, G_5G_2024, G82, G84, G_Stylus_5G) |
| vpu20_2v.mdt | 8,068 | `612c2f6d7dbbe57b3d0bf7a5f54945b1` | 7 (same 7-set) |
| vpu20_4v.mdt | 8,068 | `7f0db1fcb677464666f0916249d474ad` | 7 (same 7-set) |

- All five mdts are 8,068 = 692 + 7,376 exactly (python, this session) - the 20-phdr ELF32 P-384 shell class of #1264's decomposition (Cluster C bullet) [F arithmetic + I composition]. Corpus-wide, evass.b00 rows are 692 = 52 + 20 x 32, so **e_phnum = 20** for the evass container (research/fleet/other-misc.md sec 3.2 groups evass.b00 with adsp/cvpss/venus at the 692 law) [F cited]. All evass/vpu20 rows corpus-wide sit in the `other` family (awk, this session) - the stems never land in any other family.
- **THE CENSUS GAP IS PROVEN, NOT HYPOTHESIZED.** The LineageOS `android_device_motorola_sm6375-common` manifest - header "All unpinned blobs are extracted from fogos_g V1UGS35H.75-14-13-1", i.e. fogos' own stock build (fetched 2026-11-28) - packages under `vendor/firmware/` exactly 110 files for these five stems: `evass.b00`-`b19` + `evass.mbn` + `evass.mdt` (22), `evass-lt.b00`-`b19` + `evass-lt.mbn` + `evass-lt.mdt` (22), and `vpu20_1v/2v/4v` each as `b01`-`b19` + `.mbn` + `.mdt` + `_unsigned.mbn` (22 each; line counts 110 grep-verified). The census holds **5 of those 110 rows**. The stock build therefore demonstrably ships 105 further files for these stems (20-segment split sets + signed monolithic `.mbn` builds + unsigned monoliths) that the matrix does not record. This is a **census gap** (harvest captured the mdt shells only), not a structural absence - the opposite polarity of Cluster C's b11-b18 proof. Corpus-wide context: full evass segment sets exist in the matrix only on 3 devices (Edge_30_Fusion, Edge_40_Pro, Moto_G200) and full vpu20 segment sets only on 3 (Edge_30, Edge_30_Fusion, Moto_G200) [F] - the harvest pattern is fleet-wide, fogos is not special. Flagged for the lead [F].
- The manifest's evass stems ship b00-b19 = 20 segment files, matching e_phnum 20 exactly [F arithmetic]; the vpu20 stems ship b01-b19 (19 files, no b00) while corpus vpu20_1v.b00/vpu20_4v.b00 rows (692 B) exist for Edge_30/G200/Edge_30_Fusion - why fogos' packaging omits the vpu20 b00 while evass ships it is [OPEN].
- **Identity [F container, I role]:** vpu20 is the VPU 2.0 video-processing-unit firmware family; research/fleet/other-media.md (#2058) measures the vpu20/30/33 containers as ELF32 with `e_machine = 94` (EM_XTENSA) and corrects the repo's earlier "RISC-V (old, bespoke)" label - Xtensa, never a RISC-V value [F cited]. evass: the corpus container says 20-phdr ELF32 PIL image [F cited]; the role reading is less settled - other-misc.md sec 2.2's name-based table calls evass.mdt a "motor/VAD TA" while the same document's sec 3.2 ELF-header law groups evass.b00 with the venus/cvpss/adsp DSP-image class, and Qualcomm documents an EVA (Embedded Vision Accelerator) subsystem with firmware CVEs (May 2023 security bulletin) [I]; fogos' own evass-lt manifest shape (20 segments + mbn + mdt) is a full split-PIL set, which fits the image reading better than a TA [I]. The exact runtime consumer on SM6375 is [OPEN].

## Cluster E - modem/image misc singles (2 rows, 646,185 B, 1.00%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| Data.msc | 640,729 | `943412208c71eaf159fc4695989de4ea` | 1 (corpus-unique) |
| gptauuid.xml | 5,456 | `0c0febcdcf732239e177f19849b34365` | 12 (Edge_30_Fusion, Edge_30_Neo, G_Stylus_5G-2-2022, G200, G34, G_5G_2024, G82, G84, G_Stylus_5G, OnePlus_9, OnePlus_9_Pro, OnePlus_9RT) |

- `Data.msc` is a WLAN debug-message string catalog, format `<id>,<severity-flags>,[ <source-file> : <line> ] <format string>`, measured in-repo on the FP6 copy (research/fleet/other-misc.md sec 4.5) [F cited]; corpus span 54 devices in the modem mount (#1264), sizes 627,835-1,769,820 B (#1264) - fogos' 640,729 B build is a corpus-unique member of that range [F].
- `gptauuid.xml` is the GPT partition-to-UUID map of the modem mount, decoded in-repo (other-misc.md sec 4.3: FP6 copy 10,888 B, 63 `<image>` entries, 59 of 63 UUIDs not RFC 4122; none of the 63 names present as files) [F cited]. fogos' 5,456 B copy is the Moto mid-tier build shared byte-identically across 12 devices [F]. The 12-device set spans Moto (8) + OnePlus_9 generation (3) + nothing else - a packaging-generation constant, not a platform one [I].

## Cluster F - peripheral firmware sextet (6 rows, 1,065,677 B, 1.65%)

| file | bytes | md5 | devices sharing |
|---|---|---|---|
| unified_ksqs.bin | 796,357 | `dae8b801cf355844ec0f0d6d36569deb` | 25 |
| sec_s3nrn4v_firmware.bin | 184,620 | `dbe509cb5e799d71a83827f1dbf533f5` | 2 (G34, G84_5G) |
| chipone_firmware.bin | 80,432 | `34d89e10ceb5bbc3ae17d1af7f016a92` | 1 (corpus-unique; sole row of this filename in the corpus) |
| sec_s3nrn4v_hwreg.bin | 3,232 | `c76199529fb8e29a640fb53f8875ebab` | 1 (corpus-unique) |
| aw963xx_reg_0.bin | 700 | `cc86c638d3ab6bf836f978a58d2bfd23` | 2 (G34, G_5G_2024) |
| sec_s3nrn4v_swreg.bin | 336 | `bd0949401c1072258fa085166236f5b1` | 1 (corpus-unique) |

- **unified_ksqs.bin** (796,357 B, `vendor/gpu/kbc`, db_type FIRMWARE6): the in-repo camera-fleet research (research/fleet/other-camera.md sec 7.1) measures it corpus-wide - 50 rows across 50 devices, 5 distinct sizes (209,153 / 211,997 / 318,222 / 390,660 / **796,357** - fogos carries the largest class), all at `vendor/gpu/kbc`, a directory whose other 50 rows are the GPU kernel-cache family's `sequence_manifest.bin`; the doc reads "ksqs" as a kernel-sequence queue/scheduler table [I cited] and leaves GPU-side vs shared GPU/camera [U]. fogos' md5 is byte-identical across 25 corpus devices (Edge_20/2021/30/30_Fusion/30_Neo, FP5, G_Stylus_5G-2-2022, G200, G34, G_5G_2024, G82, G84, G_Stylus_5G, Nord_200, Nord_CE2/CE3, OnePlus_9/9_Pro/9RT, Phone_1, Realme_10_Pro/9_Pro, Xperia_10_IV/10_V, Xperia_5_III) [F]. The sm6375-common manifest packages `vendor/gpu/kbc/unified_ksqs.bin` (line 437) [F].
- **sec_s3nrn4v triple** - Samsung NFC/secure-element silicon (research/fleet/other-nfc.md sec 1.2: the Samsung parts ride on Qualcomm devices; sec 1.3: fogos is one of the 8 devices carrying the coherent firmware + hwreg + swreg triple) [F cited]. The fleet's firmware rows are all 184,620 B in 5 distinct builds; fogos' `dbe509cb` is shared only with G84_5G (bangkk) (other-nfc.md sec 2.2 records the same 2-row identity) [F]. The hwreg (3,232 B) and swreg (336 B) register images are corpus-unique builds of a fleet whose 10 rows carry 8 and 6 distinct md5s respectively (other-nfc.md sec 2) [F]. All three manifest-witnessed at fogos lines 278-280 (`vendor/etc/sec_s3nrn4v_{hwreg,swreg}.bin`, `vendor/firmware/sec_s3nrn4v_firmware.bin`) [F]. No decode exists corpus-wide; the NFC doc records hwreg/swreg are not even on disk for FP6 [F cited].
- **chipone_firmware.bin** (80,432 B): the fogos manifest packages it under "# Touchscreen firmware" plus a recovery copy (lines 332-336) [F] - the ChipOne touch-controller firmware [I vendor reading from the filename + manifest section]. It is the **only row of this filename anywhere in the 33,917-row corpus** (awk, this session) [F].
- **aw963xx_reg_0.bin** (700 B): Awinic AW963xx SAR/proximity sensor register configuration. The Moto Awinic SAR driver (`LineageOS/android_kernel_motorola_lamu-modules` `oem/sensors/aw_sar/aw_sar.c`, includes `./aw963xx/aw963xx.h`, fetched 2026-11-28) builds the firmware name `"%s_%u.bin"` from the DTS bin-name and the sar-num, calls `request_firmware()` on it, parses it through `aw_sar_parsing_bin_file` into the Awinic bin structure and writes the resulting register array over I2C (`aw_sar_para_loaded_func`) - a register-initialization container, not executable firmware [F driver flow]. It reports KEY_SAR_FAR/NEAR/CLOSE input events [F]. Corpus rows: exactly 3 - G34 (700 B), G_5G_2024 (700 B, byte-identical with G34), G84_5G (688 B) [F]. Manifest line 286 [F].

## Cross-corpus facts

- The family is a residual catch-all, not a coherent firmware family: its clusters span six unrelated subsystems (radio partitions, TrustZone apps, video PIL, WLAN debug tooling, touch/proximity/NFC peripherals, GPU/camera calibration tables) and five locations [F].
- 18 of 65 rows are corpus-unique; the 47 shared rows split into fleet-wide constants (venus tiny segments 23-34 devices, gptauuid.xml 12, unified_ksqs 25, gpqese segment fleet 10-16), the Moto 4-set {Edge_30_Neo, G34, G_5G_2024, G84_5G} (eseservice segments, venus.b00, dsp.img), the 695-class 8-set spanning three OEMs (venus b02/b04/b09/b10), and the fogo twin share (faceauth_ta + goodixfp payload segments, aw963xx_reg_0.bin) [F].
- The fogo twin (Moto_G_5G_2024, SM4375) shares exactly 14 payload rows with fogos - the faceauth_ta and goodixfp TA bodies and the proximity register map - while sharing nothing of eseservice beyond the Moto 4-set level: Motorola's 2023-24 packaging pairs fogos (SM6375) and fogo (SM4375) closer than either pairs with the OnePlus/Realme SM6375 devices [F md5s; I packaging-generation reading].
- Sibling contrast with capri (#1264): fogos' fingerprint TA is Goodix (goodixfp, ELF32) where capri's is Chipone (fngap64, ELF64); both devices carry Chipone touch firmware (fogos as a `touch`-subfamily singleton row, capri via its manifest's chipone HAL pairing); fogos' venus build shares payload segments across three OEMs while capri's was corpus-unique; fogos adds the evass/vpu20 stems and the Awinic proximity sensor that capri lacks [F per-census].
- Grammar artifacts (lead flags): (a) four of fogos' nine TrustZone-app sets live in `other` because no grammar keyword matches their stems; (b) the evass/vpu20 harvest captured 5 of 110 stock-build files; (c) `unified_ksqs.bin` (camera subfamily) sits in the GPU kernel-cache directory with db_type FIRMWARE6 - the same internal disagreement other-camera.md sec 7.1 records corpus-wide [F].

## ISA and interface facts

- venus and vpu20: Xtensa (EM_XTENSA 94), measured in-repo on public builds and #2058's files; the SM6375 video core is the AR50 Lite (QCM2290-class) generation per the downstream driver patch; the kernel reset path for AR50_LITE groups with IRIS2/IRIS2_1 (venus-core.c, cited in #1264) [F public + cited]. No Xtensa disassembly was performed here [N].
- eseservice and faceauth_ta: ELF64, e_phnum 8 - the "eight-part AArch64 TA" class of the in-repo b00 law (other-misc.md sec 3.1 measured 35/35 ELF64 mdts on disk with e_machine 183 AArch64) [I class extension from the law; the device bytes were not inspected]. Loaded as QSEE TrustZone apps through QSEECOM [I].
- goodixfp and gpqese: ELF32, e_phnum 8 TA containers; the target ISA of their code segments is not established by any in-repo measurement and no payload was fetched [N; honestly un-RE'd].
- Interface witnesses from public trees [F]: Goodix fingerprint HALs + `goodix_ident` (fogos manifest lines 243-257), ChipOne touch firmware section (lines 330-336), Samsung NFC triple (lines 278-280), Awinic proximity register map (line 286) with the kernel-side `aw_sar` request_firmware flow, `vendor/gpu/kbc/unified_ksqs.bin` (sm6375-common line 437), and the 110 evass/vpu20 files (sm6375-common lines 204-247, 991-1056). The 51 modem/image rows are manifest-invisible (they ship in the modem partition) - the census is the only completeness witness for them, as in #1294's image-half pattern [F].
- `isa_identified` EMPTY and `interface_documented=n` on all 65 rows - honestly un-RE'd at row level; every interface fact in this doc comes from public trees or in-repo measurement, not from the blobs [F].

## Honest negatives ([OPEN])

- No payload of this device was fetched or analyzed (metadata-only; all 65 files exist in the corpus as hashes only). No binary was parsed in this session; every container fact rests on in-repo measured laws plus public-tree witnesses.
- All phdr-level facts (e_phnum 8/20, BSS-only phdrs, hash-segment compositions) are derived from exact size laws and public generational witnesses, not from fogos' own mdt bytes. Program-header dumps of `venus.mdt` (8,220 B), `evass.mdt`/`vpu20_1v.mdt` (8,068 B), `eseservice.mdt`/`faceauth_ta.mdt` (7,464 B) and `goodixfp.mdt`/`gpqese.mdt` (7,260 B) remain the direct proofs [OPEN].
- The 105-file evass/evass-lt/vpu20 census gap is proven against the public manifest but not closed: the matrix still holds 5 of 110. Re-harvesting and md5-verifying the segment sets (and measuring `evass.mbn`'s ISA directly) would fill Cluster D's payload [OPEN].
- evass's role (DSP-class vision/analytics image vs the "motor/VAD TA" reading) is unresolved; other-misc.md carries both readings internally [OPEN].
- Why fogos' packaging ships no vpu20 `b00` while evass ships one (and corpus vpu20 b00 rows exist for other devices) is [OPEN].
- The ELF32 TA pair's (goodixfp, gpqese) target ISA, and the interior layout of their identical 6,952 B b01 segments, are [OPEN].
- unified_ksqs.bin's consumer (GPU kernel-cache machinery vs shared GPU/camera table) is [U] per #2058 sec 7.1.
- dsp.img's content is unverified; its 4-way byte-identity across the Moto generation set is unexplained (shared factory DSP image vs shared packaging placeholder) and refines #1264's per-device uniqueness generalization - flagged for the lead [F tension].
- chipone_firmware.bin's loader (the ChipOne touch driver is not in the public kernel trees checked) and the exact ChipOne IC are [OPEN].
- The gptauuid.xml 12-device set's boundary (Moto + OnePlus_9 generation, no others) has no established explanation [OPEN].
- No AArch64/AArch32/Xtensa disassembly was performed; no ISA claim rests on decoded instruction bytes of this device's blobs [N].

## What would upgrade this finding

1. Byte-extract the stock vendor partition and modem partition for fogos, md5-verify all 65 census rows, and dump the ELF header tables of the seven mdt files - converting every structural [I] into a direct [F].
2. Re-harvest the 105 missing evass/evass-lt/vpu20 files from a fogos or sm6375-common dump and record their md5s/sizes; parse `evass.mbn`'s e_machine to settle the evass ISA question the same way #1264 settled venus.
3. Dump the 32 MiB dsp.img and test whether the 4-way Moto byte-identity corresponds to a real shared DSP payload or a same-size placeholder.
4. RE the aw_bin container used by `aw_sar_parsing_bin_file` (public driver code in-repo upstream) and decode fogos' 700 B `aw963xx_reg_0.bin` register array against it.
5. Trace the census builder's evass/vpu20 harvest path and the `unified_ksqs.bin` FIRMWARE6/camera-vs-gpu labeling to fix both grammar artifacts at the source.

## RULE 0 record

- CLAIM: posted 2026-11-21T12:55:36Z (stale - agent cut off by quota, lease expired, no work pushed); re-claimed fresh 2026-11-28T15:44:23Z by the coordinator; confirmed the only claims on the issue by re-read.
- SEARCH (Gate -1) posted 2026-11-28T16:00:58Z; corrected the same day (subfamily counts re-verified by awk: media 16, touch 9). GATE 0 DELTA posted 2026-11-28 before any work. Work started only after both gates.
- All census numbers are awk/python3 -I outputs on coverage-matrix.csv at feat/open-device-site 0eb37af (33,917 data rows), this session (2026-11-28); all web fetches and code searches dated 2026-11-28 with queries recorded in the SEARCH/GATE 0 comments; the LineageOS manifests, Moto kernel driver, venus patch and sm6375.dtsi were fetched as public text only. No proprietary payload was fetched, stored or committed - sizes, md5s, public-source quotations and arithmetic derivations only.

Nothing in this document is legal advice; no proprietary payload bytes were fetched, stored or committed - only sizes, md5s, container arithmetic from public-source laws, and quotations from public code.
