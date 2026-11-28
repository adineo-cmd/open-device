# motorola Moto_G52 (rhode) - `adsp` family status (36 rows - PRESENT, census-complete; bengal/khaje-generation split-PIL audio-DSP image at e_phnum 34 with the structural b11 skip and a file-less trailing phdr 33 per the public-build skeleton; 20 of 36 files are corpus-unique and carry 93.93% of family bytes; 11 segments byte-identical across the SM6225 trio devon/hawao/rhode; three distinct payload builds under one skeleton with family totals within 15,383 B; the servreg trio is the fleet-wide 30/24/30-device set that byte-matches the public linux-firmware qcm2290 manifests)

Analysis date: 2026-11-28. Analyst: ZC-1 (issue [#1312](https://github.com/adineo-cmd/open-device/issues/1312)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, feat/open-device-site b1eda27), `upstream-contribution/blob-database/device-inventory.csv`, sibling in-repo docs docs/devices/motorola/Moto_G10/adsp.md (#1258 - the bengal proof and the QCM2290 public-build parse; laws cited, not re-derived), docs/devices/motorola/Moto_G34_5G/adsp.md (#1294 - the mid-tier fleet extension), docs/devices/motorola/Moto_G42/cdsp.md (#1306 - the same-SoC SM6225 sibling, cdsp family), LineageOS `android_device_motorola_rhode` `proprietary-files.txt` and `proprietary-firmware.txt` (lineage-22.2, fetched 2026-11-28), TheMuppets `proprietary_vendor_motorola_sm6225-common` `sm6225-common-vendor.mk` (lineage-22.2, fetched 2026-11-28, line numbers by grep), linux-firmware WHENCE (git.kernel.org, fetched and grepped 2026-11-28), linux-msm/hexagon-dsp-binaries top-level listing (GitHub API, fetched 2026-11-28), LineageOS wiki `rhode.yml` (lineage_wiki master, fetched 2026-11-28), public spec pages (GSMArena via web search, 2026-11-28). No device payload was fetched or committed; no binary was parsed in this session - every container fact rests on the in-repo size laws plus the public-build parses cited from #1258/#1294/#1306. Every number is command output or a recorded fetch; sums re-verified with python3 -I this session.

**Verdict: the `adsp` family is PRESENT on Moto_G52 and the census is COMPLETE - 36 rows, 13,812,963 B, 36 distinct md5s (zero internal duplication), all db_type=MODEM, all priority P3, all at `motorola/rhode/modem/image`.** The family is the signed split-PIL audio-DSP (ADSP) firmware image in Qualcomm's split-ELF convention: `adsp.mdt` 9,340 B + 32 segment files `adsp.b00`-`adsp.b32` minus `b11` (13,802,260 B together) + the 3-file servreg manifest trio (`adspr.jsn` 403 B, `adsps.jsn` 405 B, `adspua.jsn` 555 B). Two exact size laws fix the ELF skeleton: **e_phnum = 34** (`adsp.b00` = 1,140 = 52 + 32 x 34) and **mdt = b00 + b01** (1,140 + 8,200 = 9,340). The single interior gap, `b11`, is **structural, not a census gap**: the public linux-firmware QCM2290 (SM4250-generation) build parsed in #1258 has program header 11 with p_filesz 0 (BSS-only), a filesz-0 PT_LOAD produces no `.bNN` file under the kernel loader rules, the expected shipped set {b00..b32} minus {b11} matches the census exactly file-for-file (python model check, this session), and all bengal/khaje-generation Moto siblings (10 devices in #1258; hawao per #1306; the 11-device mid-tier fleet per #1294) reproduce the identical shape. There is no missing file to census; the 36-row census is the complete shipped set.

## Device identity

| fact | value | source |
|---|---|---|
| model | Motorola moto g52, XT2221-1 | LineageOS wiki `rhode.yml` (models `[XT2221-1]`, fetched 2026-11-28) [F]; public spec pages (2026-11-28) [F] |
| codename | `rhode` (db_path `motorola/rhode/...`, LOS device tree `android_device_motorola_rhode`, LOS wiki agree) | device-inventory.csv [F]; LOS wiki rhode.yml (2026-11-28) [F]. Note: `rhodep` is the G82 sibling, not this device - the two codenames are distinct per the standing codename traps |
| SoC | Qualcomm **SM6225 Snapdragon 680 4G** (6 nm), Kryo 265 CPU (4x 2.4 GHz + 4x 1.9 GHz), Adreno 610 GPU | inventory cell [F]; LOS wiki rhode.yml `soc: Qualcomm SM6225 Snapdragon 680 4G` (fetched 2026-11-28) [F]; GSMArena (fetched 2026-11-28) [F]. **The inventory SoC cell is CORRECT for this device** - unlike the known-wrong dubai/tundra cells flagged in #1270 |
| platform family string | the rhode vendor tree ships **bengal**-named sensor configs (`vendor/etc/sensors/config/bengal_ak991x_0.json`, `bengal_default_sensors.json`, `bengal_dynamic_sensors.json`, and 8 more bengal_* entries under "# Sensors configs") | rhode proprietary-files.txt, lineage-22.2 (fetched 2026-11-28) [F]. #1306 records the `qcom,khaje` root-compatible reading from the hawao mainline port - the bengal-vs-khaje SM6225 platform-name tension stays flagged for the lead [F tension, cited] |
| DSP | Hexagon 686 | Snapdragon 680 4G product brief, cited from #1288/#1306 (fetched 2026-11-21) [F cited] |
| released | 2022-04 | LOS wiki rhode.yml `release: 2022-04` (fetched 2026-11-28) [F]; **inventory `released_year` cell is EMPTY** [F] |
| stock build | `rhode_g T2SR33.72-22-4-13` | rhode proprietary-files.txt header "All unpinned blobs below are extracted from rhode_g T2SR33.72-22-4-13" (lineage-22.2, fetched 2026-11-28) [F] |
| kernel tree | `android_kernel_motorola_sm6225`, version 4.19 | LOS wiki rhode.yml `kernel:` fields (fetched 2026-11-28) [F] |
| census scope | 237 rows in 9 families (adsp 36, boot 8, bt 11, cdsp 12, gpu 14, modem 43, other 66, tz 5, wifi 42; sum 237 = python-verified this session); device total 466,319,439 B = the inventory `blob_rows_devices_sql`/`total_bytes_devices_sql` cells and the `sizes_rows`/`sizes_bytes` cells exactly (awk, this session) | coverage-matrix.csv + device-inventory.csv [F] |
| priority | P3 on all 36 adsp rows | coverage-matrix.csv [F] |

Inventory flags for the lead (three, all rhode-specific): (a) `released_year` EMPTY while the LOS wiki records 2022-04 [F]; (b) **`in_count_csv` = "n" with `count_csv_total` EMPTY while `in_devices_sql` = "y" (237 rows / 466,319,439 B) and `in_sizes_csv` = "y" (237 / 466,319,439)** - the matrix count is independently verified here (awk/python, this session), so this is the same count-CSV accounting hole already flagged for hawao in #1306, not a census gap [F]; (c) `extract_status_22.2` = "fails" while the matrix carries a complete, internally consistent 237-row census [F].

## Census evidence [F]

All 36 rows: `blob_subfamily` empty, `sha256_if_listed` empty, `isa_identified` empty, `interface_documented=n`, priority P3; 36 distinct md5s (no internal duplication). db_type=MODEM is genuinely accurate - the whole image ships in the modem partition (below) - and this family carries no path artifact half: rhode has ZERO rows under any `rfsa` path (awk over all 237 rows, this session; the SM6225 generation has no bm2n census rows on the Moto trio, unlike fogos' SM6375 six-file rfsa set in #1294).

| container | rows | bytes | db_path |
|---|---|---|---|
| split-PIL firmware (`adsp.mdt` + 32 `adsp.bNN`, b00-b32 minus b11) | 33 | 13,811,600 | `motorola/rhode/modem/image` |
| servreg manifest trio (`adspr.jsn`, `adsps.jsn`, `adspua.jsn`) | 3 | 1,363 | `motorola/rhode/modem/image` |
| total | 36 | 13,812,963 | - |

Verified decomposition: 9,340 (mdt) + 13,802,260 (32 bNN) + 1,363 (3 jsn: 403+405+555) = 13,812,963 (python, this session). Min segment 148 B (`adsp.b24`), max 6,446,424 B (`adsp.b25`, 46.67% of family bytes).

### Shell and manifest files (4)

| file | bytes | md5 | distinct devices sharing md5 |
|---|---|---|---|
| adsp.mdt | 9,340 | `ee284fabe3bcb08c04e46605615fde20` | 1 (Moto_G52 only, corpus-unique) |
| adspr.jsn | 403 | `40d6edf129dec063ca3fe6cb6837488f` | 30 (see cross-corpus section) |
| adsps.jsn | 405 | `c7253d84bff46e4cf5cb0585e9a851c5` | 24 |
| adspua.jsn | 555 | `d0bd5030a03f631c9af5060a5645d02e` | 30 |

The jsn trio bytes are the exact identities #1258/#1294 byte-verified against the public linux-firmware files `qcom/qcm2290/{adspr,adsps,adspua}.jsn` (WHENCE lines 7435-7437; line numbers re-confirmed by fetch 2026-11-28) and schema-verified: sr_version 1.1.1, sr_domain {soc "msm", domain "adsp", qmi_instance_id 74}, subdomains adspr = root_pd, adsps = sensor_pd, adspua = audio_pd; adspua additionally declares the avs/audio service [F, cited from #1240/#1258].

### Segment files (32; b00-b32 minus b11)

`devices` = distinct corpus devices carrying that byte identity (md5 sweep over all 33,917 rows, this session; Pro_1X carries the b18 identity twice - once as `adsp.b18`, once as `adsp2.b18` - and is counted once):

**Corpus-unique to Moto_G52 (20 files, 12,974,019 B = 93.93% of family bytes):**

| file | bytes | md5 |
|---|---|---|
| adsp.b00 | 1,140 | `90dd678ee360e20b6de893a7b9223e1a` |
| adsp.b01 | 8,200 | `c681b8da68da1abe9d42ad57b0019612` |
| adsp.b02 | 85,748 | `e87fd93c3d0c727319c883224ccc78d4` |
| adsp.b03 | 387,520 | `d23e49c3c085ac6616e1561aa316ded6` |
| adsp.b04 | 1,825,116 | `d4044900f4863377339434370d8d02b3` |
| adsp.b05 | 1,700,380 | `441b560571ac60d07ea904aec609aacb` |
| adsp.b06 | 2,896 | `8fb530783c50aff1a089e944d2966ce6` |
| adsp.b12 | 62,112 | `20b1519780758e6e23466d1316c91e8e` |
| adsp.b13 | 72,484 | `b661b089a5983746124d277d8698d135` |
| adsp.b14 | 315,392 | `2eeffe658a7328613b68bf98d5b61e15` |
| adsp.b15 | 1,372,676 | `48590b2b21ae637b4f3b0efa1260da06` |
| adsp.b16 | 24,580 | `3988ec2ec4351e670860f310b2866d56` |
| adsp.b17 | 11,771 | `f7264348f6bb8940ec781e43ffffbdb5` |
| adsp.b20 | 8,784 | `0e30455bfc5673d56c07284417de18e4` |
| adsp.b21 | 28,652 | `8bd862a4b9195b7161e37de86d84361f` |
| adsp.b22 | 272,040 | `a0f7291af0cd50400584b26828d5cca4` |
| adsp.b23 | 338,616 | `4a35be7158214852c7d711cff5c2c376` |
| adsp.b24 | 148 | `13d162816093387d7f14b115378625c3` |
| adsp.b25 | 6,446,424 | `fed793a1454bea0e56b49c26b252da4d` |
| adsp.mdt | 9,340 | `ee284fabe3bcb08c04e46605615fde20` |

**Shared (16 files, 838,944 B = 6.07%):**

| file | bytes | md5 | devices |
|---|---|---|---|
| adsp.b07 | 17,532 | `b1b3667371babe7c90638db8b4b6f0e7` | 3 (Moto_G32, Moto_G42, Moto_G52) |
| adsp.b08 | 28,524 | `a6e7cbc6a3d8ca509186370f75c6ee64` | 3 (trio) |
| adsp.b09 | 4,828 | `47e79fb504b8f0f1b608e9fe8b29a86e` | 3 (trio) |
| adsp.b10 | 260 | `cad701ce2e027e3abac0fbf329961a3c` | 3 (trio) |
| adsp.b18 | 7,008 | `35c11334a6ffd806fe04c581db4e5a12` | 11 (see cross-corpus section) |
| adsp.b19 | 732 | `f086b5ff7cd83846aa3d1ae837d5c639` | 3 (trio) |
| adsp.b26 | 290,016 | `21f814d510ce40a8f852cb3f0c2fc112` | 3 (trio) |
| adsp.b27 | 2,720 | `afb0448b2953f5960e3d793d38a48289` | 3 (trio) |
| adsp.b28 | 98,204 | `3cbf4718f484787b727502734c563d0f` | 3 (trio) |
| adsp.b29 | 283,156 | `e8b67963846fc90076b9ff37d257d412` | 9 (see cross-corpus section) |
| adsp.b30 | 659 | `fc0849c91e45100b3c9f0242cf93f329` | 3 (trio) |
| adsp.b31 | 17,990 | `8413bdcb6fac68964ec860da5a08ce43` | 3 (trio) |
| adsp.b32 | 85,952 | `6c295d9aabe30ad90613dd367e13e162` | 3 (trio) |
| adspr.jsn | 403 | `40d6edf129dec063ca3fe6cb6837488f` | 30 |
| adsps.jsn | 405 | `c7253d84bff46e4cf5cb0585e9a851c5` | 24 |
| adspua.jsn | 555 | `d0bd5030a03f631c9af5060a5645d02e` | 30 |

Sharing split (python, this session): trio-identical 11 segments 547,417 B (3.96%), wider-fleet segments b18+b29 290,164 B (2.10%), jsn trio 1,363 B (0.01%); sum check 547,417 + 290,164 + 1,363 = 838,944 = 13,812,963 - 12,974,019.

## Container layout - two exact size laws plus the public skeleton witness

- **Law 1: `adsp.b00` = 1,140 = 52 + 32 x 34.** A little-endian ELF32 header is 52 B and each program header entry 32 B; program header 0 in Qualcomm split-ELF images is a self-referential segment holding the header table itself. So **rhode's ADSP ELF has e_phnum = 34** [F arithmetic; the law was established on the adsp family in #1258 (1108 -> 33, 1140 -> 34, 1172 -> 35, 1236 -> 37 across the bengal Moto fleet) and on the cdsp family in #1270/#1288/#1306; the ELF64 alternative 64 + 56n = 1,140 has no integer solution, so the ELF32 reading is forced, not assumed].
- **Law 2: mdt = b00 + b01 exactly: 1,140 + 8,200 = 9,340.** The mdt retains the header table (phdr 0) plus the hash/metadata segment (phdr 1); for split firmware the hash is found directly following the ELF header in the mdt (torvalds/linux `drivers/soc/qcom/mdt_loader.c`, cited in #1258 lines 183-210) [F].
- The kernel loader names split segments `b%02d` by **program-header index** (mdt_loader.c line 84) and requests a split file only when the phdr's `p_filesz` is nonzero (a filesz-0 phdr is zero-filled in place) [F, cited in #1258/#1294]. A BSS-only phdr therefore produces **no** `.bNN` file.
- **Public skeleton witness [F, cited not re-derived]:** linux-firmware `qcom/qcm2290/adsp.mbn` (WHENCE line 7433, md5 `4bd1f8342a7e5071295abf86b319dc28`, 12,826,756 B, parsed with stdlib python3 in #1258) is ELF32 LE, **e_machine 164 (EM_QUALCOMM_DSP6 / Hexagon QDSP6)**, e_entry 0x91a00000, **e_phnum 30**, with phdr 0 = 1,012 B header-table self-reference, phdr 1 = 7,856 B hash/metadata, **phdr 11 = PT_LOAD with p_filesz 0 and p_memsz 15,520 (BSS-only)**, and phdr 29 (last) = PT_LOAD with p_filesz 0 and p_memsz 3,575,808 (a second, huge trailing BSS). rhode's shape is the same two-BSS skeleton one phnum class up (30 -> 34).
- **Metadata-segment algebra [I, applying the #1264/#1288/#1306 decomposition]:** rhode's `adsp.b01` 8,200 = 168 + 48 x 34 + 256 + 6,144 (python-verified this session) - the RSA-2048-signed metadata composition with 48-byte hash entries over 34 phdrs, the same law that yields #1306's 7,192 for a phnum-13 image. The exact fit at phnum 34 is an independent confirmation of Law 1.
- **Rhode mapping [F rows + F public parse; I on the mapping]:** with e_phnum 34, phdr indices run 0..33; the b-file range is phdrs 0..32 and phdr 33 is the file-less trailing BSS (no `adsp.b33` can exist); the single interior file-less phdr is index 11. The expected shipped set {b00..b32} minus {b11} = 32 files matches the census **exactly, file for file** (python model check, this session).
- **Boot-time request set [I]:** applying the loader rules, the kernel at boot fetches only `adsp.b02`-`adsp.b32` minus b11 (30 files, 13,792,920 B; python, this session) - phdr 0's content rides in the mdt and phdr 1 is the hash segment. b00/b01 exist on the device filesystem because the packaging tool dumps every file-backed segment, but are not fetched at boot.
- **Platform fit [I]:** mainline has no sm6225 dtsi at all (re-verified in #1306, 2026-11-28), so rhode's own carve-out is not documented in torvalds/linux; the nearest mainline relative `sm6115.dtsi` reserves `pil_adsp_mem` at 0x53800000, size 0x2800000 = 41,943,040 B (40 MiB, cited from #1258) - the 13,811,600 B rhode image half fits with ample headroom.

## Why the "absent / census gap" alternative is ruled out

1. **The Task's 36 rows are confirmed** and form a complete, internally consistent image: phdr count fixed at 34 by the b00 size law, so the b-file range is b00-b32 (phdrs 0-32) with a file-less trailing phdr 33 (no `adsp.b33` can exist); the interior gap is exactly {11}; the expected shipped set matches the census exactly, file for file (python model check, this session).
2. **The b11 gap is structurally explained:** the public QCM2290 build has BSS-only phdr 11 (p_filesz 0, p_memsz 15,520) in its parsed table (#1258 parse). A filesz-0 phdr produces no split file under the loader rules [F witness + I on rhode's own phdrs]. #1258's corpus model check verified the set {b00..b(phnum-2)} minus {b11} against all 10 bengal Moto devices including the 1,140 -> phnum-34 class this device belongs to; #1306 independently records hawao (same SM6225 SoC, same b00 = 1,140, same 36-row shape) skipping b11; #1294 extends the skip across the 11-device 2022-2024 mid-tier fleet.
3. **No packaging loss:** the LineageOS rhode manifest (lineage-22.2, blobs from the `T2SR33.72-22-4-13` retail build) contains no adsp image lines at all (fetched 2026-11-28 - the only adsp-adjacent line is `vendor/etc/acdbdata/adsp_avs_config.acdb`), and the sm6225-common vendor manifest packages only the userspace fastrpc stack (below), no firmware files. The image ships in the modem partition - `NON-HLOS.bin:modem.img;AB` (rhode proprietary-firmware.txt line 11, fetched 2026-11-28) - and the census db_path `motorola/rhode/modem/image` records exactly that. The census is the only completeness witness for this family, and it is internally complete [F + I].
4. **Contrast cohorts that motivate the check:** 37 non-bengal corpus devices DO census `adsp.b11`/`adsp2.b11` (#1258), and 3 Pixel devices show a genuine 1-row cdsp census gap (#1270/#1288). rhode is in neither state: the 36-row set is the full bengal/khaje-generation shape, and the skip is a firmware-generation property shared across OEMs (Motorola + OnePlus + Realme per #1294), not a Moto-extractor artifact.

## Where the image lives - modem/image shipping and the dspso question [F]

- All 36 adsp rows sit at `motorola/rhode/modem/image`: the modem-partition firmware mount. rhode's packaging flashes the modem image A/B (`NON-HLOS.bin:modem.img;AB`, rhode proprietary-firmware.txt line 11, fetched 2026-11-28). The exact runtime mount-point string is inferred from the db_path (same caveat as #1258/#1294/#1306) [I].
- rhode's radio census carries `modem.img` 188,743,680 B (exactly 180 MiB, md5 `73f46b6c85e4da1d054f3e0bb5ff576d`, corpus-unique) at family `modem`, and `dsp.img` 33,554,432 B (exactly 32 MiB, md5 `67a2237f71e8abd8e0f77be7a6e4a41d`) at family `other`, db_path `motorola/rhode/radio` [F, awk this session]. Both partition images live at `motorola/rhode/radio` in the census.
- **The dspso question [OPEN]:** rhode's packaging reserves a DSP partition slot - `dspso.bin:dsp.img;AB` (rhode proprietary-firmware.txt line 6) [F]. The filename `dspso.bin` appears NOWHERE in the 33,917-row matrix (awk case-insensitive sweep over `$6`, 0 rows corpus-wide, this session) - the corpus records only the flashed product `dsp.img`. NEW data point for the #1306-flagged question: rhode's 32 MiB dsp.img is **byte-identical with devon's (Moto_G32)** - a 2-device share - while #1306 records hawao's same-size dsp.img as corpus-unique. Whether the dspso channel duplicates, complements, or ignores the modem/image adsp split set is unestablished [OPEN].

## Cross-corpus facts

- **The servreg trio is fleet-wide and byte-identical to the public build:** rhode's adspr.jsn/adspua.jsn (403/555 B) each appear on 30 corpus devices and adsps.jsn (405 B) on 24 (md5 sweep, this session); the trio byte-matches the public linux-firmware `qcom/qcm2290/{adspr,adsps,adspua}.jsn` (WHENCE lines 7435-7437, re-confirmed 2026-11-28; byte-match established in #1240/#1258). Schema per #1240: adspr = root_pd, adsps = sensor_pd, adspua = audio_pd + avs/audio service [F cited].
- **Three payload builds under one skeleton across the SM6225 trio [F]:** devon (Moto_G32), hawao (Moto_G42) and rhode (Moto_G52) - all SM6225, all shipped 2022 - carry adsp families of 36 rows each with identical shells (b00 1,140, b01 8,200, mdt 9,340, b02 85,748, b03 387,520, b05 1,700,380, b25 6,446,424 - all size-identical) and **three distinct payload builds**: 11 segments are byte-identical across the trio (547,417 B), while the remaining ELF files are byte-unique per device. rhode differs from its siblings in size on exactly five segments - b15 (rhode 1,372,676 vs hawao 1,361,316 / devon 1,361,508), b17 (11,771 vs 11,772 / 11,772), b20 (8,784 vs 8,768 / 8,768), b22 (272,040 vs 268,224 / 269,112) and b23 (338,616 vs 338,432 / 338,440); b04 (1,825,116) matches hawao's size while devon's is 1,825,052, and b21 (28,652) matches devon's size while hawao's is 28,644. Family totals: rhode 13,812,963 > devon 13,798,612 > hawao 13,797,580 - a 15,383 B spread (python, this session). Same reading as #1306's cdsp conclusion for this trio: one packaging generation, multiple payload drops [I].
- **The b18 cross-generation fleet constant [F]:** rhode's 7,008 B `adsp.b18` (`35c11334...`) is byte-identical across 11 distinct devices in 12 rows (md5 sweep, this session): `adsp.b18` on Moto_G42/G52/G32 (SM6225), Moto_G9 (guamp), Moto_G_Power (borneo), Moto_G9_Power (cebu), Moto_G30 (caprip), Defy_2021 (bathena), Pro_1X (pro1x), and `adsp2.b18` on Moto_G10 (capri), Phone_1 (Spacewar) and Pro_1X again. The span crosses the bengal (SM4250/SM6115-class) devices, the SM6225 trio and Phone_1 (SM7325-class per #1258) - the same 11-device set #1258 recorded for capri's adsp2.b18, and the same cross-OEM/cross-name sharing that supports #1258's finding that adsp/adsp2 naming is a per-build packaging choice, not a SoC property.
- **The b29 index-shift fleet constant [F]:** rhode's 283,156 B `adsp.b29` (`e8b67963...`) is byte-identical across 9 devices at **different program-header indices**: `b29` on the SM6225 trio + Pro_1X, `b28` on Moto_G30 (caprip), `b30` on Moto_G9 (guamp), Moto_G_Power (borneo), Moto_G9_Power (cebu) and Defy_2021 (bathena) (md5 sweep, this session). The same 283,156-byte payload rides in different slots across the bengal/SM6225 generations - a concrete index-shift companion to the phnum ladder 33/34/35/37 of #1258.
- **No rfsa/bm2n half on this generation [F]:** the SM6225 Moto trio censuses no `vendor/lib/rfsa/adsp` rows at all (0 rfsa-path rows for G52, this session), while fogos (SM6375) carries the 6-file bm2n QNN/HTP set (#1294) - the bm2n rfsa channel arrives with the later SM6375 packaging, not with SM6225 Moto builds.
- **Family-name consistency [F]:** rhode uses plain `adsp.*` names - like caprip (Moto_G30, same plain names) and unlike capri (Moto_G10, `adsp2.*`) - consistent with #1258's per-build naming finding.

## Interface and ISA facts

- **Userspace fastrpc interface [F]:** the sm6225-common vendor manifest (TheMuppets `sm6225-common-vendor.mk`, lineage-22.2, fetched and grepped 2026-11-28, 609 lines) packages the standard QTI ADSP fastrpc stack: `vendor.qti.adsprpc-service.rc` (line 82), `vendor.qti.hardware.dsp.policy` seccomp policy (line 113), `vendor.qti.hardware.dsp@1.0` (line 212), `libadsp_default_listener` (line 278), `libadsprpc` (line 279), `libsdsprpc` (line 357), the ADSP skel libraries `libdspCV_skel`/`libdsp_streamer_binning`/`libfastcvadsp` (lines 492-494) and the `adsprpcd` daemon (line 547) - the ADSP is a live fastrpc compute target on this device. No firmware files (no adsp.mdt/bNN, no bm2n) appear anywhere in the manifest [F].
- **Downstream load chain [I, applying #1258's mechanism to the same kernel line]:** rhode's kernel is `android_kernel_motorola_sm6225` 4.19 (LOS wiki, fetched 2026-11-28) - the same tree #1306 used for the downstream cdsp-loader. #1258 documents the bengal-generation audio load chain on Motorola's public trees: `bengal-audio-overlay.dtsi` wires `&adsp_loader` with the `adsp_variant` nvmem cell and `adsp-fw-names`/`adsp-fw-bit-values`, and the downstream `dsp/adsp-loader.c` selects the firmware name and calls `subsystem_get_with_fwname("adsp", ...)` - which PIL resolves as `adsp.mdt` + `adsp.bNN`. rhode's plain `adsp` census naming matches that default resolution [I]; the exact `adsp-fw-name` string and `adsp_variant` fuse value for rhode's own board DT are not public [OPEN].
- **Mainline support state [F + honest negative]:** torvalds/linux master has **no sm6225 dtsi at all** (re-verified in #1306, 2026-11-28) - SM6225 has no upstream SoC tree. The nearest mainline relative `sm6115.dtsi` declares `remoteproc_adsp: remoteproc@a400000`, compatible `qcom,sm6115-adsp-pas`, memory-region `pil_adsp_mem` (0x53800000, 40 MiB), glink edge "lpass" with a fastrpc node carrying compute-cb 3-7; `drivers/remoteproc/qcom_q6v5_pas.c` registers `qcom,sm6115-adsp-pas` (all cited from #1258's fetches, 2026-11-21) [F cited]. For rhode that is the nearest-generation analogue only [I]. The hawao mainline port's remoteproc overrides cited in #1306 are hawao-specific; no equivalent public rhode mainline port was found in this session's searches [OPEN].
- **Firmware location [I]:** with modem-partition shipping, a booted stock device exposes the image under the firmware mount of the modem partition (`image/adsp.mdt` + `image/adsp.bNN` + `image/adsp*.jsn`), which is what the extraction corpus recorded as `motorola/rhode/modem/image`; same caveat as #1258/#1294/#1306.
- **ISA [F + honest negative]:** the audio DSP on SM6225 is Hexagon 686 (product brief, cited from #1288/#1306); the executable format is Hexagon QDSP6 ELF - e_machine 164 confirmed on the public QCM2290 build (#1258 parse). The corpus records `isa_identified` EMPTY and `interface_documented=n` on all 36 rows - the segments are honestly un-RE'd here; no disassembly was performed. By size the likely code/resource-bearing segments are b25 (6,446,424 B, 46.67%), b04 (1,825,116 B), b05 (1,700,380 B) and b15 (1,372,676 B) - together 11,344,596 B = 82.13% of family bytes, with b03 (387,520 B) next [I - no disassembly performed].
- **Prior RE art survey [F]:** web search (2026-11-28, queries recorded in the SEARCH comment) finds generic Hexagon/QDSP6 RE art (linux-msm/hexagon-dsp-binaries, programa-stic/hexag00n, REcon 2019 "Attacking Hexagon", Check Point Pwn2Own 2021, a ristovski Moto-sensorhub writeup) but nothing targeting the Moto G52 / rhode or any SM6225 adsp image; hexagon-dsp-binaries has no sm6225/khaje/bengal directory today (GitHub API listing, 2026-11-28) and linux-firmware ships no SM6225 adsp build (WHENCE, 2026-11-28).

## Honest negatives ([OPEN])

- No payload of this device was fetched or analyzed (metadata-only; the 36 device-signed files exist in the corpus as hashes only). No binary was parsed in this session; every container fact rests on the in-repo size laws plus the #1258 public-build parse.
- The rhode phdr-level facts (e_phnum 34; BSS-only phdr 11; file-less trailing phdr 33) are derived from two exact size laws, the metadata algebra, fleet uniformity and the public generational witness - not from rhode's own mdt bytes. A program-header dump of the real `adsp.mdt` (9,340 B) remains the direct proof and is [OPEN].
- No Hexagon ISA proof from the blobs: no segment was disassembled; Hexagon 686 is from the SoC spec, e_machine 164 from the public QCM2290 build.
- Why the SM6225 trio carries three distinct payload builds under one skeleton (identical shells, 11 byte-identical segments, divergent b15/b17/b20/b22/b23) is unestablished: the devices shipped the same year on the same SoC and no build-string evidence distinguishes their stock releases here [OPEN].
- The functional meaning of the b18/b29 cross-generation shares - including the b28/b30 index shift across the phnum ladder - is unknown [OPEN].
- The dspso.bin / dsp.img relationship to the modem/image adsp split set is unestablished; rhode's 32 MiB dsp.img is byte-identical with devon's and unexamined [OPEN].
- rhode's downstream `adsp-fw-name`/`adsp_variant` values and any public rhode mainline port (remoteproc node, carveout, PAS binding) were not found or not extracted [OPEN].
- Which functionality lives in which segment is unknown; the 82.13% four-segment concentration is a size ranking, not a functional mapping [I].
- The bengal-vs-khaje platform-name tension for SM6225 (bengal_* vendor sensor configs on rhode [F] vs `qcom,khaje` root compatible on hawao's mainline port per #1306) remains unresolved - flag for the lead [F tension].
- The three rhode inventory cells (released_year EMPTY, count-CSV hole `in_count_csv=n`, `extract_status_22.2=fails`) are accounting questions for the lead, not resolved here [F cells].

## What would upgrade this finding

1. Extract the stock modem partition (fastboot image or OTA payload), byte-verify all 36 census md5s, and dump the ELF program headers of `adsp.mdt` (9,340 B): expect e_phnum 34, phdr 0 = 1,140 B header-table self-reference, phdr 1 = 8,200 B hash/metadata, phdr 11 with p_filesz 0, phdr 33 trailing with p_filesz 0 - converting the structural derivations from [I] to direct [F].
2. Disassemble b25/b04/b05/b15 with a public Hexagon toolchain (Ghidra Hexagon module, a Capstone fork, or the LLVM Hexagon backend) and record the ISA revision - fills `isa_identified` on all 32 ELF rows; a targeted pass on the 11 trio-shared segments would characterize the cross-device common core.
3. Diff the three SM6225 payload builds segment-by-segment (the five size-differing segments b15/b17/b20/b22/b23 are the fastest handles) to map what diverged between the devon/hawao/rhode stock releases.
4. Dump rhode's 32 MiB `dsp.img` (byte-identical with devon's, per this session's md5 sweep) and compare against the modem/image split set - settling whether the dspso channel duplicates, complements, or ignores the census'd adsp image.
5. Trace `adsp_variant`/`adsp-fw-names` in the SM6225 Motorola kernel line and confirm the firmware-name string rhode's board DT actually selects.
6. Fix the three rhode inventory cells (released_year, count-CSV hole, extract status) at the source.

## RULE 0 record

- CLAIM posted 2026-11-28T16:39:03Z as the first comment (confirmed first by re-read; no competing claim).
- SEARCH (Gate -1) posted 2026-11-28; GATE 0 NO-PRIOR-ART posted 2026-11-28 before any work. Work started only after both gates.
- All census numbers are awk/python3 -I outputs on `upstream-contribution/blob-database/coverage-matrix.csv` at feat/open-device-site b1eda27 (33,917 data rows), this session (2026-11-28); every sum, the two size laws, the metadata algebra, the sharing splits and the expected-set model check re-verified with python3 -I before writing. Web fetches dated 2026-11-28: LineageOS wiki `rhode.yml`, LineageOS `android_device_motorola_rhode` proprietary-files.txt and proprietary-firmware.txt (lineage-22.2), TheMuppets sm6225-common-vendor.mk (lineage-22.2; item line numbers by grep on the fetched file), linux-firmware WHENCE (qcm2290 line numbers re-confirmed), linux-msm/hexagon-dsp-binaries GitHub API contents listing, GSMArena spec page (via web search); queries recorded verbatim in the SEARCH/GATE 0 comments. Facts cited from in-repo docs (#1240, #1258 fetched 2026-11-21; #1294 fetched 2026-11-21; #1270/#1288 fetched 2026-11-21; #1306 fetched 2026-11-28) carry their sessions' access dates. No proprietary payload was fetched, stored or committed - sizes, md5s, public-source quotations and arithmetic derivations only.

Nothing in this document is legal advice; no proprietary payload bytes were fetched, stored or committed - only sizes, md5s, container arithmetic from public-source laws, and quotations from public code.
