# motorola Moto_G9_Power (cebu) - `adsp` family status (39 rows - PRESENT, census-complete; bengal-generation split-PIL audio-DSP image packaged in the modem partition; the missing `adsp.b11` is STRUCTURAL; 21 of 39 md5s corpus-unique, every shared md5 also carried by the guamp anchor build)

Analysis date: 2026-11-29 UTC. Analyst: ZC-1 (issue [#1348](https://github.com/adineo-cmd/open-device/issues/1348)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, feat/open-device-site 27273d0), `upstream-contribution/blob-database/device-inventory.csv`, torvalds/linux master `arch/arm64/boot/dts/qcom/sm6115.dtsi` (fetched 2026-11-29), LineageOS wiki `cebu` hub page (fetched 2026-11-29), GSMArena Moto G9 Power page via web search (fetched 2026-11-29), LineageOS `android_device_motorola_cebu` `proprietary-files.txt` (fetched 2026-11-29), moto-sm6115 `device_motorola_sm4250-common` `Android.mk` (lineage-18.1, fetched 2026-11-29), GitHub code searches (2026-11-29), web searches (2026-11-29). Established in-repo findings cited, not re-derived: docs/devices/motorola/Moto_G10/adsp.md (#1258 - the bengal structural-b11 proof and size laws), docs/devices/motorola/Moto_G9/cdsp.md (#1342 - the guamp anchor-build finding), #1240 (servreg jsn trio byte schema), #1252/#1258 (linux-firmware WHENCE line records), #1144 (modem-riding family packaging), #946 (db_type mislabel caveat). Evidence classes: [F] fact (command output or recorded fetch) / [I] inference (labeled). No device payload fetched or committed.

**Verdict: the `adsp` family is PRESENT on Moto_G9_Power and the census is COMPLETE - 39 rows, 15,271,171 B, 39 distinct md5s, all db_type=MODEM, all at `motorola/cebu/modem/image`, priority P3.** The family is the signed split-PIL audio-DSP (ADSP) firmware image in Qualcomm's split-ELF convention under the plain **`adsp`** name: `adsp.mdt` 9,580 B + 35 payload segments `adsp.b00`-`adsp.b35` with exactly one gap, `b11` (15,260,228 B together) + the 3-file servreg manifest trio (`adspr.jsn`, `adsps.jsn`, `adspua.jsn`, 1,363 B). The b11 gap is **structural, not a census gap** - the size laws (#1258, established on the same bengal Moto cohort) give e_phnum = 37 for this build (b00 = 1,236 = 52 + 37 x 32), the shipped-set law {b00..b35} minus {b11} matches the census file-for-file, and 35 non-bengal corpus devices DO census `adsp.b11` while the whole bengal Moto cohort skips exactly it. 21 of the 39 md5s are corpus-unique to cebu; all 18 shared md5s are also carried by Moto_G9 (guamp), including the entire 5 MB audio payload core `b24` (shared by exactly the guam-cebu pair). No Hexagon ISA proof exists yet (`isa_identified` empty on all 39 rows) - honest negative below.

## Device identity

| fact | value | source |
|---|---|---|
| model | Motorola Moto G9 Power (XT2091); same hardware sold as Lenovo K12 Pro | LineageOS wiki `cebu` hub, variant names "moto g9 power" and "K12 Pro" (fetched 2026-11-29) [F]; GSMArena model XT2091 (2026-11-29) [F] |
| codename | `cebu` | `device-inventory.csv` build_codename cell [F]; db_path `motorola/cebu/...` [F]; official LineageOS device tree `android_device_motorola_cebu` (fetched 2026-11-29) [F]. Inventory codename cell is CORRECT |
| SoC | Qualcomm **SM6115 Snapdragon 662** (4G platform, Adreno 610) | GSMArena "Snapdragon 662" (fetched 2026-11-29) [F]; SM6115 attribution for cebu recorded as a fetch in #1252 (cited by #1342, 2026-11-28) [F]; corpus-internal corroboration: cebu sits in the SM6115-attested WLAN-blob group recorded in #1342 [I]. **Inventory `soc` and `soc_source` cells are EMPTY - correction for the lead** (same data-hygiene defect as guamp, flagged in #1342) |
| release | announced November 2020, released December 2020; ships Android 10 | GSMArena (fetched 2026-11-29) [F]; inventory `released_year` cell EMPTY (data hygiene) [F] |
| stock build | `cebu_retail RZCS31.Q2-57-12-14` | LineageOS `android_device_motorola_cebu` proprietary-files.txt header "All unpinned blobs below are extracted from cebu_retail RZCS31.Q2-57-12-14" (fetched 2026-11-29) [F]. This stamps the vendor-tree blobs, not necessarily the census dump [I] |
| census scope | 222 rows, 9 families, 524,628,698 B total: adsp 39, boot 9, bt 11, cdsp 11, gpu 14, modem 43, other 50, tz 5, wifi 40 | `device-inventory.csv` blob_rows_devices_sql=222, total_bytes_devices_sql=524,628,698 [F]; histogram and total re-verified against the matrix with python3 this session (sums to 222 / 524,628,698) [F] |
| priority / extract | P3; `extract_status_22.2` = "fails"; `count_csv_total` = 30 | `device-inventory.csv` [F]. The count_csv_total=30 cell has no obvious mapping to any census count (39 adsp rows, 222 device rows) - accounting-drift flag for the lead, mirroring #1258's capri flag [F] |

## Census evidence [F]

```
awk -F, '$1=="Moto_G9_Power" && $4=="adsp"{print $6"|"$7"|"$8"|"$13"|"$14}' upstream-contribution/blob-database/coverage-matrix.csv
```

39 rows, one component set: all `db_path = motorola/cebu/modem/image`, all `db_type = MODEM`, all priority P3, all `blob_subfamily` empty, all `sha256_if_listed` empty, all `isa_identified` empty, all `interface_documented = n`. db_type=MODEM is genuinely accurate here - the whole image ships inside the modem partition (packaging section below) - unlike the corpus-wide a660 mislabels (#946).

| container | rows | bytes | md5 spread |
|---|---|---|---|
| split-PIL firmware (`adsp.mdt` + 35 `adsp.bNN`, b00-b35 minus b11) | 36 | 15,269,808 | 36 distinct md5s |
| servreg manifest trio (`adspr.jsn`, `adsps.jsn`, `adspua.jsn`) | 3 | 1,363 | 3 distinct md5s, fleet-wide |
| total | 39 | 15,271,171 | 39 distinct md5s, no internal duplication |

Sum checks [F, python3-verified this session]: 9,580 (mdt) + 15,260,228 (35 bNN) + 1,363 (403+405+555 jsn) = 15,271,171. The family is 2.91% of the device's 524,628,698 B census.

### Row decomposition (39 rows; `devices` = distinct corpus devices carrying that byte identity, md5 sweep over all 33,917 rows, python3)

| file | bytes | md5 (upstream DB) | devices |
|---|---:|---|---|
| adsp.mdt | 9,580 | `de94d93d8bbb38ebcebba855d9f8e5bf` | 1 (cebu only) |
| adsp.b00 | 1,236 | `b04cfdbaccf5879f2764d7cdc53494be` | 1 |
| adsp.b01 | 8,344 | `167a2e7cf5af1d4b32a28a24ec2e10f1` | 1 |
| adsp.b02 | 85,396 | `90a62d4a3e9d5e75fd910d26a271c574` | 1 |
| adsp.b03 | 387,072 | `9b4e8e62962433f31079e3a052c721c9` | 1 |
| adsp.b04 | 1,796,220 | `ae5a75d19219adcea062e066fe6dcfb3` | 1 |
| adsp.b05 | 1,696,284 | `315f9cd8629409d5f8e93e6c9dfd7028` | 1 |
| adsp.b06 | 2,912 | `66fa92e1087e1207a92e82d1769548b3` | 1 |
| adsp.b07 | 17,036 | `886b893c812c6df5203063eddb1b956d` | 5 (Moto_G10, Defy_2021, Moto_G9, Moto_G9_Power, Moto_G_Power) |
| adsp.b08 | 28,492 | `a497fff0e798535892938e4bd434ec6f` | 4 (Defy_2021, Moto_G9, Moto_G9_Power, Moto_G_Power) |
| adsp.b09 | 4,828 | `4933b344e1dd23c2f89318b56d1e460c` | 4 (same four) |
| adsp.b10 | 260 | `cc6ffc6dcad8fed15a940a05ad6ed683` | 5 (adds Pro_1X) |
| adsp.b12 | 62,080 | `4c760e868091db73a564dd6798c268bc` | 1 |
| adsp.b13 | 72,936 | `bed580c7253ecb93e265b61af6e4e5d5` | 1 |
| adsp.b14 | 368,640 | `b95804f7ac735e7bc6ace7cf89989322` | 1 |
| adsp.b15 | 1,436,004 | `3ef8a4906a22541d1fc8ae310fe54ae6` | 1 |
| adsp.b16 | 28,676 | `58253864f813b9b807c51ddf586579f7` | 1 |
| adsp.b17 | 11,771 | `cd5437663d720d325105c667faf96210` | 8 (Defy_2021, Moto_G10, Moto_G30, Moto_G9, Moto_G9_Power, Moto_G_Power, Phone_1, Pro_1X) |
| adsp.b18 | 7,008 | `35c11334a6ffd806fe04c581db4e5a12` | 11 (10 bengal Moto devices + Phone_1) |
| adsp.b19 | 732 | `4454a80f07dae16c85a1f34bbcf0ceb3` | 1 |
| adsp.b20 | 7,608 | `5efd599353fbe91bdbfc749d1b384840` | 1 |
| adsp.b21 | 28,444 | `802150585a0ffbd01aa1808eec2e9848` | 1 |
| adsp.b22 | 279,540 | `397359cbacba05fd39aad614a513d67b` | 1 |
| adsp.b23 | 286,720 | `401b81c14d7110f87b2d8435cb2b3cda` | 1 |
| adsp.b24 | 5,005,916 | `2f0c7cbba73310facc44e2dc74d6c620` | 2 (Moto_G9, Moto_G9_Power only) |
| adsp.b25 | 1,417,396 | `3a14823c316f08ce020d2b5f2b6ae01d` | 1 |
| adsp.b26 | 2,456 | `eab5352f00228d3cc48bf9f1d3db204b` | 2 (Moto_G9, Moto_G9_Power only) |
| adsp.b27 | 297,800 | `8650ece474bb5d8e847e9bee92df4eac` | 2 (Moto_G9, Moto_G9_Power only) |
| adsp.b28 | 2,912 | `a7827f2532121e91d3bdaace231e7b4e` | 2 (Moto_G9, Moto_G9_Power only) |
| adsp.b29 | 96,064 | `95e71fb06ca1ad6399c20fca4ef9cf16` | 4 (Defy_2021, Moto_G9, Moto_G9_Power, Moto_G_Power) |
| adsp.b30 | 283,156 | `e8b67963846fc90076b9ff37d257d412` | 9 (Defy_2021, Moto_G30, Moto_G32, Moto_G42, Moto_G52, Moto_G9, Moto_G9_Power, Moto_G_Power, Pro_1X) |
| adsp.b31 | 659 | `0117b62aa15a96d48dd21191c08c63e9` | 6 (Defy_2021, Moto_G30, Moto_G9, Moto_G9_Power, Moto_G_Power, Pro_1X) |
| adsp.b32 | 17,982 | `53ad9f63a25c91727a07e481ca6df5d4` | 2 (Moto_G9, Moto_G9_Power only) |
| adsp.b33 | 91,644 | `c688130ddc33f79a73aa0cc5ad082376` | 2 (Moto_G9, Moto_G9_Power only) |
| adsp.b34 | 1,425,848 | `2de70f47c2125ee301c8df06c0285419` | 1 |
| adsp.b35 | 156 | `b11c17dc067905cf460ebf7bd0ee1481` | 1 |
| adspr.jsn | 403 | `40d6edf129dec063ca3fe6cb6837488f` | 30 |
| adsps.jsn | 405 | `c7253d84bff46e4cf5cb0585e9a851c5` | 24 |
| adspua.jsn | 555 | `d0bd5030a03f631c9af5060a5645d02e` | 30 |

21 of the 39 md5s are corpus-unique to cebu (mdt, b00-b06, b12-b16, b19-b23, b25, b34, b35); the other 18 are shared. Corpus context [F, python3]: 73 corpus devices carry an `adsp` family (3,281 rows total); 35 devices carry an `adsp.b11` row (35 rows) - none of them bengal.

## Container layout - the #1258 bengal size laws hold exactly

All arithmetic python-verified this session:

- **Law 1 (program-header count):** `adsp.b00` = 1,236 = 52 + 37 x 32. A little-endian ELF32 header is 52 B and each program-header entry 32 B; program header 0 in Qualcomm split-ELF images is the self-referential header-table segment (public anchor: linux-firmware `qcom/qcm2290/adsp.mbn` phdr 0 = 1,012 B = 52 + 30 x 32, matching its parsed e_phnum 30 - #1258, fetched and ELF-parsed 2026-11-21). So **cebu's ADSP ELF has e_phnum = 37** [F arithmetic + public anchor].
- **Law 2 (mdt composition):** mdt = b00 + b01 exactly: 1,236 + 8,344 = 9,580 = `adsp.mdt`. The mdt retains phdr 0 (header table) plus the hash/metadata segment (phdr 1); the kernel loader reads the header from phdrs[0].p_filesz and the hash table from the mdt (torvalds/linux `drivers/soc/qcom/mdt_loader.c` lines 183-210, recorded fetch in #1258) [F].
- **Shipped-set law:** the split loader names segments `b%02d` by program-header index and emits a file only when p_filesz > 0 (mdt_loader.c lines 84, 413-423, recorded in #1258); the expected shipped set is {b00..b(phnum-2)} = b00..b35 minus any file-data-less PT_LOAD. **The census set {b00-b10, b12-b35} (35 files) matches b00..b35 minus b11 exactly, file for file** [F].
- **Boot-time request set [I]:** phdr 0 rides in the mdt and phdr 1 is the hash segment, so the kernel would fetch only `adsp.b02`-`adsp.b35` minus b11 = 33 files at boot; b00/b01 exist on the filesystem because Motorola's packaging tool dumps every segment (established reading of #1258 for capri).
- The 5 MB `adsp.b24` is the largest segment at 32.78% of family bytes; the five biggest segments (b24 32.78%, b04 11.76%, b15 9.40%, b25 9.28%, b30 1.85%) sum to 9,938,692 B = 65.08% of family bytes [F sizes and sums; the code/resource-bearing reading is [I] - no disassembly performed].

## The b11 absence is STRUCTURAL, not a census gap

Established in #1258 on the same bengal Moto cohort and re-confirmed for cebu this session:

1. **Public generational witness [F]:** the SM4250-generation public ADSP build `qcom/qcm2290/adsp.mbn` (linux-firmware, WHENCE line 7433, md5 and ELF parse recorded 2026-11-21 in #1258) declares program header 11 as a PT_LOAD with p_filesz 0 / p_memsz 15,520 (BSS-only). A filesz-0 PT_LOAD produces no `.bNN` file under the split convention. [I] the cebu build follows the same generational layout (its own mdt bytes are not in the corpus).
2. **Corpus sweep [F, re-run this session]:** the bengal Moto cohort skips exactly b11 on every device while spanning different phdr counts - b00 1,108 -> e_phnum 33 (Moto_G10, Moto_E7_Plus), 1,140 -> 34 (Moto_G32, Moto_G42, Moto_G52), 1,172 -> 35 (Moto_G30), 1,236 -> 37 (Moto_G9, **Moto_G9_Power**, Moto_G_Power, Defy_2021); row counts 35/36/37/39 = (phnum-2) segments + mdt + 3 jsn, matching the census on all ten devices (python3 model check, this session).
3. **Contrast cohort [F, re-run this session]:** 35 corpus devices carry an `adsp.b11` row (35 rows, filename-exact), none of them bengal; counting the `adsp2.b11` naming variant as well, 37 non-bengal devices census b11 (#1258's contrast list: OnePlus 7-13 generations, Xiaomi Mi 12/13 generations, Edge_30/Edge_40_Pro, FP5/FP6, Phone_1/2, Poco_F5 family, Moto_G200 SM8350, Nord_4/CE4, Pad_Pro/Pad_2_Pro, Redmi_K60_Pro, Mi_A3). Inside Moto the split is clean: G200 (SM8350) has b11; all ten bengal devices lack it.
4. **Size anchors [F]:** `adsp.b09` (4,828 B) and `adsp.b10` (260 B) keep identical sizes across capri, guam and the public QCM2290 build (phdr 9 = 4,828, phdr 10 = 260 per #1258's parse) while all three byte identities differ - the phdr-index mapping is pinned across the generation.

Conclusion: the 39-row census is the complete shipped file set; there is no missing b11 to find.

## Cross-corpus md5-sharing facts [F]

- **Every shared md5 is also carried by Moto_G9 (guamp)** - verified programmatically over all 18 shared md5s this session. The two devices of the same SM6115 generation share 15 payload segments plus the jsn trio.
- **The audio payload core `adsp.b24` (5,005,916 B) is byte-identical between exactly guamp and cebu** - no other corpus device carries these bytes. The same guamp+cebu-only pair holds for b26 (2,456 B), b27 (297,800 B), b28 (2,912 B), b32 (17,982 B) and b33 (91,644 B) [F]; a shared build lineage between the two devices is the natural reading [I].
- Small-segment fleet sharing: b18 (7,008 B) spans 11 devices (the ten bengal Moto devices + Phone_1), b17 (11,771 B) spans 8, b30 (283,156 B) spans 9, b31 (659 B) spans 6, b07 (17,036 B) spans 5, b10 (260 B) spans 5, b08/b09/b29 span 4 each - the generic bengal-generation segment set (#1258 recorded the same spans).
- **The servreg trio is fleet-wide and SoC-agnostic:** adspr.jsn/adspua.jsn md5s appear on 30 corpus devices each, adsps.jsn on 24. Per #1240's byte-verified schema (cited in #1258): sr_version 1.1.1, sr_domain {soc "msm", domain "adsp", qmi_instance_id 74}, subdomains adspr = root_pd, adsps = sensor_pd, adspua = audio_pd (with the avs/audio service declared); the md5s are byte-identical to the public linux-firmware `qcom/qcm2290/{adspr,adsps,adspua}.jsn` (WHENCE lines 7435-7437, recorded fetch 2026-11-21) [F, cited].
- The corpus-wide db_type caveat: `adsp` rows are labeled MODEM on every bengal Moto device because the image ships in the modem partition - accurate here, unlike the a660_gmu AUDIO mislabels (#946).

## The guamp anchor contrast [F, python3-verified]

Moto_G9 (guamp, SM6115 - the anchor build of the Trinket fleet per #1342) has the identical 39-row `adsp` grammar: mdt 9,580 + b00-b35 minus b11 + the jsn trio. File-by-file vs cebu:

| class | files | detail |
|---|---|---|
| byte-identical (same md5) | 15 + 3 | b07, b08, b09, b10, b17, b18, b24, b26, b27, b28, b29, b30, b31, b32, b33 + all 3 jsn |
| same size, different bytes | 14 + 1 | b00, b01, b02, b03, b05, b06, b12, b13, b14, b16, b19, b21, b25, b35, and the mdt |
| different size | 6 | b04 -32 B (1,796,220 vs 1,796,252), b15 -33,184 B (1,436,004 vs 1,469,188), b20 +232 B (7,608 vs 7,376), b22 +17,272 B (279,540 vs 262,268), b23 +16,384 B (286,720 vs 270,336), b34 -16,240 B (1,425,848 vs 1,442,088) |

Totals: guamp 15,286,739 B vs cebu 15,271,171 B - cebu is 15,568 B smaller, and the six size deltas sum to exactly -15,568 (the fourteen same-size segments contribute zero) [F, python3]. Same structural skeleton, per-build payload bytes on 15 segments, and a 5 MB payload core shared only by these two - the per-build-payloads-on-a-common-size-skeleton pattern recorded in #1342/#1258 [I]. Neither device's exact ROM-build provenance is recorded by the census, so the direction of the build derivation (which of guamp/cebu the shared core descends from) is [OPEN].

Naming note [F + I]: cebu's family uses the plain `adsp.*` names while capri's uses `adsp2.*`; #1258 established the adsp/adsp2 choice is a per-build packaging choice, not a SoC property (Moto_G30 on the same SM6115 uses plain `adsp.*`).

## Interface and packaging facts

- **Mainline ADSP node [F, fresh fetch 2026-11-29]:** torvalds/linux master `arch/arm64/boot/dts/qcom/sm6115.dtsi` declares `remoteproc_adsp: remoteproc@a400000` with compatible **"qcom,sm6115-adsp-pas"**, memory-region `pil_adsp_mem`, power domains SM6115_VDD_LPI_CX/MX, and the `adsp_smp2p_in/out` smp2p pair; `pil_adsp_mem: memory@53800000` with size 0x2800000 = 41,943,040 B (40 MiB, no-map); the adsp glink edge is labeled **"lpass"** (remote-pid 2); under it sit the APR audio services (apr_audio_svc with q6core/q6afe/q6asm/q6adm, protection-domain strings **"avs/audio"** and **"msm/adsp/audio_pd"**) and a fastrpc node labeled "adsp" with compute context banks 3-7. There is no ADSP HVX node (the `cdsp-hvx-thermal` zone is CDSP-only). `qcom_q6v5_pas.c` registers "qcom,sm6115-adsp-pas" (lines 2045-2047, recorded fetch 2026-11-21 in #1258). The 40 MiB carve-out fits the image (15,271,171 B = 15.27 decimal MB = 14.56 MiB) with ample headroom [I]. (Line numbers in sm6115.dtsi drift as master moves; node facts are from the 2026-11-29 fetch.)
- **Split-ELF load chain [F, cited from #1258]:** torvalds/linux `drivers/soc/qcom/mdt_loader.c` (lines 84, 55-64, 183-210, 413-423) implements the mdt + b%02d split-PIL request scheme the census file grammar records 1:1.
- **Motorola's own public trees document the audio load chain [F, cited from #1258]:** `qcom/bengal-audio-overlay.dtsi` (MotorolaMobilityLLC/kernel-devicetree, android-11-release-rrb) wires `&adsp_loader` with `adsp-fw-names`/`adsp-fw-bit-values`, and the downstream loader `dsp/adsp-loader.c` (MotorolaMobilityLLC/kernel-msm-5.4-techpack-audio, GPL-2.0, subsystem_get_with_fwname at line 188) boots the audio ADSP with a DT-selected firmware name - on capri's public overlay the name is "adsp2". Cebu's own audio overlay DT is not publicly indexed (code searches `"cebu-audio" adsp` -> 0 hits, `cebu bengal-audio-overlay adsp-fw-names` -> 0 hits, 2026-11-29); given cebu ships plain `adsp.*` names, its selected fw-name reads as "adsp" [I, unconfirmed].
- **RFS packaging [F, fetched 2026-11-29]:** moto-sm6115 `device_motorola_sm4250-common` `Android.mk` (lineage-18.1) filters on `bathena, borneo, capri, caprip, cebu, guam, guamna, guamp` - cebu is in the device list - and creates the `$(TARGET_OUT_VENDOR)/rfs/msm/adsp/` symlink farm (readwrite -> /mnt/vendor/persist/rfs/msm/adsp, readonly/firmware -> /vendor/firmware_mnt) alongside the cdsp/mpss/slpi farms. ADSP is a wired-in subsystem of the whole common-tree family.
- **Packaging location [F]:** the LineageOS cebu manifest packages **no adsp files at all** - the only adsp-related vendor entry is `vendor/etc/acdbdata/adsp_avs_config.acdb` (audio calibration), plus the aw882xx smart-amp speaker firmware (`vendor/firmware/aw882xx_mono.bin`, `aw882xx_spk_reg.bin`) which is I2C-amp DSP code, not the Q6 ADSP image. The adsp image ships in the modem partition and is extracted from there (db_path 1:1); a booted device exposes it via the firmware_mnt mount of the modem partition [I]. The census is therefore the only completeness witness for this family - and it is complete. DSP firmware riding in the modem image is the established corpus packaging pattern (#1144's modem-riding families; #1258 for capri).
- Device-level DT node [OPEN, honest negative]: no public source DT for cebu instantiates the adsp remoteproc node (the Moto vendor DTs for this generation are not indexed in source form; same device-DT negative as guamp in #1342). Interface facts stand at platform-DT level [F] + kernel-driver level [F, cited] + device-DT level [negative].

## ISA proof

- `isa_identified` is **empty for all 39 rows** [F] - honestly un-RE'd per the upstream DB convention. No payload was fetched (facts-not-blobs), so this doc contains no ISA-level proof of Hexagon content for cebu's adsp.
- Hexagon attribution [I, labeled]: the ADSP on the SM6115 platform is a Hexagon QDSP6 audio processor; the executable-format fact is proven corpus-adjacent on the public QCM2290 build (e_machine 164, EM_QUALCOMM_DSP6, parsed in #1258). Which Hexagon revision cebu's payload targets is unproven here. [OPEN]
- By size alone the likely code/resource-bearing segments are adsp.b24 (32.78% of family bytes), b04 (11.76%), b15 (9.40%) and b25 (9.28%) [I - no disassembly performed].

## Honest negatives ([OPEN])

- No payload of this device was fetched or analyzed (metadata-only; the 36 device-signed files exist in the corpus as hashes only). No linux-firmware binary was fetched this session; the QCM2290 facts are cited from #1258's recorded 2026-11-21 parse.
- The cebu phdr-level facts (e_phnum 37; phdr 11 BSS-only) are derived from the two size laws plus the public generational witness - not from cebu's own mdt bytes. A program-header dump of the real `adsp.mdt` remains the direct proof and is [OPEN].
- No Hexagon ISA proof: no segment was disassembled; the Hexagon attribution is platform-level [I].
- The census does not record which ROM build cebu's dump came from; the LOS manifest's `cebu_retail RZCS31.Q2-57-12-14` stamps the vendor tree, not the census dump. Version attribution of cebu's 21 unique md5s is [OPEN].
- Cebu's audio-DT `adsp-fw-name` string is not publicly indexed; the plain-`adsp` naming read is [I].
- The direction of the guamp-cebu shared-core build lineage (which build descends from which, and from which ROM release) is [OPEN].
- Whether guamna (the eighth sm4250-common device, no census rows of its own) carries an adsp family is [OPEN] and out of scope here.

## What would upgrade this finding

1. Extract the stock modem partition (fastboot image or OTA payload), byte-verify all 39 census md5s, and dump the ELF program headers of `adsp.mdt` (9,580 B): expect e_phnum 37, phdr 11 with p_filesz 0 / p_memsz ~15,520, phdr 1 as the hash segment - converts the structural-b11 [I] into a direct [F].
2. Disassemble adsp.b24/b04/b15 with a public Hexagon toolchain (Ghidra Hexagon module or a Capstone fork) and record the ISA revision - fills `isa_identified`.
3. Segment-wise diff of the guamp and cebu payloads (same grammar, six size deltas, 15 shared segments) with per-dump ROM-build attribution to build the bengal ADSP generation map.
4. Locate cebu's audio overlay in MotorolaMobilityLLC's public trees to pin the `adsp-fw-name` string device-level.

## RULE 0 record (2026-11-28/29)

- CLAIM posted 2026-11-28T18:37:34Z as the first comment (confirmed first by re-read; no other agent claimed).
- SEARCH (Gate -1) posted 2026-11-29; NO-PRIOR-ART (Gate 0) posted 2026-11-29 and corrected the same day after re-running the `cebu "adsp.mdt"` code search (initial posting under-recorded its 47 case-insensitive substring-noise hits as 0 - the correction is recorded in the comment itself). Work started only after both gates.
- All census numbers are awk/python3 outputs on `coverage-matrix.csv` at feat/open-device-site 27273d0, this session; every sum re-verified with python3 before writing. Web and GitHub fetches dated 2026-11-29 (LineageOS wiki cebu, GSMArena, sm6115.dtsi, android_device_motorola_cebu proprietary-files.txt, device_motorola_sm4250-common Android.mk, code searches); cited recorded fetches: #1240 (jsn schema), #1252/#1258 (WHENCE lines 7433/7435-7437), #1258 (QCM2290 ELF parse, mdt_loader/adsp-loader line records), #1342 (guamp anchor-build finding).

Nothing in this document is legal advice; no proprietary payload bytes were fetched, stored or committed - only sizes, md5s, counts, public-source quotations and arithmetic derivations.
