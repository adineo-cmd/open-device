# motorola Moto_G_Power (borneo) - `adsp` family status (39 rows - PRESENT, census-complete; SM6115/bengal split-PIL audio-DSP image under the plain `adsp` name; the missing `adsp.b11` is STRUCTURAL, not a census gap; 26 of 39 md5s corpus-unique, the shared 13 tie borneo to the SM6115 phnum-37 quartet and the fleet-wide servreg manifests)

Analysis date: 2026-11-28 UTC. Analyst: ZC-1 (issue [#1366](https://github.com/adineo-cmd/open-device/issues/1366)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, feat/open-device-site 9485893), `upstream-contribution/blob-database/device-inventory.csv`, LineageOS wiki `borneo` page (fetched 2026-11-28), LineageOS/`android_device_motorola_borneo` (`proprietary-files.txt`, `proprietary-firmware.txt`, `lineage.dependencies`, `BoardConfig.mk` lineage-22.2; fetched 2026-11-28), LineageOS/`android_kernel_motorola_sm6225` lineage-22.2 (`bengal-audio-overlay.dtsi`, `bengal-borneo-audio-overlay.dtsi`, `bengal-borneo-common-overlay.dtsi`, `bengal-borneo-evb-overlay.dts`, `techpack/audio/dsp/adsp-loader.c`; fetched 2026-11-28), LineageOS/`android_device_motorola_sm6225-common` lineage-22.2 `proprietary-files.txt` (fetched 2026-11-28), torvalds/linux master `arch/arm64/boot/dts/qcom/sm6115.dtsi` (83,985 B, fetched 2026-11-28), linux-firmware WHENCE (542,574 B) + `qcom/qcm2290/adsp.mbn` + `qcom/qcm2290/{adspr,adsps,adspua}.jsn` (git.kernel.org, fetched 2026-11-28; the .mbn parsed with stdlib python3 -I for ELF header fields only), web searches (2026-11-28), GitHub code searches (2026-11-28). Established in-repo findings cited, not re-derived: #1258 (Moto_G10 `adsp` - the bengal split-ELF phnum/mdt size laws, the public QCM2290 BSS-11 witness, the adsp2 loader chain and the b11 structural argument; Moto_G_Power is one of the ten devices of its model check), #1240 (jsn byte schema), #1342 (SM6115 corpus grammar map), #1360 (structural-gap method and the 436-B cdsp grammar), #1144 (modem-riding family packaging), #1120 (scuba = SM6115 platform codename), #946 (db_type mislabel caveat), #2024/#1000 (fpctzapp/egtzappf mislabels). Evidence classes: [F] fact (command output or recorded fetch) / [I] inference (labeled). No device payload was fetched or committed.

**Verdict: the `adsp` family is PRESENT on Moto_G_Power and the census is COMPLETE - 39 rows, 15,408,511 B, 39 distinct md5s, all `db_path = motorola/borneo/modem/image`, all `db_type = MODEM`, priority P3: the signed split-PIL audio-DSP (ADSP) image in Qualcomm's split-ELF convention (`adsp.mdt` 9,580 B + 35 payload segments `adsp.b00`-`adsp.b35` totalling 15,397,568 B) + the 3-file servreg manifest trio (`adspr.jsn` 403 B, `adsps.jsn` 405 B, `adspua.jsn` 555 B = 1,363 B). The #1258 size laws hold exactly: `adsp.b00` = 1,236 = 52 + 37 x 32, so the ELF declares e_phnum 37, and mdt = b00 + b01 = 1,236 + 8,344 = 9,580. The one name missing from b00-b35, `adsp.b11`, is STRUCTURAL, not a census gap: the public bengal build `qcom/qcm2290/adsp.mbn` (re-fetched and re-parsed this session) declares program header 11 as a file-data-less (BSS-only) PT_LOAD, the expected shipped set {b00..b35} minus {b11} matches the census file-for-file (python3), borneo's own census records b07/b10/b11 files in six other families of the same directory (including `modem.b11` 622,592 B), and all four SM6115 phnum-37 Moto devices (borneo, bathena, guamp, cebu) carry the identical 39-row shape. 26 of the 39 md5s are corpus-unique to borneo; the 13 shared ones are the fleet-wide servreg manifests (byte-identical to the public linux-firmware qcm2290 files) and 10 small payload segments tying borneo to its SM6115 cohort. No Hexagon ISA proof exists yet (`isa_identified` empty on all 39 rows) - honest negative below.**

## Device identity

| fact | value | source |
|---|---|---|
| model | Motorola Moto G Power (2021); supported models XT2117-1, XT2117-2, XT2117-3, XT2117-4 | LineageOS wiki borneo page reads "Motorola moto g power 2021 (borneo)" (fetched 2026-11-28) [F]; the per-variant market split of the four model numbers is not reconciled from a Motorola primary source [OPEN] |
| codename | `borneo` | LineageOS wiki + official [LineageOS/android_device_motorola_borneo](https://github.com/LineageOS/android_device_motorola_borneo) (fetched 2026-11-28) [F]; inventory codename cell `borneo` and db_path `motorola/borneo/...` agree [F]. Codename trap checked: one web search summary loosely tied "borneo" to the Moto G50 5G; the official wiki page names it the moto g power 2021 with XT2117 models - wiki + official tree are authoritative [F] |
| SoC | Qualcomm **SM6115 Snapdragon 662**; Adreno 610 | LineageOS wiki soc cell "Qualcomm SM6115 Snapdragon 662", GPU cell Adreno 610 (fetched 2026-11-28) [F]. **The inventory SoC cell is CORRECT** - the playbook's unreliable-cell caveat did not fire here. Census-internal corroborations: the modem dump carries a 5-file `scuba_ipa_fws` set (#1120: scuba = SM6115 platform codename) [F]; the device ships sensor config `bengal_power_0.json` and its board DTs are the `bengal-borneo-*` overlays of the `android_kernel_motorola_sm6225` tree - the bengal (SM6115/SM4250) + khaje (SM6225) DT family [F] |
| DSP | Hexagon QDSP6 (e_machine 164 in the public bengal sibling build); the specific Hexagon revision of borneo's payload is unproven here | fresh `qcm2290/adsp.mbn` parse (below) [F]; payload revision [OPEN] |
| release | January 2021 | LineageOS wiki release cell (fetched 2026-11-28) [F] |
| stock build | `borneo_retail RZBS31.Q2-143-27-25` | LineageOS `android_device_motorola_borneo` proprietary-files.txt header "All unpinned blobs below are extracted from borneo_retail RZBS31.Q2-143-27-25" (fetched 2026-11-28) [F]. R-prefixed Motorola line = Android 11 era, matching capri's RRB31 pattern (#1258) [I]. Stamps the vendor-tree blobs, not necessarily the census dump [I] |
| official ROM lineage | LineageOS official device; device tree depends on `android_device_motorola_sm6225-common`; kernel 4.19 | `lineage.dependencies` lists only `android_device_motorola_sm6225-common`; `BoardConfig.mk` lines 6-7 "Inherit from sm6225-common" (fetched 2026-11-28) [F]; wiki kernel cell "4.19" (fetched 2026-11-28) [F] |
| census scope | 222 rows, 9 families, 560,367,829 B total: adsp 39, boot 9, bt 11, cdsp 11, gpu 23, modem 43, other 41, tz 5, wifi 40 | inventory rows/bytes cells [F]; histogram re-verified against the matrix with python3 this session (sums to 222) [F]; db_path spread: modem/image 177 (79.73%), bluetooth/image 17, radio 20, vendor/firmware 8 [F, python3] |
| priority / extract | P3 on all 39 adsp rows; inventory extract-status cell "completes" | coverage-matrix.csv / device-inventory.csv [F]; contrasts with the "fails" extract cells of sibling SM6115 Moto devices (#1258/#1342) [F] |

Family histogram check [F]: 39+9+11+11+23+43+41+5+40 = 222 (python3). The adsp family is **2.75%** of the device census (15,408,511 / 560,367,829 B).

## Census evidence [F]

```
awk -F, '$1=="Moto_G_Power" && $4=="adsp"{print $6"|"$7"|"$8"|"$13"|"$14}' upstream-contribution/blob-database/coverage-matrix.csv
```

39 rows, one component set: all `db_path = motorola/borneo/modem/image`, all priority P3, all `blob_subfamily` empty, all `sha256_if_listed` empty, all `isa_identified` empty, all `interface_documented = n`, all `db_type = MODEM`. db_type=MODEM is genuinely accurate here - unlike the corpus-wide a660_gmu AUDIO mislabels (#946) - because the whole image ships inside the modem partition (packaging below).

| container | rows | bytes | md5 spread |
|---|---|---|---|
| split-PIL firmware (`adsp.mdt` + 35 `adsp.bNN`, b00-b35 minus b11) | 36 | 15,407,148 | 36 distinct md5s |
| servreg manifest trio (`adspr.jsn`, `adsps.jsn`, `adspua.jsn`) | 3 | 1,363 | 3 md5s, fleet-wide |
| total | 39 | 15,408,511 | 39 distinct md5s, no internal duplication |

Sum checks [F, python3-verified]: 9,580 (mdt) + 15,397,568 (35 bNN) + 1,363 (3 jsn: 403+405+555) = 15,408,511.

### Row decomposition (39 rows; `devices` = distinct corpus devices carrying that byte identity, md5 sweep over all 33,917 rows, python3)

| file | bytes | md5 (upstream DB) | devices |
|---|---:|---|---|
| adsp.mdt | 9,580 | `cab862985e092d8a9ab6beb8b1a95be7` | 1 (borneo only) |
| adsp.b00 | 1,236 | `7a9afd60aa3da5ba57b55ef13c647b5e` | 1 |
| adsp.b01 | 8,344 | `0ba19b4d011fc50c08feeaff71248944` | 1 |
| adsp.b02 | 85,396 | `cbdaefbeb1c73455c28a29fe4acbfd42` | 1 |
| adsp.b03 | 387,072 | `c7a73e08224614fde9487c1598d58b53` | 1 |
| adsp.b04 | 1,796,220 | `61d67d36d4c057b129a3abd74e46633e` | 1 |
| adsp.b05 | 1,696,276 | `f6f936a09e1d945b72f26da6f5d4ff30` | 1 |
| adsp.b06 | 2,912 | `8fb71ffc2387880ac628a8d89df30e71` | 2 (Moto_G9) |
| adsp.b07 | 17,036 | `886b893c812c6df5203063eddb1b956d` | 5 (Moto_G10, Defy_2021, Moto_G9, Moto_G9_Power) |
| adsp.b08 | 28,492 | `a497fff0e798535892938e4bd434ec6f` | 4 (Defy_2021, Moto_G9, Moto_G9_Power) |
| adsp.b09 | 4,828 | `4933b344e1dd23c2f89318b56d1e460c` | 4 (Defy_2021, Moto_G9, Moto_G9_Power) |
| adsp.b10 | 260 | `cc6ffc6dcad8fed15a940a05ad6ed683` | 5 (Defy_2021, Moto_G9, Moto_G9_Power, Pro_1X) |
| adsp.b12 | 62,080 | `8e7058913b723c7e4b5ceef4a0d400bf` | 1 |
| adsp.b13 | 72,936 | `40bcdda2743f1b3977ed30645b1cbfe3` | 1 |
| adsp.b14 | 368,640 | `85b574e610cdb5a7096b864810593172` | 1 |
| adsp.b15 | 1,537,188 | `3c9c990bb7a4cf726325814462d10e8b` | 1 |
| adsp.b16 | 28,676 | `f8f312389ac725e556597b4a36a00224` | 1 |
| adsp.b17 | 11,771 | `cd5437663d720d325105c667faf96210` | 8 (Defy_2021, Moto_G10, Moto_G30, Moto_G9, Moto_G9_Power, Phone_1, Pro_1X) |
| adsp.b18 | 7,008 | `35c11334a6ffd806fe04c581db4e5a12` | 11 (Defy_2021, Moto_G10, Moto_G30, Moto_G32, Moto_G42, Moto_G52, Moto_G9, Moto_G9_Power, Phone_1, Pro_1X) |
| adsp.b19 | 732 | `07d2c8a1b60432272a2a69836b3a3cff` | 1 |
| adsp.b20 | 7,544 | `79f23542ba84a346103f121093afb935` | 1 |
| adsp.b21 | 28,444 | `3aee97ef05d684136f040a128ab07885` | 1 |
| adsp.b22 | 264,468 | `79a64a0e5de919957bbc76021c53ff8f` | 1 |
| adsp.b23 | 200,704 | `8e1b3900bfdf8432d97a0a8b9f0fafce` | 1 |
| adsp.b24 | 5,042,780 | `bb54c841ffec2454b1fce35845be8320` | 1 |
| adsp.b25 | 1,423,716 | `2f9ef96a122b44694a5ea0ee04e67519` | 1 |
| adsp.b26 | 2,500 | `1363baac914896b3ece3b271b6f7c416` | 1 |
| adsp.b27 | 298,400 | `0d67b6c098c2d3d4681f6ef400ffa095` | 1 |
| adsp.b28 | 2,960 | `d202de7bd514950490c57bf850dddd3c` | 1 |
| adsp.b29 | 96,064 | `95e71fb06ca1ad6399c20fca4ef9cf16` | 4 (Defy_2021, Moto_G9, Moto_G9_Power) |
| adsp.b30 | 283,156 | `e8b67963846fc90076b9ff37d257d412` | 9 (Defy_2021, Moto_G30, Moto_G32, Moto_G42, Moto_G52, Moto_G9, Moto_G9_Power, Pro_1X) |
| adsp.b31 | 659 | `0117b62aa15a96d48dd21191c08c63e9` | 6 (Defy_2021, Moto_G30, Moto_G9, Moto_G9_Power, Pro_1X) |
| adsp.b32 | 17,982 | `d18b4afa8ae5bbc9d56edb2551c294f6` | 1 |
| adsp.b33 | 91,644 | `c61418be15aa7b3ca84060f8652cfb7d` | 1 |
| adsp.b34 | 1,519,256 | `57c4c35642199231536610b5501e4264` | 1 |
| adsp.b35 | 188 | `febedddfacebf28d36d514fcab09e5ba` | 1 |
| adspr.jsn | 403 | `40d6edf129dec063ca3fe6cb6837488f` | 30 |
| adsps.jsn | 405 | `c7253d84bff46e4cf5cb0585e9a851c5` | 24 |
| adspua.jsn | 555 | `d0bd5030a03f631c9af5060a5645d02e` | 30 |

For the shared b30/b31 bytes the sibling copies ride at different segment indices (b30 bytes = `adsp.b28` on Moto_G30 and `adsp.b29` on Moto_G32/G42/G52; b31 bytes = `adsp.b29` on Moto_G30 and `adsp.b30` on Pro_1X) - identical payload at different program-header indices across the phnum variants [F].

Largest segment `b24` = 5,042,780 B = **32.73%** of family bytes; the >1.4 MB secondaries are b04 (1,796,220 B, 11.66%), b05 (1,696,276 B, 11.01%), b15 (1,537,188 B, 9.98%) and b34 (1,519,256 B, 9.86%); the five together = 11,591,720 B = **75.23%**; the 12 segments of at least 100,000 B hold 14,817,876 B = **96.17%** of family bytes [F sizes and sums; the code/resource-bearing reading is [I] - no disassembly performed]. Smallest shipped segment `adsp.b35` = 188 B; the mdt is 0.06% of family bytes.

## Container layout - the #1258 size laws hold exactly

All arithmetic python-verified this session:

- **Law 1 (program-header count):** `adsp.b00` = 1,236 = 52 + 37 x 32. A little-endian ELF32 header is 52 B and each program-header entry 32 B; phdr 0 in Qualcomm split-ELF images is the self-referential header-table segment (public anchor and method: #1258's linux-firmware `qcm2290/adsp.mbn` parse). So **borneo's ADSP ELF declares e_phnum = 37** [F arithmetic + public anchor].
- **Law 2 (mdt composition):** mdt = b00 + b01 exactly: 1,236 + 8,344 = 9,580 = `adsp.mdt`. The mdt retains the header-table phdr plus the hash/metadata segment; the kernel split loader reads the header from the mdt (torvalds/linux `drivers/soc/qcom/mdt_loader.c`, recorded in #1258) [F].
- **Shipped-set law:** the split loader names segment files `b%02d` by program-header index and requests them only for PT_LOAD headers with `p_filesz > 0` (mdt_loader.c, recorded in #1258). For e_phnum 37 the name range is b00..b35 - the last phdr (36) is the trailing BSS with p_filesz 0, per the public witness pattern below - and phdr 11 is the file-less BSS-only PT_LOAD. Expected shipped set = {b00..b35} minus {b11} = 35 files. A python3 set comparison against the census matches **exactly, file for file** - no missing names, no extras [F].
- **Boot-time request set [I]:** applying the loader rules, the kernel at boot would fetch only `adsp.b02`-`adsp.b35` minus b11 (33 files) - phdr 0's content rides in the mdt and phdr 1 is the hash segment; b00/b01 exist on the device filesystem because Motorola's packaging tool dumps every segment, but are not fetched at boot. #1258's capri framing applied to borneo's phnum.

## The adsp.b11 absence is STRUCTURAL, not a census gap

1. **Public generational witness [F, re-fetched and re-parsed this session]:** linux-firmware `qcom/qcm2290/adsp.mbn` (WHENCE line 7433; version string "ADSP.VT.5.4.1.c4-00013-KAMORTA-1" line 7434; fetched 2026-11-28, md5 `4bd1f8342a7e5071295abf86b319dc28`, 12,826,756 B) parses as ELF32 LE, e_type 2 (EXEC), **e_machine 164 (Hexagon QDSP6)**, e_entry 0x91a00000, e_flags 0x66, e_phnum 30: phdr 0 = 1,012 B header-table self-reference (type 0), phdr 1 = 7,856 B hash/metadata (type 0), 28 file-backed PT_LOADs, **phdr 11 = PT_LOAD p_filesz 0, p_memsz 15,520 (BSS-only)**, and phdr 29 (last) = PT_LOAD p_filesz 0, p_memsz 3,575,808 (a second, huge trailing BSS). A filesz-0 PT_LOAD produces no `.bNN` file under the split convention (mdt_loader.c requests only when p_filesz > 0). Size anchors hold across the generation: the QCM2290 phdr 9 = 4,828 B and phdr 10 = 260 B match borneo's shipped `adsp.b09` (4,828 B) and `adsp.b10` (260 B) sizes [F]. [I] the borneo bengal build follows the same generational layout - its own mdt bytes are not in the corpus.
2. **Corpus sweep [F]:** the four SM6115 phnum-37 Moto devices - borneo (Moto_G_Power), bathena (Defy_2021), guamp (Moto_G9), cebu (Moto_G9_Power) - all carry exactly 39 rows under plain `adsp.*` names with mdt 9,580 / b00 1,236 / b01 8,344 (re-verified this session for row count, name prefix and shell sizes; #1258's python model check verifies their segment sets file-for-file), and none carries b11. The other bengal grammar groups skip exactly b11 too while spanning different phnum maxima: capri/guam (SM4250) b00 1,108 -> phnum 33; Moto_G32/G42/G52 (SM6225) b00 1,140 -> phnum 34; Moto_G30 (SM6115) b00 1,172 -> phnum 35. #1258's model check covers all ten bengal Moto devices, with Moto_G_Power among them.
3. **borneo-local completeness witness [F]:** in the very same `motorola/borneo/modem/image` directory the census records b07 files in six other families (`modem.b07` 4,108 B, `bdwlan.b07` 26,328 B, `venus.b07` 24 B, `tbase.b07` 52 B, `fpctzapp.b07` 109,421 B, `egtzappf.b07` 36,437 B), b10 files in three (`modem.b10` 1,655,592 B, `cdsp.b10` 58,900 B, `venus.b10` 56,016 B) and exactly one b11 - `modem.b11` 622,592 B. The census demonstrably captures segment indices 7, 10 and 11 on this device where the builds ship them - so what is missing from the adsp set is what Motorola shipped.
4. **Contrast cohort [F]:** 37 corpus devices DO census `adsp.b11`/`adsp2.b11` (re-swept this session - the OnePlus 7-13 generations, Mi 12/13 generations, Edge_30/Edge_40_Pro, FP5/FP6, Phone_1/2, Moto_G200 (SM8350), Nord_4/CE4, Pad_Pro/Pad_2_Pro, Redmi_K60_Pro, Mi_A3 and others). Inside Motorola the split is clean: the bengal cohort lacks b11, the non-bengal high-tier devices carry it.

Conclusion: the 39-row census is the complete shipped file set; there is no missing `adsp.b11` to find. This mirrors and extends the b11-skip proof recorded for Moto_G10 in #1258.

## Cross-corpus md5-sharing facts [F]

- **26 of 39 md5s are corpus-unique to borneo:** mdt, b00, b01, b02, b03, b04, b05, b12, b13, b14, b15, b16, b19, b20, b21, b22, b23, b24, b25, b26, b27, b28, b32, b33, b34, b35 - each occurs exactly once in the 33,917-row matrix [F sweep].
- **The servreg trio is fleet-wide and SoC-agnostic:** `adspr.jsn`/`adspua.jsn` (403/555 B) appear on 30 corpus devices each, `adsps.jsn` (405 B) on 24 - and the trio is byte-identical to the PUBLIC linux-firmware files `qcom/qcm2290/{adspr,adsps,adspua}.jsn` (direct download + md5sum this session: `40d6edf1...`, `c7253d84...`, `d0bd5030...` match borneo's census md5s exactly). #1240's byte schema applies: sr_version 1.1.1, sr_domain {soc "msm", domain "adsp", qmi_instance_id 74}, subdomains adspr = root_pd, adsps = sensor_pd, adspua = audio_pd (with the avs/audio service).
- **SM6115 quartet shares:** borneo is byte-identical with bathena on 9 payload segments (b07-b10, b17, b18, b29-b31), with guamp on 10 (b06-b10, b17, b18, b29-b31) and with cebu on 9 (b07-b10, b17, b18, b29-b31); the trio adds the manifests to each pair. Everything else is either size-equal but md5-distinct (15 files vs bathena: mdt, b00-b03, b05, b06, b12, b13, b14, b16, b19, b26, b32, b33; 13 files vs guamp; 15 files vs cebu) or size-different - per-build ADSP payloads on a common size skeleton, the same reading #1342 recorded for capri vs guamp [I].
- **Family totals differ per build despite the identical shape:** borneo 15,408,511 B > bathena 15,372,671 B > guamp 15,286,739 B > cebu 15,271,171 B - borneo's build is the largest of the four [F].
- **Naming sweep [F]:** 59 corpus devices carry plain `adsp.*` rows, only 6 carry `adsp2.*` (Moto_E7_Plus, Moto_G10, Nord_4, Poco_F5, Phone_1, Pro_1X), and Phone_1/Pro_1X carry both - the adsp/adsp2 choice is a per-build packaging/loader decision, not a SoC property (#1258's Pro_1X observation). borneo is a plain-name device.
- **Family corpus-wide [F, python3]:** 73 devices carry an adsp family, 3,281 rows total.

## Sibling contrast [F]

| device | codename | matrix soc cell | shape vs borneo (39 rows, phnum 37, plain `adsp.*`) |
|---|---|---|---|
| Defy_2021 | bathena | Qualcomm SM6115 Snapdragon 662 | identical shape and shell sizes; 9 byte-identical segments + trio; 15 size-equal md5-distinct files; total 15,372,671 B |
| Moto_G9 | guamp | EMPTY cell (hygiene flag) | identical shape; 10 byte-identical segments (adds b06) + trio; 13 size-equal md5-distinct; total 15,286,739 B |
| Moto_G9_Power | cebu | EMPTY cell (hygiene flag) | identical shape; 9 byte-identical segments + trio; 15 size-equal md5-distinct; total 15,271,171 B |
| Moto_G30 | caprip | Qualcomm SM6115 Snapdragon 662 | one phnum lower: 37 rows, b00 1,172 -> phnum 35, mdt 9,420; shares b17/b18 + trio; its b28/b29 carry borneo's b30/b31 bytes |
| Moto_G32 / G42 / G52 | devon / hawao / rhode | SM6225 cells | 36 rows, b00 1,140 -> phnum 34, mdt 9,340; share b18 + trio; their b29 carries borneo's b30 bytes |
| Moto_G10 | capri | Qualcomm SM4250 Snapdragon 460 | adsp2-named: 35 rows, b00 1,108 -> phnum 33, mdt 9,260 (#1258's anchor device); shares b07/b17/b18 + trio under the adsp2 names |
| Moto_E7_Plus | guam | (SM4250, capri's twin per #1258) | adsp2-named, 35 rows; jsn trio only |
| Pro_1X | pro1x | (SM6115 fxtec per #1258) | carries BOTH `adsp.*` and `adsp2.*` sets (66 adsp rows); shares b10/b17/b18/b30/b31 + trio |
| Phone_1 | Spacewar | (SM7325 Nothing per #1258) | adsp2-named; shares b17/b18 bytes only - the furthest-travelling small segments |

SoC attributions beyond borneo are matrix/inventory cells and #1258/#1342 fetches (inventory cells can be wrong per playbook) [I]; the name sets, sizes and md5 spans are [F].

Family-internal context [F]: borneo's census carries the sibling DSP families in the same directory - `cdsp` 11 rows matching #1360's 436-B SM6115 Trinket grammar ({mdt, b00-b06, b08, b10} + `cdspr.jsn`; cdsp.b00 = 436 B here), and `modem` 43 rows (modem.mdt + 27 modem.bNN b00-b13/b15-b20/b23-b29 with gaps b14/b21/b22, modem.img, fsg.img, modemr.jsn, modemuw.jsn, the ipa_fws 6-file set and a 5-file scuba_ipa_fws set without mdt; scuba_ipa_fws.b01 is md5-distinct from ipa_fws.b01 while b00/b02/b03/b04 are byte-identical). The modem manifest pair modemr/modemuw mirrors the public qcm2290 modem pair (WHENCE lines 7440-7441) [F]. The gpu family's fpctzapp/egtzappf rows (9+9 of the 23 gpu rows) are the fingerprint TZ apps mislabelled gpu (#2024/#1000) [F cite].

## Interface and platform facts

- **Packaging [F]:** all 39 adsp rows sit in `motorola/borneo/modem/image`, which hosts 177 of the device's 222 rows (79.73%, python3; the rest: bluetooth/image 17, radio 20, vendor/firmware 8). The LineageOS borneo tree extracts firmware as partition images - `proprietary-firmware.txt` lists exactly 17 entries including `NON-HLOS.bin:modem.img;AB` and `dspso.bin:dsp.img;AB` (fetched 2026-11-28) - and `proprietary-files.txt` packages NO adsp-named vendor file at all: the only adsp-related vendor entry is `vendor/etc/acdbdata/adsp_avs_config.acdb` (audio calibration), the same shape capri showed (#1258). The image rides in a partition, not the vendor tree; the corpus db_path locates it in the modem partition image - the established packaging pattern for modem-riding families (#1144) [I for the pattern reading; extraction facts are [F]]. What `dsp.img` (dspso.bin) carries is not visible to the corpus [OPEN].
- **Device-kernel interface [F, fetched 2026-11-28 from LineageOS/android_kernel_motorola_sm6225 lineage-22.2]:** `bengal-borneo-evb-overlay.dts` (model = "borneo") includes `bengal-borneo-common-overlay.dtsi`, which includes `bengal-audio-overlay.dtsi` and the borneo-specific `bengal-borneo-audio-overlay.dtsi`. The shared audio overlay declares, lines 338-342: `&adsp_loader { nvmem-cells = <&adsp_variant>; nvmem-cell-names = "adsp_variant"; adsp-fw-names = "adsp2"; adsp-fw-bit-values = <0x1>; };`. The borneo-specific audio overlay (4,254 B) is board-level only (aw882xx smart-speaker-amp GPIOs, wsa881x disabled) and contains zero adsp-loader overrides (grep = 0 hits) [F negative].
- **Loader code [F]:** `techpack/audio/dsp/adsp-loader.c` (same tree) reads `adsp-fw-names` + `adsp-fw-bit-values` and selects the name whose bit value equals the nvmem `adsp_variant` index; when no name is selected (`priv->adsp_fw_name` NULL - nvmem value not matching, cell absent, or property missing) the load work function calls `subsystem_get("adsp")` (dev_dbg "Load default ADSP"); otherwise `subsystem_get_with_fwname("adsp", priv->adsp_fw_name)`.
- **Naming reading [I]:** borneo ships only `adsp.*` files, so its build resolves through the loader's default-name path to firmware name **"adsp"** - PIL then requests `adsp.mdt` + `adsp.bNN`, tying the census filenames to the boot flow. The shared overlay's "adsp2" override engages only when the nvmem variant bit 0x1 matches, and borneo's shipped set contains no adsp2.* files. Whether production borneo DTs differ from the LineageOS snapshot or the fuse value simply differs is not verifiable from here [OPEN].
- **Userspace [F, fetched 2026-11-28]:** the shared platform manifest `android_device_motorola_sm6225-common` `proprietary-files.txt` (header: extracted from devon_g T2SNS33.73-22-3-15) carries an "# ADSP" section - `vendor/bin/adsprpcd`, `vendor/etc/init/vendor.qti.adsprpc-service.rc`, `vendor/lib64/libadsp_default_listener.so`, `vendor/lib64/libadsprpc.so` - and an "# ADSP modules" section of 14 `vendor/lib/rfsa/adsp/*.so` DSP-side modules (aptX, dspCV, fastcv, camera_nn and friends): the FastRPC stack that consumes the adspr/adspua servreg manifests and loads user PDs onto the aDSP ships in borneo's vendor partition via the common tree.
- **Mainline [F]:** torvalds/linux master `sm6115.dtsi` (83,985 B, fetched 2026-11-28) declares the full ADSP subsystem: reserved memory `pil_adsp_mem: memory@53800000`, reg 0x53800000 + 0x2800000 = 41,943,040 B (40 MiB) (lines 492-494); the `adsp_smp2p_out`/`adsp_smp2p_in` master-kernel/slave-kernel smp2p edge (lines 548-553); the remoteproc node `remoteproc_adsp: remoteproc@a400000` with compatible **"qcom,sm6115-adsp-pas"**, wdog interrupt GIC_SPI 282, smp2p interrupts 0-3, clocks xo, power-domains LPI_CX/MX, memory-region `pil_adsp_mem` (lines 2772-2795); the glink edge label "lpass" (remote-pid 2) carrying the APR node (compatible "qcom,apr-v2", channel "apr_audio_svc", domain APR_DOMAIN_ADSP, service@3 q6core) (lines 2797-2810); and the fastrpc node on channel "fastrpcglink-apps-dsp" labeled "adsp" with compute-cb 3-7 (lines 2875-2911). The driver registers `qcom,sm6115-adsp-pas` in `drivers/remoteproc/qcom_q6v5_pas.c` (lines 2045-2047, recorded in #1258) - the kernel loader requests `adsp.mdt` by exact name. `sm4250.dtsi` merely includes `sm6115.dtsi` and overrides CPU compatibles (#1258). The 40 MiB carve-out fits the 14.69 MiB family with ample headroom [I].
- **linux-firmware [F, fresh pass 2026-11-28]:** WHENCE (542,574 B) ships `qcom/qcm2290/adsp.mbn` (line 7433, version "ADSP.VT.5.4.1.c4-00013-KAMORTA-1" line 7434) plus the adspr/adsps/adspua.jsn trio (lines 7435-7437) for the bengal IoT sibling, and `qcom/qcm2290/modem.mbn` with modemr/modemuw.jsn (lines 7438-7441) - and grep "sm6115" over WHENCE returns 0 hits: SM6115 phone ADSP firmware ships from the vendor/modem partition, exactly as borneo's census shows. borneo's jsn trio md5s byte-match the public qcm2290 files [F].

## ISA proof

- `isa_identified` is **empty for all 39 rows** [F] - honestly un-RE'd per the upstream DB convention. No payload was fetched (facts-not-blobs), so this doc contains no ISA-level proof of Hexagon content for borneo's adsp.
- Hexagon attribution [I, labeled]: the executable format of the bengal-generation ADSP is Hexagon QDSP6 (public sibling build e_machine 164, fresh parse above); the aDSP on SM6115 runs QuRT-class Hexagon firmware. Which Hexagon revision borneo's payload targets is unproven here [OPEN]. By size alone the likely code/resource-bearing segments are b24 (32.73%), b04 (11.66%), b05 (11.01%), b15 (9.98%) and b34 (9.86%) - together 75.23% of family bytes [I - no disassembly performed].

## Honest negatives ([OPEN])

- No payload of this device was fetched or analyzed (metadata-only; the 36 device-signed split files exist in the corpus as hashes only). The only binaries touched were the public linux-firmware qcm2290 files, and for `adsp.mbn` only the ELF header table.
- borneo's phdr-level facts (e_phnum 37; phdr 11 BSS-only; trailing BSS phdr 36) are derived from the two exact size laws plus the public generational witness - not from borneo's own mdt bytes. A program-header dump of the real `adsp.mdt` remains the direct proof and is [OPEN].
- No Hexagon ISA proof: no segment was disassembled; the Hexagon attribution is from the public sibling build's e_machine and the platform, not from borneo's blobs.
- The `adsp_variant` nvmem cell / `adsp-fw-bit-values = <0x1>` semantics on borneo hardware are not traced: which fuse value borneo carries, and whether its production audio overlay matches the LineageOS sm6225 snapshot, are [OPEN].
- The `dspso.bin`/`dsp.img` partition's contents (whether any adsp files also ride there) are invisible to the corpus; the census only locates the family in the modem partition image. [OPEN]
- The census does not record which ROM build borneo's dump came from; with 26 corpus-unique md5s and per-build payload drift across the quartet, version attribution of borneo's md5s is [OPEN]. The extract build string stamps the LineageOS vendor-tree blobs, not necessarily the census dump [I].
- The XT2117-1/-2/-3/-4 variant split is attested by the LineageOS wiki but not reconciled against a Motorola primary source. [OPEN]
- Data-hygiene flags for the lead: the Moto_G9 (guamp) and Moto_G9_Power (cebu) inventory rows carry EMPTY soc cells; borneo's extract-status cell reads "completes" while the sibling SM6115 Moto cells read "fails" (worth a spot check); one web search summary mis-associated borneo with the Moto G50 5G - the LineageOS wiki and official device tree pin borneo = Moto G Power (2021) / XT2117.

## What would upgrade this finding

1. Payload pass on a borneo modem image (NON-HLOS.bin): parse `adsp.mdt` (expect e_phnum 37; confirm phdr 11 carries p_filesz 0 and phdr 36 the trailing BSS), enumerate segment vaddrs and version strings (KAMORTA-class?), and diff against the public qcm2290 build and the quartet siblings.
2. Disassemble adsp.b24/b04/b05/b15 with a public Hexagon toolchain (Ghidra Hexagon module or a Capstone fork) and record the ISA revision - fills `isa_identified`.
3. Trace the `adsp_variant` nvmem cell to its fuse definition in the sm6225 tree and read a live borneo's fuse value to close the adsp-vs-adsp2 variant question.
4. Extract `dsp.img` from a stock build and check whether adsp files also ship there.
5. Extend #1258's bengal model-check register with per-dump ROM-build attribution for the four phnum-37 devices (26 borneo md5s are corpus-unique).

## RULE 0 record (2026-11-28)

- CLAIM posted 2026-11-28T19:36:04Z as the first comment (confirmed first by re-read; no other agent claimed).
- SEARCH (Gate -1) and DELTA (Gate 0) posted 2026-11-28; work started only after both.
- All census numbers are awk/python3 outputs on coverage-matrix.csv at feat/open-device-site 9485893, this session; all web/code fetches dated 2026-11-28 (sources listed in the Inputs line; the QCM2290 adsp.mbn ELF parse was performed with stdlib python3 -I on the downloaded public file - hashes and header fields only).
- Prior-art queries recorded in the SEARCH and DELTA comments: 2 GitHub code searches (`"adsp.mdt" borneo -repo:adineo-cmd/open-device` -> 0 hits; `"borneo" "adsp" motorola XT2117 -repo:adineo-cmd/open-device` -> 0 hits) and 4 web searches (2026-11-28) -> no device-specific documentation anywhere; generic Hexagon tooling/RE literature only. The deliverable is new.

Not legal advice; no proprietary payload bytes were fetched, stored or committed - only sizes, md5s, public-source quotations, ELF header metadata of a public build, and arithmetic derivations.
