# motorola Moto_G_5G_2024 (fogo) - `cdsp` family status (12 rows - PRESENT, census-complete; phnum-13 split-PIL compute-DSP image packaged in the modem partition; the b07/b10 gaps are STRUCTURAL at grammar level; 4 of 12 md5s corpus-unique, the rest tie fogo to the blair/cape SM4375-SM6375 cohort)

Analysis date: 2026-11-29 UTC. Analyst: ZC-1 (issue [#1360](https://github.com/adineo-cmd/open-device/issues/1360)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, feat/open-device-site a8da2cb), `upstream-contribution/blob-database/device-inventory.csv`, LineageOS wiki `fogo` page + `lineage_wiki` `fogo.yml` (fetched 2026-11-29), LineageOS/`android_device_motorola_fogo` (`proprietary-files.txt`, `proprietary-firmware.txt`, `BoardConfig.mk`, `lineage.dependencies`; fetched 2026-11-29), LineageOS/`android_device_motorola_sm6375-common` (`BoardConfigCommon.mk` lineage-22.2, `proprietary-files.txt`; fetched 2026-11-29), LineageOS/`android_kernel_motorola_sm6375` (`blair.dtsi` 94,128 B, `drivers/remoteproc/qcom_q6v5_pas.c`, `arch/arm64/configs/vendor/holi-qgki_defconfig`, `arch/arm64/configs/vendor/ext_config/moto-holi-fogo.config`; fetched 2026-11-29), torvalds/linux master `sm6375.dtsi` (fetched 2026-11-29), web searches (GSMArena/DeviceSpecifications/DeviceInfoHW/LineageOS wiki, fetched 2026-11-29), GitHub code searches (2026-11-29). Established in-repo findings cited, not re-derived: docs/devices/motorola/Moto_G9/cdsp.md (#1342 - the 63-device cdsp corpus grammar map and guamp anchor build), #1258 (split-ELF phnum size laws and mdt_loader.c records), #1252 (linux-firmware WHENCE line records + jsn facts), #1240 (jsn byte schema), #1144 (modem-riding family packaging), #946 (db_type mislabel caveat), #2024/#1000 (mislabel precedents). Evidence classes: [F] fact (command output or recorded fetch) / [I] inference (labeled). No device payload fetched or committed.

**Verdict: the `cdsp` family is PRESENT on Moto_G_5G_2024 and the census is COMPLETE - 12 rows, 3,058,107 B, 12 distinct md5s, all `db_path = motorola/fogo/modem/image`, priority P3: 11 `db_type=COMPUTE` rows (the signed split-PIL compute-DSP image: `cdsp.mdt` 7,660 B + 10 payload segments `b00`-`b06`, `b08`, `b09`, `b11`) + 1 `db_type=UNKNOWN` row (`cdspr.jsn` 403 B, the FastRPC resource manifest). The phnum laws (#1258) hold exactly: `b00` = 468 = 52 + 13 x 32, so the image declares e_phnum 13 and the mdt equals b00 + b01 (468 + 7,192 = 7,660). The missing `b07`/`b10` are STRUCTURAL, not a census gap: all 19 corpus devices with `cdsp.b00` = 468 B carry exactly the same 12-name set and none carries `b07` or `b10`, while fogo's own census records `adsp.b07/b10`, `modem.b07/b10`, `venus.b07/b10` and more in the same directory - the census records those indices where they ship. 4 of the 12 md5s are corpus-unique to fogo (`mdt`, `b01`, `b05`, `b08`); the byte-shared segments tie fogo to Moto_G34_5G (fogos), Edge_30_Neo (miami), Moto_G84_5G (bangkk), Moto_G82_5G (rhodep) and a 10-11 device mid-range cohort - consistent with fogo's official LineageOS tree depending on `android_device_motorola_sm6375-common`. No Hexagon ISA proof exists yet (`isa_identified` empty on all 12 rows) - honest negative below.**

## Device identity

| fact | value | source |
|---|---|---|
| model | Motorola Moto G 5G (2024); models XT2415 (US) and XT2417-1 (global) both attested | web search: DeviceSpecifications/DeviceInfoHW/Motorola support pages list XT2415-1, Snapdragon 4 Gen 1, Adreno 619 (fetched 2026-11-29) [F]; LineageOS wiki data `fogo.yml` models cell "[XT2417-1]" (fetched 2026-11-29) [F]; the exact market split of the two model numbers is not reconciled from a primary source here [OPEN] |
| codename | `fogo` | LineageOS wiki + official [LineageOS/android_device_motorola_fogo](https://github.com/LineageOS/android_device_motorola_fogo) (fetched 2026-11-29) [F]; inventory codename cell `fogo` [F]; db_path `motorola/fogo/...` [F]. Inventory codename cell is CORRECT - codename traps are common in this corpus (playbook: rhodep = G82 not Edge 30 Neo = miami) |
| SoC | Qualcomm **SM4375 Snapdragon 4 Gen 1** - platform codename **blair** in Qualcomm/Motorola kernel sources; Adreno 619 GPU | LineageOS wiki soc cell "Qualcomm SM4375 Snapdragon 4 Gen 1" (fetched 2026-11-29) [F]; the device kernel tree names the platform in the DTs: `blair-fogo-evb-overlay.dts` (model = "fogo") and `blair.dtsi` (fetched 2026-11-29) [F]; Adreno 619 per web search (fetched 2026-11-29) [F]. Inventory soc cell "Qualcomm SM4375 Snapdragon 4 Gen 1" is CORRECT - matches matrix and public specs; the playbook's unreliable-cell caveat did not fire here |
| release | released March 21, 2024; ships Android 14 | LineageOS wiki `fogo.yml` release cell "2024-03-21" (fetched 2026-11-29) [F]; Android 14 ship OS per web search (fetched 2026-11-29) [F] |
| official ROM lineage | `fogo_g V1UFNS35H.193-20-17` | LineageOS `android_device_motorola_fogo` proprietary-files.txt header "All unpinned blobs are extracted from fogo_g V1UFNS35H.193-20-17" (fetched 2026-11-29) [F]. Stamps the vendor-tree blobs, not necessarily the census dump [I] |
| build chain | `kernel/motorola/sm6375` + `vendor/holi-qgki_defconfig` + `lineage_moto-holi.config` + `moto-holi-fogo.config` | LineageOS `android_device_motorola_sm6375-common` `BoardConfigCommon.mk` lines 49-50 and `android_device_motorola_fogo` `BoardConfig.mk` line 28 (fetched 2026-11-29) [F]; fogo's `lineage.dependencies` requires `android_device_motorola_sm6375-common` (fetched 2026-11-29) [F] |
| census scope | 364 rows, 9 families, 784,040,172 B total: adsp 44, boot 8, bt 14, cdsp 12, gpu 19, modem 44, other 74, tz 50, wifi 99 | inventory rows/bytes cells [F]; histogram re-verified against the matrix with python3 this session (sums to 364) [F] |
| priority / extract | P3; inventory extract-status cell reads "completes" | device-inventory.csv [F]; contrasts with the "fails" extract cells of the SM6115 Moto generation (#1342/#1348) [F] |

Family histogram check [F]: 44+8+14+12+19+44+74+50+99 = 364 (python3). The cdsp family is **0.39%** of the device census (3,058,107 / 784,040,172 B).

## Census evidence [F]

```
awk -F, '$1=="Moto_G_5G_2024" && $4=="cdsp"{print $6"|"$7"|"$8"|"$13"|"$14}' upstream-contribution/blob-database/coverage-matrix.csv
```

12 rows, one component set: all `db_path = motorola/fogo/modem/image`, all priority P3, all `blob_subfamily` empty, all `sha256_if_listed` empty, all `isa_identified` empty, all `interface_documented = n`. db_type is COMPUTE on the 11 `cdsp.*` rows and UNKNOWN on `cdspr.jsn` (JSON manifest, not an ELF). The COMPUTE label is genuinely accurate for this family - these rows describe the compute-DSP image - unlike the corpus-wide a660_gmu AUDIO mislabels (#946).

| container | rows | bytes | md5 spread |
|---|---|---|---|
| split-PIL firmware (`cdsp.mdt` + 10 `cdsp.bNN`: b00-b06, b08, b09, b11) | 11 | 3,057,704 | 11 distinct md5s |
| fastrpc manifest (`cdspr.jsn`) | 1 | 403 | 1 md5, fleet-wide |
| total | 12 | 3,058,107 | 12 distinct md5s, no internal duplication |

Sum checks [F, python3-verified]: 7,660 (mdt) + 3,050,044 (10 bNN) + 403 (jsn) = 3,058,107; COMPUTE rows alone = 3,057,704.

### Row decomposition (12 rows; `devices` = distinct corpus devices carrying that byte identity, md5 sweep over all 33,917 rows, python3)

| file | bytes | md5 (upstream DB) | devices |
|---|---:|---|---|
| cdspr.jsn | 403 | `f2bd80d5f0b19b5b0d36d28383948149` | 30 |
| cdsp.mdt | 7,660 | `b80cbbde0361776470f3d04b4f3ad018` | 1 (fogo only) |
| cdsp.b00 | 468 | `27f2873d32107368cf9565310b97aed8` | 4 (Edge_30_Neo, Moto_G34_5G, Moto_G84_5G) |
| cdsp.b01 | 7,192 | `668b479c9aa7a2d53785dc0d0fee94c0` | 1 |
| cdsp.b02 | 235,928 | `0c2470bfb124a457d8246fd300bf10bb` | 2 (Moto_G34_5G) |
| cdsp.b03 | 106,620 | `9b52f603782433ecd172ebe6e56d80ff` | 2 (Moto_G34_5G) |
| cdsp.b04 | 1,100 | `1411cc4aae50e6b671e4fa886b8ce6fa` | 10 (Edge_30_Neo, Moto_G34_5G, Realme_9_Pro, Nord_CE3, Moto_G84_5G, Nord_CE2, G_Stylus_5G-2-2022, Realme_10_Pro, Moto_G82_5G) |
| cdsp.b05 | 2,170,428 | `889f449dcc0e4c35c4fdef8b83b87263` | 1 |
| cdsp.b06 | 23,164 | `583269d3a2a0ea4fee5dd194d2ae1c4b` | 2 (Moto_G34_5G) |
| cdsp.b08 | 447,500 | `b739ee31e0f99e687eed8a5422bd20be` | 1 |
| cdsp.b09 | 2,712 | `9e654565133aa8c63084ddba9bdb7cf9` | 3 (Moto_G34_5G, Moto_G84_5G) |
| cdsp.b11 | 54,932 | `5a6394e3e1889607dbb3020d8a88caec` | 11 (the b04 list plus Moto_G_Stylus_5G) |

(the `devices` column lists the siblings besides fogo; corpus context: 63 devices carry a cdsp family, 940 rows total = 880 COMPUTE + 60 UNKNOWN, python3 - matching #1342's sweep)

Largest segment `b05` = 2,170,428 B = **70.97%** of family bytes (71.16% of payload bytes); `b05`+`b08`+`b02` = 2,853,856 B = **93.32%** of family bytes [F sizes and sums; the code/resource-bearing reading is [I] - no disassembly performed].

## Container layout - the #1258 size laws hold exactly

All arithmetic python-verified this session:

- **Law 1 (program-header count):** `cdsp.b00` = 468 = 52 + 13 x 32. A little-endian ELF32 header is 52 B and each program-header entry 32 B; phdr 0 in Qualcomm split-ELF images is the self-referential header-table segment (public anchor and method: #1258's linux-firmware `qcm2290/adsp.mbn` parse, recorded 2026-11-21). So **fogo's CDSP ELF declares e_phnum = 13** [F arithmetic + public anchor].
- **Law 2 (mdt composition):** mdt = b00 + b01 exactly: 468 + 7,192 = 7,660 = `cdsp.mdt`. The mdt retains the header-table phdr plus the hash/metadata segment; the kernel split loader reads the header from the mdt (torvalds/linux `drivers/soc/qcom/mdt_loader.c`, recorded in #1258) [F].
- **Shipped-set law:** the split loader names segment files `b%02d` by program-header index and emits a file only when p_filesz > 0 (mdt_loader.c, recorded in #1258). For e_phnum 13 the name range is b00..b11 = 12 names; the census carries 10, and a strict name match over the whole device returns 0 cdsp rows for `cdsp.b07`/`cdsp.b10` [F]. The two missing names are exactly b07 and b10.
- **Corpus caveat on the bound:** #1258's "shipped set = b00..b(phnum-2)" bound does not generalize to every CDSP grammar - the 564-B-b00 grammar group (below) carries a `b15` beyond its phnum-16 range. The structural reading for fogo therefore rests on the corpus name-set sweep in the next section, not on the bound [I].

## The b07/b10 absence is STRUCTURAL, not a census gap

1. **Grammar sweep [F, python3 over all 940 cdsp rows this session]:** the corpus has five CDSP grammars keyed by `cdsp.b00` size (= e_phnum): 436 B -> 11 devices carrying {mdt, b00-b06, b08, b10} (the SM6115 Trinket generation, guamp's grammar, #1342); 468 B -> 19 devices carrying {mdt, b00-b06, b08, b09, b11} - fogo's grammar; 564 B -> 13 devices plus the `cdsp_dtb.mdt`/`cdsp_dtb.b00-b02` quad; 596 B -> 8 devices; 628 B -> 9 devices. Within the 468-B group **all 19 devices carry the identical name set, and not one carries `cdsp.b07` or `cdsp.b10`**. Filename-exact corpus spans: `cdsp.b07` on 30 devices, `cdsp.b10` on 41, `cdsp.b09` on 49, `cdsp.b11` on 49 - the b07/b10 carriers are all the other grammars (OnePlus 9/11/12/13, Xiaomi 12/13 generations, Edge_30/Edge_30_Fusion/Edge_40_Pro, Moto_G200, FP5/FP6, Nord_4/CE4, Pad_Pro/Pad_2_Pro, Phone_1/2, Poco F5/F6 Pro, Redmi_K60_Pro).
2. **Cross-SoC consistency [F]:** the 19 devices of fogo's grammar span Motorola (fogo, fogos, miami, caprip, devon, hawao, rhode, rhodep, bangkk, milanf, denver) plus FP4, OnePlus 8/8 Pro, Pro_1X and the Realme/Nord line - different platforms sharing one 12-name grammar. The absence of b07/b10 is a property of the build grammar, not of any single device or SoC. SoC attributions beyond fogo are matrix cells and #1342 fetches (inventory cells can be wrong per playbook) [I for the per-device SoC strings; the name sets are [F]].
3. **The census records split segments exhaustively where they ship [F, fogo-specific this session]:** in the very same directory (`motorola/fogo/modem/image`) the census records `adsp.b07`, `adsp.b10`, `modem.b07`, `modem.b10`, `venus.b07`, `venus.b10`, `bdwlan.b07`, `eseservice.b07`, `faceauth_ta.b07`, `goodixfp.b07`, `gpqese.b07`, `tbase.b07` and tz-family `featenabler.b07`/`loadalgota64.b07`/`soter64.b07`/`dxhdcp2.b07`/`hdcpsrm.b07` rows for fogo. The census demonstrably captures b07/b10 segment files on this device where the builds ship them - so what is missing from the cdsp set is what Motorola shipped.
4. **Reading [I, labeled]:** b07 and b10 are file-less (p_filesz 0, BSS-only) program headers in this CDSP build generation, exactly the mechanism #1258 proved for the bengal adsp b11 gap with a public ELF witness. A single mdt ELF parse of any 468-B-b00 build would prove it for cdsp [OPEN].

## Cross-corpus md5-sharing facts [F]

- `cdspr.jsn` `f2bd80d5...` (403 B) is byte-identical across **30 devices in 6 vendor groups** (motorola 17, oneplus 8, realme 2, xiaomi 1, fairphone 1, fxtec 1; sums to 30, python3) - a fleet-wide, vendor-neutral CDSP resource descriptor with the exact split #1342 recorded; the fastrpc bundle grammar (10 split PIL + cdspr.jsn + DSP libs) is public ([qualcomm/fastrpc issue 400](https://github.com/qualcomm/fastrpc/issues/400), cited in #1342; schema notes in #1240).
- `cdsp.mdt` `b80cbbde...`, `cdsp.b01` `668b479c...`, `cdsp.b05` `889f449d...` and `cdsp.b08` `b739ee31...` are **corpus-unique to fogo** - each md5 occurs exactly once in the 33,917-row matrix [F].
- `cdsp.b02`/`b03`/`b06` (`0c2470bf...`/`9b52f603...`/`583269d3...`) are byte-identical across exactly **2 devices each: fogo + Moto_G34_5G (fogos)** - the payload core is shared across the SM4375/SM6375 pair [F].
- `cdsp.b09` `9e654565...` (2,712 B): 3 devices (adds Moto_G84_5G bangkk); `cdsp.b00` `27f2873d...` (468 B): 4 devices (adds Edge_30_Neo miami) [F].
- `cdsp.b04` `1411cc4a...` (1,100 B): **10 devices** (Edge_30_Neo, Moto_G34_5G, Realme_9_Pro, Nord_CE3, Moto_G84_5G, Nord_CE2, G_Stylus_5G-2-2022, Realme_10_Pro, Moto_G82_5G, fogo) - the mid-range blair/cape span [F].
- `cdsp.b11` `5a6394e3...` (54,932 B): **11 devices** (the b04 list plus Moto_G_Stylus_5G denver) - the most-traveled payload segment in the cohort [F].

So 4 corpus-unique md5s + 8 shared; fogo sits at the intersection of the Moto blair generation and the wider phnum-13 grammar fleet.

## Sibling contrast [F]

| device | codename | matrix soc cell | cdsp fingerprint vs fogo |
|---|---|---|---|
| Moto_G34_5G | fogos | Qualcomm SM6375 Snapdragon 695 | closest sibling: same 12-name shape, same sizes on all 12 files; byte-shares b02/b03/b06/b09 (+jsn); mdt/b01/b05/b08 are size-identical (7,660 / 7,192 / 2,170,428 / 447,500) but md5-distinct |
| Edge_30_Neo | miami | Qualcomm SM6375 Snapdragon 695 (matrix cell; sibling SoC strings not independently verified this session) | shares b00/b04/b11 (+jsn) |
| Moto_G84_5G | bangkk | Qualcomm SM6375 Snapdragon 695 | shares b00/b04/b09/b11 (+jsn) |
| Moto_G82_5G | rhodep | Qualcomm SM6375 Snapdragon 695 | shares b04/b11 (+jsn); playbook trap: rhodep = G82, not Edge 30 Neo (miami) |
| G_Stylus_5G-2-2022 | milanf | EMPTY cell (playbook-known hygiene defect) | shares b04/b11 (+jsn) |
| Moto_G_Stylus_5G | denver | EMPTY cell | shares b11 (+jsn) only; its b04 is 1,028 B and b06 23,232 B - off-cohort sizes |
| Realme_9_Pro / Realme_10_Pro | oscar / luigi | Qualcomm SM6375 Snapdragon 695 | share b04/b11 (+jsn) with fogo; with each other they are full byte-twins - all 12 name+size+md5 tuples identical (python3-verified this session) |
| Nord_CE3 / Nord_CE2 | larry / oscaro | SM6375 cells; Nord_CE3's cell carries a stray leading byte before "Qualcomm" (hygiene flag for the lead) | share b04/b11 (+jsn) |

- The **fogo/fogos pair is the sharp one**: 4 same-size but different-md5 segments (mdt, b01, b05, b08) alongside 4 byte-identical segments (b02, b03, b06, b09) across two different SoCs (SM4375 vs SM6375) - per-build CDSP payloads on a common size skeleton [I, the same reading #1342 recorded for capri vs guamp]. Platform-level corroboration [F for the fact]: fogo's official LineageOS tree depends on `android_device_motorola_sm6375-common`, and its kernel source is the shared `kernel/motorola/sm6375` tree that builds both blair (SM4375) and cape (SM6375) DTs - Motorola/LineageOS pair the two platforms in one common stack [I for the causal read of the md5 overlap].
- **#1342 tie-in [F, re-sweep this session]:** caprip/pro1x, which #1342 classed as the "Android 11-era grammar" (mdt 7,660, b09+b11, no b10), are members of this same 468-B/phnum-13 group. Relative to guamp's 436-B/phnum-12 grammar ({b00-b06, b08, b10}), fogo's grammar swaps the lone b10 tail segment for the b09+b11 pair [F corpus].

## Interface and platform facts

- **Packaging [F]:** all 12 cdsp rows sit in `motorola/fogo/modem/image`, which hosts 307 of the device's 364 rows (84.34%, python3; the rest: bluetooth/image 13, radio 19, vendor/firmware 15, vendor/etc/wifi 2, vendor/gpu/kbc 2, vendor/lib/rfsa/adsp 6; 307+13+19+2+15+2+6 = 364). The LineageOS fogo tree extracts firmware as partition images - `proprietary-firmware.txt` lists exactly 17 entries including `NON-HLOS.bin:modem.img;AB` and `dspso.bin:dsp.img;AB` (fetched 2026-11-29) - so the cdsp files physically ship inside the modem partition image, the established corpus packaging pattern for modem-riding families (#1144) [I for the pattern reading; the extraction facts are [F]].
- **Boot flow, device kernel tree [F, fetched 2026-11-29 from LineageOS/android_kernel_motorola_sm6375]:** the blair SoC dtsi (`arch/arm64/boot/dts/vendor/qcom/blair.dtsi`) instantiates the full CDSP subsystem: reserved memory `pil_cdsp_mem: cdsp@88700000`, reg 0x88700000 + 0x1e00000 (**31,457,280 B**) (lines 314-317); the `qcom,smp2p-cdsp` edge with master-kernel/slave-kernel endpoints (lines 2159-2180); the `glink_cdsp: cdsp` glink edge carrying `qcom,cdsp_qrtr`, `qcom,cdsp_glink_ssr` and the cdsprm rpmsg child (compatible "qcom,msm-cdsprm-rpmsg", glink channel "cdsprmglink-apps-dsp", sub-node `qcom,msm-cdsp-rm`) (lines 2297-2329); the `qcom,msm-cdsp-loader` node (compatible "qcom,cdsp-loader", `qcom,proc-img-to-load = "cdsp"`) (lines 2448-2451); **seven** `cdsprpc-smd` glink channels for the fastrpc user PDs (lines 2468-2516); and the remoteproc node `pil_turing: qcom,turing@b000000` (compatible "qcom,pil-tz-generic", reg 0xb000000 + 0x100000) with `qcom,pas-id = <18>`, `qcom,smem-id = <601>`, `qcom,sysmon-id = <7>`, `qcom,ssctl-instance-id = <0x17>`, **`qcom,firmware-name = "cdsp"`**, `memory-region = <&pil_cdsp_mem>`, wdog interrupt GIC SPI 265, and interrupt sources commented "Inputs from turing" - turing being the blair CDSP core codename (lines ~2891-2934). The fogo board overlays (`blair-fogo-evb-overlay.dts`, model = "fogo", plus `blair-fogo-common-overlay.dtsi`) are board-level (fps/display/touch/sensors/camera/charger) and ride on this SoC dtsi.
- **The kernel's PAS resource table [F]:** `drivers/remoteproc/qcom_q6v5_pas.c` `cdsp_resource_init` declares `.firmware_name = "cdsp.mdt"`, `.pas_id = 18`, `.crash_reason_smem = 601` - the kernel loader requests the census filename `cdsp.mdt` by exact name, tying the census rows to the boot flow.
- **Config and drivers [F, code search + fetch 2026-11-29]:** `arch/arm64/configs/vendor/holi-qgki_defconfig` (the fogo build's base config per `BoardConfigCommon.mk`) sets `CONFIG_MSM_CDSP_LOADER=y` and `CONFIG_QCOM_CDSP_RM=y`; the tree ships `drivers/soc/qcom/qdsp6v2/cdsp-loader.c` (cdsp_boot sysfs store), `drivers/soc/qcom/cdsprm.c` (SYSMON_CDSP_FEATURE_L3_RX / COMPUTE_PRIO_TX), `drivers/thermal/qcom/msm_isense_cdsp.c` (CONFIG_QTI_LIMITS_ISENSE_CDSP) and `drivers/char/fastcvpd.c` (FastCV command queues mapped into CDSP). The fogo-specific fragment `vendor/ext_config/moto-holi-fogo.config` adds no cdsp/DSP/remoteproc/fastrpc lines (fetched 2026-11-29, grep = 0 matches) [F negative].
- **Mainline [F negative + sibling]:** SM4375/blair is not mainlined - `sm4375 repo:torvalds/linux` returns 0 hits (2026-11-29). The nearest mainline sibling `sm6375.dtsi` (fetched 2026-11-29) defines `remoteproc_cdsp: remoteproc@b300000` with compatible **"qcom,sm6375-cdsp-pas"**, glink edge label "cdsp" (remote-pid 5, IPCC_CLIENT_CDSP) and `pil_cdsp_mem` - the same subsystem shape one SoC generation over [I for the kinship reading].
- **linux-firmware [F, cited from #1252's recorded 2026-11-21 WHENCE pass]:** WHENCE ships `cdsp.mbn` + `cdspr.jsn` for qcm6490 (line 7450), qcs615 (7482), qrb4210 (7492, version string "CDSP.VT.2.4.1-00269-KAMORTA-1"), sdm845 (7505), sm8250 (7521), sc8280xp and x1e80100 - and nothing for blair/sm4375/sm6375 phones. Device CDSP firmware ships from the vendor image, exactly as fogo's census shows.
- **Userspace [F hits, sibling-context]:** community sibling trees list `vendor/bin/cdsprpcd` under a "# CDSP" header (samw662/device_motorola_rhodep proprietary-files.txt) and in fogos vendor.mk (Moto-Liber/vendor_motorola_fogos) - code search hits 2026-11-29; the official LineageOS fogo and sm6375-common `proprietary-files.txt` list no cdsp-named userspace blob (grep 2026-11-29) [F negative]. Whether fogo's stock vendor carries `cdsprpcd` is [OPEN] - likely [I], unverified.

## ISA proof

- `isa_identified` is **empty for all 12 rows** [F] - honestly un-RE'd per the upstream DB convention. No payload was fetched (facts-not-blobs), so this doc contains no ISA-level proof of Hexagon content for fogo's cdsp.
- Hexagon attribution [I, labeled]: the cDSP on the blair/SM4375 platform is a Hexagon compute processor; the corpus grammar ties fogo's payload core (`b05`, 2,170,428 B) to the same file family linux-firmware co-ships as `cdsp.mbn` for sibling platforms (KAMORTA-class version string on the qrb4210 IoT sibling, #1252). Which Hexagon version fogo's payload targets is unproven here. [OPEN]

## Honest negatives

- No ISA proof, no container internals: the mdt hash-table contents, segment virtual addresses, signing metadata and CDSP app/service layout are [OPEN] until a payload pass runs.
- b07/b10-as-file-less-headers is an inference from the uniform grammar sweep [I]; one mdt ELF parse of any 468-B-b00 build would prove it.
- The census does not record which ROM build fogo's dump came from; the 4 corpus-unique md5s and the fogo/fogos same-size/different-md5 split show CDSP payloads are build-sensitive, so version attribution of fogo's md5s is [OPEN].
- Mainline has no SM4375/blair support (0 code-search hits, 2026-11-29); interface facts stand at vendor-DT level [F], kernel-driver level [F] and mainline-sibling level (sm6375.dtsi) [F], not device-mainline level.
- fogo's userspace fastrpc consumer (`cdsprpcd`) is not attested in the official LineageOS trees; community sibling trees carry it [I]. [OPEN]
- The XT2415 (US) / XT2417 (global) model split is attested from two secondary sources but not reconciled from a primary Motorola source. [OPEN]
- Data-hygiene flags for the lead: Nord_CE3's matrix soc cell carries a stray leading byte before "Qualcomm"; the milanf and denver soc cells are EMPTY; fogo's inventory extract-status cell reads "completes" while the same-generation Moto cells read "fails" (worth a spot check).

## What would upgrade this finding

1. Payload pass on a fogo modem image (NON-HLOS.bin): parse `cdsp.mdt` (expect e_phnum 13; confirm phdrs 7 and 10 carry p_filesz 0), enumerate segment vaddrs and version strings (KAMORTA-class?), and cross-gen against fogos - size-identical, md5-distinct on exactly mdt/b01/b05/b08.
2. Fetch a fogo DTB from a stock boot/dtbo image and confirm the `pil_turing` / `qcom,msm-cdsp-loader` nodes as-built - turns the kernel-tree [F] into running-device [F].
3. Corpus pass: extend #1342's CDSP generation map with the 19 members of the 468-B/phnum-13 grammar and per-dump ROM-build attribution.

## RULE 0 record (2026-11-29)

Queries in the SEARCH and DELTA comments on this issue. GitHub code search (adineo-cmd/* excluded): `"cdsp" fogo motorola` -> 68 hits, all device trees / vendor.mk packaging / wordlist false positives; `cdsp repo:LineageOS/android_kernel_motorola_sm6375` -> 183 driver-source hits; `remoteproc_cdsp OR "cdsp-pas" repo:LineageOS/android_kernel_motorola_sm6375` -> 1 (upstream qcs404.dtsi); `fogo dts repo:LineageOS/android_kernel_motorola_sm6375` -> 14 blair-fogo DT hits; `"CONFIG_MSM_CDSP_LOADER=y" OR "CONFIG_QCOM_CDSP_RM=y" repo:LineageOS/android_kernel_motorola_sm6375` -> 1 (holi-qgki_defconfig); `sm4375 repo:torvalds/linux` -> 0. Web (2026-11-29): identity queries and the fogo cdsp RE query (see SEARCH comment) -> no device-specific documentation anywhere; generic Hexagon tooling only. Fetched: LineageOS wiki fogo page + fogo.yml, LineageOS/android_device_motorola_fogo (4 files), LineageOS/android_device_motorola_sm6375-common (BoardConfigCommon.mk, proprietary-files.txt), LineageOS/android_kernel_motorola_sm6375 (blair.dtsi, qcom_q6v5_pas.c, holi-qgki_defconfig, moto-holi-fogo.config), torvalds/linux sm6375.dtsi. Nobody documents Moto_G_5G_2024 cdsp - the deliverable is new.

Not legal advice; no proprietary payload accessed or committed - all facts are metadata plus public documentation.
