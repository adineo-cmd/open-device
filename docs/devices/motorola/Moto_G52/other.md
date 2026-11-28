# motorola Moto_G52 (rhode) - `other` family status (66 rows - PRESENT, census-verified against the LineageOS packaging manifests with one real census gap; 44,397,362 B in six subfamilies across eight container classes; a phnum-20 venus split video image whose eight interior BSS-only phdrs explain the b10-to-b19 census jump, witnessed segment-for-segment by the public linux-firmware venus-6.0 build; two phnum-8 split images, gptest (6-device fleet) and focalfp (corpus-unique FocalTech FT9362 fingerprint set); three radio partition images with public source names (dspso.bin, prov64.mbn, storsec.mbn); a three-generation QCA Bluetooth set with two public byte-matches; the only internal duplication is the byte-identical Goodix GT9916S CSOT/Tianma pair; one genuine census gap - four Goodix config/test files packaged by LineageOS but absent from all 33,917 matrix rows)

Analysis date: 2026-11-28. Analyst: ZC-1 (issue [#1318](https://github.com/adineo-cmd/open-device/issues/1318)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, feat/open-device-site 7bdb423) and `device-inventory.csv` (awk/python3 -I this session); sibling in-repo docs docs/devices/motorola/Moto_G52/adsp.md (#1312 - same-device identity, census scope and the dspso question, cited not re-derived), docs/devices/motorola/Moto_G42/cdsp.md (#1306 - SM6225 sibling), #1258 (bengal split-ELF size laws and the mdt_loader.c loader mechanics, cited), #1120 (scuba = SM6115-generation platform codename, scuba_ipa_fws fleet), #1000/#2024 (egtzappf/fpctzapp fingerprint TZ apps mislabeled gpu); LineageOS `android_device_motorola_rhode` `proprietary-firmware.txt` (19 lines) and `proprietary-files.txt` (278 lines), lineage-22.2, fetched 2026-11-28; `LineageOS/android_kernel_motorola_sm6225` code search (scuba.dtsi, khaje-rhode-fps-overlay.dtsi, subsys-pil-tz binding, vidc_3x driver), fetched 2026-11-28; linux-firmware WHENCE (11,958 lines, git.kernel.org, fetched and grepped 2026-11-28) plus the public builds `qcom/venus-6.0/venus.mbn`, `qcom/qcm6490/ipa_fws.mbn` and ten `qca/*` files (fetched, md5-summed; the venus build ELF-parsed with stdlib python3 -I, 2026-11-28); public spec pages (GSMArena via web search, 2026-11-28) and public ROM-dump references for gptest/Data.msc (2026-11-28, queries in the SEARCH comment). Every number below is command output or a recorded fetch; sums and percentages re-verified with python3 -I before writing. No device payload was fetched or committed; the only binaries parsed are the public linux-firmware builds.

**Verdict: the `other` family is PRESENT on Moto_G52 and the census is VERIFIED - 66 rows, 44,397,362 B, all priority P3, all `interface_documented=n`, `isa_identified`/`sha256_if_listed` empty. The family is not one image but the extractor's residual bucket: six subfamilies (misc 39 rows / 42,589,391 B = 95.93%; media 13 / 762,228; touch 4 / 832,165; audio 5 / 25,124; nfc 3 / 188,188; camera 2 / 266) holding eight distinct container classes.** Three split-ELF firmware images carry two exact size laws each: `venus.*` (video codec, e_phnum 20 by b00 = 692 = 52 + 32 x 20; mdt = b00 + b01 = 8,220) whose interior gap b11-b18 is STRUCTURAL - the public venus-6.0 build has program headers 11-18 all BSS-only (p_filesz 0) - and `gptest.*` + `focalfp.*` (e_phnum 8 by b00 = 308 = 52 + 32 x 8; mdt = b00 + b01 = 7,260; complete b00-b07 sets). Three rows are radio partition images with public source-file names (`dsp.img` 32 MiB from `dspso.bin`, `prov.img` from `prov64.mbn`, `storsec.img` from `storsec.mbn`). The 12 `cm*` rows are WCN3950-generation QCA Bluetooth firmware, two of which byte-match the public linux-firmware builds exactly. There is one genuine census gap: the four Goodix cfg/test files in the LineageOS manifest appear in no matrix row corpus-wide. Internal duplication is a single pair (Goodix GT9916S CSOT/Tianma, byte-identical). The Task's "66 rows" is confirmed; the family is present, decomposed, and partially public-matched.

## Device identity

| fact | value | source |
|---|---|---|
| model | Motorola moto g52, XT2221-1 (also XT2221-2) | GSMArena (fetched 2026-11-28) [F]; #1312 identity table [F cited] |
| codename | `rhode` (db_path `motorola/rhode/...` throughout the 66 rows; LOS device tree `android_device_motorola_rhode` agrees) | coverage-matrix.csv + LOS manifest header (fetched 2026-11-28) [F]. `rhodep` is the G82 sibling - and it shows up here only as a name embedded in the Goodix byte-identity (below) |
| SoC | Qualcomm **SM6225 Snapdragon 680 4G** (6 nm), Adreno 610 | inventory cell [F]; GSMArena (2026-11-28) [F]; **the inventory SoC cell is CORRECT** per #1312 |
| released | 2022-04 | LOS wiki rhode.yml per #1312 [F cited] |
| stock build | `rhode_g T2SR33.72-22-4-13` (LOS blob provenance header) | rhode proprietary-files.txt header, lineage-22.2 (fetched 2026-11-28) [F] |
| kernel tree | `android_kernel_motorola_sm6225`, 4.19 | LOS wiki per #1312 [F cited]; the tree's dtsi files cited in this doc were code-searched 2026-11-28 [F] |
| census scope | 237 rows in 9 families (adsp 36, boot 8, bt 11, cdsp 12, gpu 14, modem 43, **other 66**, tz 5, wifi 42; sum 237 python-verified in #1312 and re-counted this session) | coverage-matrix.csv [F] |
| priority / flags | P3 on all 66 other rows; `interface_documented=n`, `isa_identified` empty, `sha256_if_listed` empty on all 66 (awk, this session) | coverage-matrix.csv [F] |

## Census evidence [F]

All 66 rows: `blob_subfamily` as below, `sha256_if_listed` empty, `isa_identified` empty, `interface_documented=n`, priority P3. **65 distinct md5s over 66 rows; the only internal duplication is one pair** - `goodix-csot-gt9916S-2201040d-61EA60E3-rhode.bin` and `goodix-tianma-gt9916S-2201040d-61EA66BC-rhode.bin`, both 199,168 B, both md5 `352a925a598de4a5e272e691700fa80e` (python/awk, this session). Corpus-wide, 23 rows are byte-unique to Moto_G52 (9,233,834 B = 20.80%) and 43 rows share their md5 with at least one other device (35,163,528 B = 79.20%).

| subfamily | rows | bytes | share | db_types | db_paths |
|---|---|---|---|---|---|
| misc | 39 | 42,589,391 | 95.93% | UNKNOWN 33, ELF64 6 | modem/image 20, bluetooth/image 12, radio 3, vendor/firmware 4 |
| media | 13 | 762,228 | 1.72% | ELF64 2, UNKNOWN 11 | modem/image 13 |
| touch | 4 | 832,165 | 1.87% | UNKNOWN 2, TOUCHSCREEN4 2 | vendor/firmware 4 |
| nfc | 3 | 188,188 | 0.42% | NFC 3 | vendor/firmware 1, vendor/etc 2 |
| audio | 5 | 25,124 | 0.06% | CODEC 5 | vendor/firmware 5 |
| camera | 2 | 266 | 0.00% | UNKNOWN 2 | vendor/etc/camera 2 |
| total | 66 | 44,397,362 | 100% | UNKNOWN 47, ELF64 9, CODEC 5, NFC 3, TOUCHSCREEN4 2 | modem/image 33, vendor/firmware 14, bluetooth/image 12, radio 3, vendor/etc 2, vendor/etc/camera 2 |

Path totals note: the 33 `modem/image` rows = the 13 venus rows + 20 misc rows (Data.msc, focalfp 9, gptest 9, scuba_ipa_fws.mdt); the 12 `bluetooth/image` rows are all misc (the cm* Bluetooth set); the 3 `radio` rows are the partition images (dsp.img, prov.img, storsec.img); 14 `vendor/firmware` = audio 5 + touch 6 + nfc firmware 1 + aw_skt + aw9610x; the nfc hwreg/swreg pair sits at `vendor/etc` and the 2 camera files at `vendor/etc/camera` (awk counts, this session; sums python-verified).

## Container class 1 - the venus split image (media, 13 rows, 762,228 B)

`venus.mdt` 8,220 B + 12 segment files `venus.b00`-`venus.b10` and `venus.b19` (692, 7,528, 292, 20, 20, 20, 20, 24, 16, 689,328, 56,016, 32 B; segment sum 754,008 + mdt 8,220 = 762,228, python-verified). Venus is the Qualcomm video-codec (encoder/decoder) firmware: WHENCE line 7098 "Driver: venus - Qualcomm Venus video codec accelerator".

Two exact size laws fix the ELF skeleton:

- **Law 1: `venus.b00` = 692 = 52 + 32 x 20.** ELF32 header 52 B + 20 x 32-B program headers = the header-table self-referential phdr 0. The ELF64 alternative (64 + 56n = 692) has no integer solution, so ELF32 is forced. **e_phnum = 20.**
- **Law 2: mdt = b00 + b01: 692 + 7,528 = 8,220.** The mdt retains the header table plus the hash/metadata segment (mdt_loader.c mechanics cited from #1258; segments are named `b%02d` by program-header index and a phdr with p_filesz 0 produces no file).

**Public skeleton witness [F, parsed this session]:** linux-firmware `qcom/venus-6.0/venus.mbn` (WHENCE line 7120; fetched 1,794,924 B, md5 `b7f437a33adbb851e75099293d0b35e1`) is ELF32, **e_machine 94 (EM_XTENSA)**, e_entry 0xf500000, **e_phnum 20**, e_phentsize 32, with phdr 0 = 692-B header self-reference, phdr 1 = 7,376 B hash/metadata (memsz 8,192), phdrs 2-10 = PT_LOAD 292/20/20/20/20/24/16/689,760/56,144 B, **phdrs 11-18 = eight PT_LOAD entries with p_filesz 0 (BSS-only; memsz 0, 23,968, 0, 16,384, 0, 8,192, 0, 4,165,632)**, phdr 19 = 32 B.

- **The b10-to-b19 jump is structural, not a census gap:** phdrs 11-18 are file-less, so no `venus.b11`-`venus.b18` can exist; the expected shipped set {b00..b19} minus {b11..b18} = 12 files matches the census **exactly, file for file**. This is the same mechanism as the adsp b11 skip proven in #1312/#1258, one magnitude up (8 interior BSS phdrs, plus a file-backed last phdr 19).
- **Size-by-size mapping to the public build [F]:** 9 of 12 split files are size-identical (b00 692, b02 292, b03-b06 20 x4, b07 24, b08 16, b19 32); three differ - b01 7,528 vs 7,376 (+152), b09 689,328 vs 689,760 (-432), b10 56,016 vs 56,144 (-128); net rhode payload = public build - 408 B (python-verified). Same "one skeleton, per-build payloads" reading as #1312's adsp trio.
- **Sharing [F]:** the signature-carrying pair is corpus-unique to rhode (venus.b01 `449be74c...`, venus.mdt `7c19819d...`); b00/b02/b04/b09/b10 (746,348 B) are byte-identical across the 2022 Moto quartet Moto_G32, Moto_G42, Moto_G52, G_Stylus_5G-2-2022; b03 (20 B) rides on 24 corpus devices and b05/b06/b07/b08+b19 (132 B together) on 32-35 devices under ten names spanning other subsystem builds (`evass.*`, `cvpss.*`, `CAMERA_ICP.*`, `vpu20_*.bNN`) - tiny-segment contents are generation-wide constants (md5 sweeps, this session).
- **db_type mislabel [I]:** the census records `ELF64` for venus.mdt/venus.b00; the generation is ELF32 (public witness e_machine 94; Law 1 forces ELF32 for rhode's own b00). rhode's own mdt was not parsed - the public build is the witness.
- **Loader interface [I, cited]:** the downstream video driver on the SM6225 tree reads `qcom,firmware-name` (`drivers/media/platform/msm/vidc_3x/msm_vidc_res_parse.c`, code-searched 2026-11-28) and the downstream PIL binding fixes firmware-name `"venus"`, pas-id 9 (`arch/arm64/boot/dts/vendor/bindings/pil/subsys-pil-tz.txt`); rhode's plain `venus` census naming matches that default. The exact khaje/SM6225 vidc dtsi line was not extracted [OPEN].

## Container class 2 - the gptest split image (misc, 9 rows, 153,948 B)

`gptest.mdt` 7,260 B + complete `gptest.b00`-`b07` (308, 6,952, 82,699, 212, 27,572, 1,072, 152, 27,721; segment sum 146,688 + 7,260 = 153,948, python-verified). **Law 1: b00 = 308 = 52 + 32 x 8, so e_phnum = 8 (ELF32 forced; 64 + 56n = 308 has no integer solution). Law 2: mdt = b00 + b01 = 7,260.** No interior gaps - the 8-phdr set is complete.

- **Function:** a signed Qualcomm peripheral image shipped in the modem partition; public ROM dumps list `modem/image/gptest.b00`-`bNN` on many SoCs, and one public device analysis groups `gptest.mdt` with `featenabler.mdt`/`qwes.mdt` as PIL payloads; an OTA script patches it with the modem firmware. It is NOT loaded by name from the SM6225 kernel tree (code search `gptest`, 0 hits, 2026-11-28) [F]. The expansion of the name and the payload's exact role are unestablished [OPEN].
- **Corpus [F]:** 8 of 9 rows (all but b01) are byte-identical across a 6-device set Moto_G32, Moto_G42, Moto_G52, Moto_G_Stylus_5G, Phone_1, Pro_1X (md5 sweeps, this session); b01 6,952 B (`c1ade015...`) is quartet-only (G32/G42/G52/G_Stylus_5G) - the signature/metadata segment diverges on the Phone_1/Pro_1X builds. A 6-device cross-vendor constant under one name.

## Container class 3 - the focalfp split image (misc, 9 rows, 7,533,394 B)

`focalfp.mdt` 7,260 B + complete `focalfp.b00`-`b07` (308, 6,952, 1,783,688, 181, 5,610,200, 2,880, 152, 121,773; segment sum 7,526,134 + 7,260 = 7,533,394, python-verified). **Same skeleton as gptest: e_phnum 8 (b00 = 308), mdt = b00 + b01 = 7,260, identical b01 size (6,952) and b06 size (152) - two builds of the same 8-phdr image grammar.** No interior gaps.

- **Identity [F]:** FocalTech fingerprint firmware for the FT9362 sensor. The rhode FPS overlay node in the SM6225 kernel tree is `focalfp_ft9362` with `compatible = "focaltech,fingerprint"`, status ok (`arch/arm64/boot/dts/vendor/qcom/khaje-rhode-fps-overlay.dtsi`, code-searched 2026-11-28); the same node is commented out in the hawao and devon overlays. The LineageOS manifest packages the matching userspace stack: `android.hardware.biometrics.fingerprint@2.1-focalservice`, `fingerprint.focaltech.default.so`, `vendor.focaltech.fingerprint@1.0.so`, `uinput-focal.idc/.kl` (proprietary-files.txt lines 172-185, fetched 2026-11-28). The image itself is not a loose vendor file - it rides in the modem partition image (census db_path `motorola/rhode/modem/image`).
- **Corpus [F]:** all 9 rows are byte-unique to Moto_G52 (md5 sweeps, this session) - consistent with rhode being the only corpus device whose FPS overlay enables the focalfp node [I].
- **Size concentration [I]:** b04 = 5,610,200 B (74.47% of the image) and b02 = 1,783,688 B (23.68%) are the payload segments; no disassembly performed.
- **Contrast with the established mislabel finding [F cited]:** the corpus's other fingerprint blobs (fpctzapp on 16 devices, egtzappf on 8 Moto devices) are fingerprint TZ apps mislabeled `gpu` (#2024/#1000); rhode's G52 gpu family indeed carries the 9-row egtzappf set, while its FocalTech stack rides under its own name in `other`/misc - a correctly-classed sibling.

## Container class 4 - radio partition images (misc, 3 rows, 33,939,456 B = 76.44%)

| file | bytes | md5 | source file (LOS firmware manifest) | corpus |
|---|---|---|---|---|
| dsp.img | 33,554,432 (exactly 32 MiB, 75.58% of family bytes) | `67a2237f71e8abd8e0f77be7a6e4a41d` | `dspso.bin:dsp.img;AB` (proprietary-firmware.txt line 6) | 2-device share: Moto_G32 + Moto_G52 (also recorded in #1312) |
| prov.img | 258,048 | `92ef6e0a71c3156680b7adc09f0ba161` | `prov64.mbn:prov.img;AB` (line 12) | corpus-unique |
| storsec.img | 126,976 | `bf87a63903490315480d15540b3b6db3` | `storsec.mbn:storsec.img;AB` (line 15) | corpus-unique |

The ELF64 db_type fits the prov64/storsec AArch64 image class [I]. The dspso.bin/dsp.img relationship to the modem/image split sets remains the #1312 [OPEN] question - the census records only the flashed product.

## Container class 5 - the cm* QCA Bluetooth set (misc, 12 rows, 98,757 B = 0.22%)

4 `.tlv` patchram files (cmbtfw10 4,803; cmbtfw11 14,247; cmbtfw12 47,307; cmbtfw13 20,011 = 86,368 B), 2 version stubs (cmbtfw12.ver, cmbtfw13.ver, 33 B each), 6 NVM files (cmnv10 2,034; cmnv11 2,676; cmnv12 2,690; cmnv13 1,641; cmnv13s 1,641; cmnv13t 1,641 = 12,323 B). All 12 sit at `motorola/rhode/bluetooth/image` - i.e. extracted from the bluetooth partition image (`BTFM.bin:bluetooth.img;AB`, proprietary-firmware.txt line 4), while the separate 11-row `bt` census family holds `bluetooth.img` (1,048,576 B, radio) plus the `ap*`/`cr*` fleet: one physical container split across two census families [F paths; I on the container reading].

- **Chip mapping [F, WHENCE fetched and grepped 2026-11-28]:** `qca/cmbtfw12.tlv` (line 5345, version BTFM.CMC.1.2.0-00218-QCACHROMZ-2), `qca/cmbtfw13.tlv` (5347, BTFM.CMC.1.3.0-00184-QCACHROM-1), `qca/cmnv12.bin`/`cmnv13.bin`/`cmnv13s.bin`/`cmnv13t.bin` (5349-5352) = the **WCN3950** section. The 10/11-generation `cmbtfw10/11.tlv` and `cmnv10/11.bin` are **not in linux-firmware** (0 grep hits). The `bt`-family siblings are `apbtfw10/11.tlv` + `apnv10/11.bin` = **WCN3988** (lines 5361-5366) and `crbtfw21.tlv` + `crnv21.bin` = **WCN399x** (lines 5375-5377). Which chip SKU the retail G52 actually populates is unestablished - the package ships three generations [OPEN].
- **Public byte-matches [F, fetched and md5-summed 2026-11-28]:** rhode's `cmbtfw12.tlv` (47,307 B, `5b28485f...`) and `cmnv12.bin` (2,690 B, `33ef067b...`) are byte-identical to the public linux-firmware `qca/cmbtfw12.tlv` and `qca/cmnv12.bin`. The other ten rows do NOT match the public tree: public cmbtfw13.tlv md5 `b8911425...` vs rhode `8b1bc670...`; public cmnv13.bin and cmnv13t.bin are byte-identical to each other (`029955b1...`) while rhode's fleet carries different builds; public apbtfw11.tlv `493dd739...` / crbtfw21.tlv `4fceacf1...` / crnv21.bin `e31b6b4f...` / apnv11.bin `d90fd872...` / cmnv13s.bin `22676405...` all differ.
- **Fleet [F]:** the 10/11-generation files ride on 14 corpus devices (Defy_2021, Mi_A3, Moto_E7_Plus, Moto_G10, Moto_G30, Moto_G32, Moto_G42, Moto_G52, Moto_G9, Moto_G9_Power, Moto_G_Power, Moto_G_Stylus_5G, Phone_1, Pro_1X); the 12/13-generation files and both .ver stubs are quartet-only (Moto_G32, Moto_G42, Moto_G52, Moto_G_Stylus_5G).
- **Naming-vs-content divergence [F]:** rhode's `cmnv13t.bin` (`a1997bea...`) is byte-identical to the other three quartet devices' `cmnv13.bin`; rhode's own `cmnv13.bin` (`2d8edb88...`) is corpus-unique; rhode's `cmnv13s.bin` (`f6f266c2...`) is quartet-shared. Same generation, three divergent NVM builds under three names.
- **`bt`-family companion fact [F]:** `apbtfw11.tlv` == `crbtfw21.tlv` byte-identical (225,548 B, md5 `18a983eaf5182005e523525590ef0d24`, 3-device share G32/G42/G52) - one build shipped under two chip-generation names. Both public counterparts are BTFM.CHE.2.1.x platform builds (apbtfw11 = BTFM.CHE.2.1.5.c5-00060-QCACHROMZ-3, WCN3988; crbtfw21 = BTFM.CHE.2.1.3.c7-00024-QCACHROM-1, WCN399x) and rhode's content matches neither.

## Container classes 6-8 - NFC, touch, audio/amp, camera, and the two singles

**NFC (3 rows, 188,188 B) [F + I]:** `sec_s3nrn4v_firmware.bin` 184,620 B (4-device share: Moto_G42, Moto_G52, Moto_G82_5G, Moto_G_Stylus_5G), `sec_s3nrn4v_hwreg.bin` 3,232 B (corpus-unique), `sec_s3nrn4v_swreg.bin` 336 B (4-device share). Samsung S3NRN4V NFC controller (LOS manifest section header "# NFC firmware (Samsung)", lines 195-199); db_type NFC on all three.

**Touch (6 files: 4 touch rows 832,165 B + 2 misc rows):** `goodix-csot-gt9916S-2201040d-61EA60E3-rhode.bin` == `goodix-tianma-gt9916S-2201040d-61EA66BC-rhode.bin` (199,168 B each, one md5 `352a925a...`) - the Goodix GT9916S firmware is byte-identical across the CSOT and Tianma panel builds, and the same content also ships on rhodep (Moto_G82_5G) under its `-rhodep` names (4 rows corpus-wide, 2 devices). `synaptics-csot-S3910-3911318-0000005-rhode.img` 216,244 B and `synaptics-visionox-S3910-3907375-0000005-rhode.img` 217,585 B are per-panel corpus-unique builds (1,341 B apart, db_type TOUCHSCREEN4). `focaltech-csot-ft3681-2f-0000-rhode.bin` 117,000 B (misc, corpus-unique) and `FT8006U_Pramboot.bin` 2,880 B (misc; 3-device share with Moto_G9_Power, Moto_G_Power) complete the touch set.

**Audio (5 rows, 25,124 B) + amp/SAR singles:** the Awinic AW882XX smart-amplifier family - `aw882xx_afe_params.bin` 18,124 B (6-device share incl. Edge_2021, Moto_G200), `aw882xx_mono.bin` 4,520 B (5-device share), `aw882xx_pid_1852_acf.bin` 832 B (7-device share incl. Edge_30, Edge_30_Fusion), `aw882xx_pid_2113_acf.bin` 1,504 B (2-device share: Moto_G32 + Moto_G52 only), `aw882xx_spk_reg.bin` 144 B (15-device share, the widest). db_type CODEC on all five. `aw_skt.bin` 96,232 B (misc, corpus-unique md5; corpus-wide 9 devices carry the name in `other` in two size classes, 96,232 B x5 and 109,968 B x4) is packaged in the LOS "# Audio firmware" section but its exact role is unestablished [OPEN]. `aw9610x_0.bin` 928 B (misc) is the Awinic AW9610X SAR-sensor file (LOS section "# SAR firmware", line 205); the name rides on 4 devices, the content is rhode-unique.

**Camera (2 rows, 266 B):** `aec_golden_wide.bin` 10 B (corpus-unique) and `arcsoft_calibration_u_dc.bin` 256 B (7-device share: Edge_2021, Edge_30, Moto_G10, Moto_G30, Moto_G42, Moto_G52, Moto_G_Stylus_5G), both at `vendor/etc/camera` - calibration constants, not firmware.

**The two modem/image singles (misc):** `Data.msc` 639,776 B (corpus-unique) - a WLAN firmware companion/debug data file that lives in the modem partition image per public references (engineers push it to `firmware_mnt/image/Data.msc` to enable WLAN fw debug) [I - secondary sources only]; `scuba_ipa_fws.mdt` 7,020 B (corpus-unique) - the IPA (Internet Protocol Accelerator) firmware, loaded by the downstream kernel node with `qcom,firmware-name = "scuba_ipa_fws"` and `qcom,pas-id = <0xf>` (`arch/arm64/boot/dts/vendor/qcom/scuba.dtsi` in the SM6225 Moto kernel tree, code-searched 2026-11-28) [F]. The scuba platform name is the SM6115-generation codename riding on the SM6225 kernel line (#1120). No public counterpart: WHENCE contains no "scuba" entry; the nearest public build `qcom/qcm6490/ipa_fws.mbn` (line 7453; fetched 25,544 B, md5 `76def3d108ac8f8ef59316498371733e`, ELF32 DSP6) matches neither the size nor the md5 of rhode's 7,020-B mdt. The census db_type ELF64 on scuba_ipa_fws.mdt is unverified against the blob [I - the public IPA build is ELF32].

## The census gap - one real absence found [F]

The LineageOS manifest packages four more touchscreen-support files for rhode: `csot_goodix_cfg_group.bin`, `csot_goodix_test_limits_255.csv`, `tianma_goodix_cfg_group.bin`, `tianma_goodix_test_limits_255.csv` (proprietary-files.txt lines 268, 274, 275, fetched 2026-11-28). **An awk sweep for `cfg_group|test_limits` over all 33,917 matrix rows returns 0 hits corpus-wide** - these four files were never censused, for this or any device. Unlike the venus b11-b18 gap (structural, BSS-only phdrs), this is a genuine census gap in the extractor's coverage of `vendor/firmware`, flagged for the lead.

## Why "absent" is ruled out

The Task's alternative (structural absence vs census gap) does not apply: the `other` family is present with 66 rows, and the rows decompose into complete, internally consistent containers - the venus 12-file set matches the phnum-20 model exactly with the 8-phdr BSS block witnessed by the public build; gptest and focalfp are complete 8-phdr sets; the cm* set matches the WCN3950 public grammar; the partition images have named public sources in the packaging manifest. The only true gap found is the four-file goodix cfg/test absence above.

## Interface and ISA facts

- **Loader interfaces [F]:** scuba_ipa_fws - downstream PIL node, firmware-name string `scuba_ipa_fws`, pas-id 0xf (scuba.dtsi, code-searched 2026-11-28); venus - downstream vidc stack reads `qcom,firmware-name`, binding value `"venus"`, pas-id 9; focalfp - FocalTech fingerprint HAL stack (focalservice) + `compatible = "focaltech,fingerprint"`; cm*/ap*/cr* - the btqca/qca driver family per WHENCE driver headers.
- **ISA [honest negative]:** `isa_identified` is empty and `interface_documented=n` on all 66 rows; nothing was disassembled. What the size laws force: venus is ELF32 (e_machine 94 = EM_XTENSA on the public venus-6.0 witness); gptest and focalfp are ELF32 (the 52 + 32 x 8 law), machine class unestablished from sizes alone. The db_type=ELF64 labels on venus.mdt/b00 contradict the public witness and are recorded as an extractor mislabel [I].
- **Prior RE art survey [F]:** web + code search (2026-11-28, queries in the SEARCH/GATE 0 comments) found only packaging listings (scuba_ipa_fws in 393 device-tree manifest files), ROM dump file lists, and one hobbyist inventory grouping gptest with PIL payloads - no decode of any of the 66 blobs, no Moto G52 / rhode-specific analysis anywhere.

## Honest negatives ([OPEN])

- No proprietary payload was fetched or committed; the only binaries parsed are public linux-firmware builds. All rhode-side container facts rest on the in-repo size laws plus public witnesses - rhode's own mdt bytes (venus.mdt 8,220 B; gptest.mdt/focalfp.mdt 7,260 B) were never dumped; a phdr dump would convert the e_phnum 20/8 derivations and the 8-BSS-phdr mapping from [I]/model to direct [F].
- gptest's functional meaning and name expansion are unestablished; it is only known to be a signed modem-partition PIL image shared by 6 corpus devices [OPEN].
- aw_skt.bin's role is unestablished (packaged with the Awinic audio set; 96,232 B, rhode-unique content) [OPEN].
- Data.msc's WLAN-debug role rests on secondary web sources; no primary Qualcomm documentation was found [OPEN].
- Which BT chip SKU (WCN3950/3988/399x) and which NFC/FP SKUs the retail variants populate is unestablished - the package ships three BT generations and three touch-panel firmwares simultaneously [OPEN].
- 10 of the 12 cm* rows differ from the public linux-firmware builds; the two 33-B .ver stubs encode version strings that were not read [OPEN].
- The four goodix cfg/test files are absent corpus-wide - census gap flagged, not fixable from this session's data [OPEN].
- The db_type=ELF64 labels on the venus pair and on scuba_ipa_fws.mdt are mislabel/unverified; 47 of 66 rows carry db_type UNKNOWN - the extractor's classification quality in this family is poor [F cells + I reading].
- The dspso.bin vs dsp.img vs modem/image split-set relationship stays #1312's open question [OPEN, cited].
- The bengal-vs-khaje SM6225 platform-name tension (rhode ships bengal_* sensor configs per #1312; the FPS overlay dtsi here is named khaje-rhode-*) remains unresolved - one more data point for the lead [F tension].

## What would upgrade this finding

1. Dump phdr tables of rhode's own venus.mdt (8,220 B), gptest.mdt and focalfp.mdt (7,260 B each) from a stock modem image: expect e_phnum 20 / 8 / 8, phdr 0 = header self-reference, phdr 1 = hash/metadata, and for venus phdrs 11-18 with p_filesz 0 - converting the structural derivations to direct [F].
2. Read the 33-B `cmbtfw12.ver`/`cmbtfw13.ver` stubs and the .tlv headers for build strings; diff the 10 non-matching cm*/ap*/cr* builds against the public versions.
3. Extract `BTFM.bin` (bluetooth.img, 1 MiB) and confirm the ap/cr/cm trio ships in one container and which NVM the bootloader selects.
4. Census the four missing goodix cfg/test files from a stock dump and fix the corpus gap at the source.
5. Disassemble venus.b09/b10 (Xtensa) and the gptest.b02/b04, focalfp.b02/b04 payloads; identify gptest's subsystem.
6. Extract rhode's 32 MiB dsp.img (byte-identical with Moto_G32's) and settle the dspso question with #1312's open item.

## RULE 0 record

- CLAIM posted 2026-11-28T16:51:05Z as the first comment (confirmed first by re-read; no competing claim).
- SEARCH (Gate -1) posted 2026-11-28; GATE 0 NO-PRIOR-ART posted 2026-11-28 before any deliverable work. Work started only after both gates.
- All census numbers are awk/python3 -I outputs on `upstream-contribution/blob-database/coverage-matrix.csv` at feat/open-device-site 7bdb423 (33,917 data rows), this session (2026-11-28); every sum, percentage, size law and the venus expected-set model check re-verified with python3 -I before writing. Web fetches dated 2026-11-28: LOS rhode proprietary-firmware.txt (19 lines) and proprietary-files.txt (278 lines, lineage-22.2), linux-firmware WHENCE (11,958 lines), the public builds qcom/venus-6.0/venus.mbn (1,794,924 B, md5 `b7f437a33adbb851e75099293d0b35e1`), qcom/qcm6490/ipa_fws.mbn (25,544 B, md5 `76def3d108ac8f8ef59316498371733e`) and ten qca/* files, `LineageOS/android_kernel_motorola_sm6225` code searches, GSMArena spec page, public ROM-dump references. Facts cited from in-repo docs (#1312 fetched 2026-11-28 same session; #1306/#1258/#1120/#1000/#2024 carry their sessions' dates) are cited, not re-derived. No proprietary payload was fetched, stored or committed - sizes, md5s, public-build parses and arithmetic derivations only.

Nothing in this document is legal advice; no proprietary payload bytes were fetched, stored or committed - only sizes, md5s, container arithmetic from public-source laws and public-build parses, and quotations from public code.
