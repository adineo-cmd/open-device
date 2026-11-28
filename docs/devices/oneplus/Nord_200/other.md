# oneplus Nord_200 (dre) - `other` family status (24 rows - PRESENT, 27,556,304 B across five subfamilies; 96.50% of the bytes is camera AI/tuning content; the three split-PIL headers goodixfp.mdt, evass.mdt and vpu20_4v.mdt are lone headers of images whose segments the census never captured, and 13 of the 24 rows have no witness in the public LineageOS manifest - a two-sided census gap around a genuinely present catch-all)

Analysis date: 2026-11-28. Analyst: ZC-1 (issue [#1390](https://github.com/adineo-cmd/open-device/issues/1390)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, feat/open-device-site c68c02d), `upstream-contribution/blob-database/device-inventory.csv`, LineageOS/`android_device_oneplus_dre` `proprietary-files.txt` (lineage-22.2, fetched 2026-11-28), LineageOS/`android_kernel_oneplus_sm4350` via GitHub code search (paths/text only, fetched 2026-11-28), public spec and model pages (Wikipedia/PhoneDB via web search 2026-11-28), in-repo research `research/fleet/other-touch.md` (#2064), `other-camera.md` (#2053), `other-media.md` (#2058), `other-misc.md` (#2059), `other-fingerprint.md` (#2056), `other-oled.md` (#2061), and sibling device docs `docs/devices/oneplus/OnePlus_8/other.md` (#1507) and `docs/devices/oneplus/Nord_200/adsp.md` (#1384). Established findings cited, not re-derived. Evidence classes: [F] fact (command output or recorded fetch) / [I] inference (labeled) / [U] unresolved. No device payload was fetched or committed; every number is command output or a recorded fetch; sums re-verified with python3 this session.

**Verdict: the `other` family is PRESENT on Nord_200 as a 24-row, 27,556,304 B residual bucket - 54.55% of the device's 44 census rows and 18.82% of its 146,412,066 B - decomposing into camera 12 rows / 26,592,040 B (96.50% of family bytes), touch 9 / 922,148 (3.35%), oled 1 / 25,980 (0.09%), misc 1 / 8,068 (0.03%) and media 1 / 8,068 (0.03%). It is not a firmware family: 24/24 rows carry `isa_identified` EMPTY, `interface_documented = n` and P3, and the bucket is a two-sided census gap - three rows (goodixfp.mdt, evass.mdt, vpu20_4v.mdt) are split-PIL ELF headers whose payload segments the census never captured while the public manifest packages them, and 13 rows (12 tp files + vpu20_4v.mdt) have no manifest witness at all. Nine of the 12 panel identities are byte-identical to a Nord_CE2/Nord_CE3/Realme 9 Pro/10 Pro fleet set, seven camera identities ride the corpus-wide OnePlus 15-device fleet, `unified_ksqs.bin` is the corpus-record 25-device sharer, and dre's `darksight_main.bin` is byte-identical to the OnePlus SM8250 quartet's `darksight_ultrawide.bin`.**

## Device identity

| fact | value | source |
|---|---|---|
| model | OnePlus Nord N200 5G, model DE2117 | sibling doc #1384 identity table [F]; Wikipedia/PhoneDB (web search 2026-11-28) [F, secondary] |
| codename | `dre` (inventory, wiki, db_path `oneplus/dre/...` agree) | device-inventory.csv [F] |
| SoC | Qualcomm **SM4350 Snapdragon 480** (8 nm), platform **holi** in the kernel tree, Adreno 619 | inventory soc cell "Qualcomm SM4350 Snapdragon 480" [F]; **the inventory SoC cell is CORRECT** for this device (contrast #1378's denver); kernel tree name `android_kernel_oneplus_sm4350` [F] |
| released | 2021-06-21; inventory `released_year` cell EMPTY (data hygiene) | #1384 [F]; device-inventory.csv [F] |
| census scope | 44 rows, 146,412,066 B, 6 families: adsp 6 (8,873,216 B), boot 3 (109,060,096), gpu 7 (178,504), modem 1 (6,868), **other 24 (27,556,304)**, wifi 3 (737,078) | coverage-matrix.csv + device-inventory.csv [F]; python3 sum-verified this session (#1384 recorded the same totals) |
| priority / extract | P3; `extract_status_22.2` = "completes" | device-inventory.csv [F] |

No inventory correction is owed: the SoC cell is right, and the 24/27,556,304 `other` totals reconcile exactly with the 44-row device scope #1384 recorded.

## Row decomposition [F]

All 24 rows: 24 distinct md5s, 24 distinct filenames, `sha256_if_listed` EMPTY, `isa_identified` EMPTY, `interface_documented = n`, priority P3 (single `awk | uniq -c` line `24 n P3`, this session). The family is 54.55% of dre's census rows (24/44) and 18.82% of its bytes (27,556,304 / 146,412,066) (python3, this session). db_type profile: UNKNOWN 11, TOUCHSCREEN5 8, ELF64 3, FIRMWARE6 1, OLED 1.

### camera subfamily - 12 rows, 26,592,040 B (96.50% of family bytes, 18.16% of census bytes)

| file | bytes | db_path leaf | sharers (distinct devices carrying the identity) |
|---|---:|---|---|
| darksight_main.bin | 9,556,428 | odm/etc/camera/darksight | 5: Nord_200, OnePlus_8_Pro, OnePlus_9, OnePlus_9_Pro, OnePlus_9RT |
| darksight_ultrawide.bin | 9,556,501 | odm/etc/camera/darksight | 1: Nord_200 only (13 corpus builds of this name) |
| skinmask.bin | 1,830,708 | odm/etc/camera/fb_model | 15 (fleet set below) |
| black_gold.bin | 131,072 | odm/etc/camera/filters_lut | 15 (same set) |
| bright_coloured.bin | 131,072 | odm/etc/camera/filters_lut | 15 (same set) |
| drjw1994.bin | 131,072 | odm/etc/camera/filters_lut | 15 (same set) |
| drjw2010.bin | 131,072 | odm/etc/camera/filters_lut | 15 (same set) |
| interstellar_space.bin | 131,072 | odm/etc/camera/filters_lut | 15 (same set) |
| film_grain_small.bin | 4,194,304 | odm/etc/camera/filters_res | 15 (same set) |
| unified_ksqs.bin | 796,357 | vendor/gpu/kbc | 25 |
| CFR_OPlus_EF017_UW_snapshot.bin | 2,126 | odm/etc/camera/cfr_bin | 19 |
| arcsoft_distortionParams.bin | 256 | odm/etc/camera | 4: Nord_200, Nord_CE3, Realme_9_Pro, Realme_10_Pro |
| total | 26,592,040 | | |

Sum check: 256 + 2,126 + 9,556,428 + 9,556,501 + 1,830,708 + 5 x 131,072 + 4,194,304 + 796,357 = 26,592,040 (python3, this session). All 11 camera rows carry db_type UNKNOWN; `unified_ksqs.bin` is the sole FIRMWARE6 row.

### touch + oled subfamilies - 10 rows, 948,128 B (3.44% of family bytes)

| file | bytes | db_type | sharers |
|---|---:|---|---|
| FW_NF_NT36672C_DSJM.img | 139,472 | TOUCHSCREEN5 | 5: Nord_200, Nord_CE2, Nord_CE3, Realme_9_Pro, Realme_10_Pro |
| FW_NF_NT36672C_DSJM_FAE.img | 139,264 | TOUCHSCREEN5 | same 5 |
| FW_NF_NT36672C_DSJM_TEST.bin | 139,264 | TOUCHSCREEN5 | same 5 |
| FW_NF_NT36672C_TIANMA.img | 139,472 | TOUCHSCREEN5 | same 5 |
| FW_NF_NT36672C_TIANMA_FAE.img | 139,264 | TOUCHSCREEN5 | same 5 |
| FW_NF_NT36672C_TIANMA_TEST.bin | 139,264 | TOUCHSCREEN5 | same 5 |
| LIMIT_NF_NT36672C_DSJM.img | 39,520 | TOUCHSCREEN5 | same 5 |
| LIMIT_NF_NT36672C_TIANMA.img | 39,520 | TOUCHSCREEN5 | same 5 |
| LIMIT_NF_ILI7807S_TIANMA.img | 25,980 | OLED | same 5 |
| goodixfp.mdt | 7,108 | ELF64 | 1: Nord_200 only (15 corpus rows of the name) |
| total | 948,128 | | |

All 9 panel rows sit at `oneplus/dre/odm/firmware/tp/133144`; goodixfp.mdt sits at `oneplus/dre/odm/vendor/firmware`. Sum check: 2 x 139,472 + 4 x 139,264 + 2 x 39,520 + 25,980 + 7,108 = 948,128 (python3, this session).

### misc + media subfamilies - 2 rows, 16,136 B (0.06% of family bytes)

| file | bytes | subfamily | db_type | sharers |
|---|---:|---|---|---|
| evass.mdt | 8,068 | misc | ELF64 | 1: Nord_200 only (53 corpus rows of the name) |
| vpu20_4v.mdt | 8,068 | media | ELF64 | 1: Nord_200 only (31 corpus rows of the name) |

Both sit at `oneplus/dre/vendor/firmware`, beside the gpu-family mdt/gmu rows (#1384). Sum check: 2 x 8,068 = 16,136 (python3, this session). Family totals: 26,592,040 + 948,128 + 16,136 = 27,556,304 (python3, this session).

## Cross-corpus facts [F, md5 sweep this session]

- **The panel fleet is one build set across five devices.** All 9 FW/LIMIT identities are carried by exactly the same five devices: Nord_200, Nord_CE2, Nord_CE3, Realme_9_Pro, Realme_10_Pro. The same filenames appear in 61 public repos (GitHub code search `"FW_NF_NT36672C_DSJM"` excluding adineo-cmd, 2026-11-28) - ROM device trees for dre, `sm6375-common` and Realme forks - and `FW_NF_NT36672C_TIANMA_FAE.img` has 29 corpus rows total (panel-directory fan-out, the inflation class #2064 section 1.1 measures at up to 7 rows/device). dre's TIANMA FAE and TEST file md5s (`4566d621f44917c727c69f5e5f0861e8`, `38e232b36fd5762d97d8cf3780055014`) are exactly the FAE/TEST payload md5s #2064 section 7.3 recorded inside larry's (Nord_CE3) `FwUp` containers - the same encodings on both devices.
- **Seven camera identities ride one 15-device OnePlus/Realme fleet set** (Nord_200, Nord_4, Nord_CE2, Nord_CE3, Nord_CE4, OnePlus_9, OnePlus_9RT, OnePlus_9_Pro, OnePlus_11_5G, OnePlus_12, OnePlus_12R, OnePlus_13, Pad_2_Pro, Realme_9_Pro, Realme_10_Pro): skinmask.bin, the five filters_lut bins and film_grain_small.bin - 6,680,372 B, 24.24% of family bytes, 4.56% of census bytes. The set spans every OnePlus generation in the census from SM4350 to the OnePlus 13 class, so these are platform-generic OEM assets, not dre builds - the same reading #1384 applied to the bm2n rfsa fleet [I: fleet-identity argument].
- **`darksight_main.bin` on dre is the SM8250 fleet's ultrawide build.** dre's file (md5 `a6af5f2b330911b2d3e99c07494c09b0`, 9,556,428 B) is byte-identical to `darksight_ultrawide.bin` on OnePlus_8_Pro, OnePlus_9, OnePlus_9_Pro and OnePlus_9RT (awk sweep, this session), while dre's own `darksight_ultrawide.bin` (9,556,501 B, 73 B larger) is md5-unique among the 13 corpus builds of that name (#2053 section 2.1 lists darksight_ultrawide at 13 devices). "main" vs "ultrawide" names one payload's per-sensor slot assignment, and the assignment is per-device - a rename across devices of one build lineage [I]. The darksight pair together is 19,112,929 B = 69.36% of family bytes and 13.05% of census bytes; the name is an internal OnePlus low-light (Nightscape) AI codename visible only in file lists (web search 2026-11-28).
- **`unified_ksqs.bin` is the corpus-record sharer.** dre's 796,357 B identity (`dae8b801cf355844ec0f0d6d36569deb`) spans 25 devices - the exact most-shared md5 #2053 section 2.2 records for the whole camera subfamily - and the largest of the five sizes that name takes corpus-wide (209,153 / 211,997 / 318,222 / 390,660 / 796,357 per #2053 section 7.1). It sits at `vendor/gpu/kbc` beside the gpu-family `sequence_manifest.bin` (5,704 B, gpu family), the directory #2053 flags as a 50-row path-vs-label defect. Public sources know it only as a copied GPU blob in ROM device trees (web search 2026-11-28).
- **The two 8,068-B headers are standard split-PIL halves at a size the corpus shares by shape, not by content.** Corpus-wide, `evass.mdt` is 53 rows over five sizes (4,624 / 4,924 / 5,404 / 8,068 / 8,220) and `vpu20_4v.mdt` is 31 rows over the same size classes (awk, this session). 8,068 decomposes exactly as 692 + 7,376: a 692-B `b00` = 52 + 20 x 32 (the 20-phdr ELF32 header class #2059 section 3.2 assigns to `adsp`, `evass`, `cvpss`, `venus`) plus a 7,376-B metadata segment = 120 + 48 + 960 + 104 + 6,144, the vpu20-family layout #2058 sections 4.2-4.3 measure (hash table 960 = 48 x 20 phdrs, P-384 signature 104, cert chain 6,144). At size 8,068, dre's md5s are unique in both stems while its neighbours share: evass 2,475ccea... spans 13 devices including Nord_CE2/Nord_CE3 and the whole SM4350/SM6375 Moto fleet; vpu20_4v 6887922e... spans Nord_CE2/Nord_CE3/Realme_9_Pro/Realme_10_Pro, and Moto b9b476a1 / 3f65ef47 clusters cover the Edge/Moto 5-set. dre carries neither sibling build - its two headers are per-device builds [I: same capture-mechanism reading as #1384's image half].
- **goodixfp.mdt: dre is unique and the bucket misses the whole family.** 15 corpus rows over 13 devices, sizes 6,940 / 7,108 / 7,260 / 7,312; at 7,108, dre's md5 (`3a572628df32a61fe32f0b41334f385d`) is unique, Nord_CE2 carries a different md5 at the same size, and the Realme pair shares one (`b48af17937c21c738e77f3af04dfb3ef`). #2056 section 3.2 already places Nord_200 among the 21 devices that carry fingerprint-sensor firmware and zero `fingerprint`-bucket rows. The manifest packages the sibling segments `goodixfp.b00`-`b07` + `.mdt` (9 files) - the phnum=8 ELF64 TA shape of #2056 section 4.2 (8 parts, no b08) - so [I] dre's mdt = 512-B b00 + 6,596-B hash/metadata block; no byte of dre's copy has ever been opened.

## Container and interface facts

- **FwUp panel containers [F law, applied by size identity]:** #2064 section 7 establishes the `FwUp` container for `FW_NF_*` panel images: 4-byte magic, fixed 208-byte header, payload at 0xd0, closure `208 + le32@0x0c == filesize` on 38/38 fleet files, with an embedded build path at 0x14. dre's four `FW_NF_NT36672C_*_FAE/TEST` rows are exactly payload-sized (139,264 B) and the two `.img` rows are 139,472 = 208 + 139,264 (python3, this session) - the container law predicts dre's sizes exactly. The `_FAE` suffix carries no format information (#2064 section 5.2: six containers behind one suffix).
- **LIMITIMG container [F law]:** #2064 section 6 decodes it: magic `LIMITIMG`, zero field, per-controller constant at 0x08 (`NT36672C` = 8190 = 2^13 - 2 on 11 files; `ILI7807S` = 255998, the one non-2^k-2 value), monotonic offset table, records with `OPPO`/`SLPO` magics. dre's `LIMIT_NF_ILI7807S_TIANMA.img` is the exact 25,980-B exemplar that section measured, and its two 39,520-B NT36672C files are in the 11-file per-controller class. #2061 establishes that `LIMIT_*` payloads are capacitive-touch factory-test threshold tables (the `.ini` siblings on disk carry open/short tests, TX/RX nodes, DAC calibration), so dre's OLED-labeled row is a touch-test table, not display firmware [I from the cited payload evidence].
- **db_type caveats [F cells + cited]:** `TOUCHSCREEN5` is an ingestion-generation tag, not a format axis (#2064 section 1.2); `OLED` is exactly co-extensive with its subfamily but contradicted by payload content (#2061 section 0); `FIRMWARE6` on `unified_ksqs.bin` sits in a GPU directory the corpus itself labels differently on half its rows (#2053 section 7.1); `ELF64` is a 4-byte magic-prefix test that cannot distinguish ELF classes (#2059 section 3.1) - so the three `.mdt` rows, whose `b00` arithmetic is 692 = 52 + 20 x 32, are almost certainly ELF32 headers mislabeled ELF64 [I from the cited b00 law].
- **Kernel-tree interface [F paths, GitHub code search 2026-11-28]:** the dre kernel tree (LineageOS/`android_kernel_oneplus_sm4350`) carries the in-tree Novatek driver `drivers/input/touchscreen/oplus_touchscreen_v2/Novatek/NT36672C_noflash/nvt_drivers_nt36672c_noflash.c` plus panel DTs `dsi-panel-oplus-nt36672c-tm-fhd-plus-90fps-video.dtsi` and `dsi-panel-oplus-nt36672c-dsjm-fhd-plus-90fps-video.dtsi` - the firmware-name tokens TIANMA and DSJM are the device's two panel suppliers, each with its own firmware set [I token reading]. The Ilitek suite `drivers/input/touchscreen/oplus_touchscreen_v2/ilitek/ilitek7807s/` (including `ili7807s_fw.c`) plus `dsi-panel-oplus-ili7807s-tm-...dtsi` covers the ILI7807S controller. The fingerprint path has `drivers/input/oplus_fp_drivers/goodix_optical_fp/` (`gf_spi.c`, `gf_spi_tee.c`); the video stack is the Qualcomm venus driver (184 path hits, `drivers/media/platform/qcom/venus/`). No in-tree file names `evass` or `vpu20` (0 hits for both) - the in-tree consumer of the two 8,068-B headers is not identified [U].
- **Mainline state [F cited from #2064 section 10.2]:** Novatek NT36672C has mainline `novatek-nvt-ts.c` with no firmware code at all; Ilitek ILI7807S has `ilitek_ts_i2c.c` with version-read only; of the controllers involved, no mainline driver accepts any of these files. dre's panel firmware is vendor-kernel-only territory.
- **ISA [F cells + honest negative]:** `isa_identified` is EMPTY on 24/24 rows and no disassembly was performed here. The Xtensa attribution for the vpu20 family (#2058) and the Hexagon-adjacent evass container class (#2059) are corpus-level findings that extend to dre's rows only by size/md5-shape identity, not by dre's bytes.

## The two-sided census gap

dre's 24-row family is neither census-complete nor manifest-mirroring. Set comparison against the public LineageOS dre manifest (fetched 2026-11-28):

- **Census-only (no manifest witness) - 13 rows [F]:** the manifest contains NO `tp/133144` entries and NO `vpu20` entries (fetch, this session), so all 12 tp-family rows plus `vpu20_4v.mdt` have no public packaging witness - they can only come from the device's own odm/vendor trees. The census build provenance for these 13 rows is unknown [U], the same extractor-selectivity unknown #1384 recorded for the rfsa half.
- **Manifest-only (no census row) - 30+ files [F manifest cells]:** `goodixfp.b00`-`b07` (8 files), `evass.b01`-`b19` + `evass.mbn` (20 files; manifest sha1s show `evass.b11`-`b18` as zero-byte files - sha1 `da39a3ee...` is the empty-file digest), `unified_kbcs_32.bin` + `unified_kbcs_64.bin` (2), plus the rest of `odm/etc/camera/filters_lut/` (~80 entries, e.g. the cube.rgb.bin LUT set), the `fb_model/` PNG+bin asset set (the manifest's skinmask entries live under fb_model), and `filters_res/` neighbors (`lut_all_points.png`, `overlay_p4_3_weak.png`). dre's three .mdt rows are lone headers of images whose on-device segment sets the manifest proves.
- **The camera section resolves a #1384 open item:** its manifest header reads "Camera - from DE2117_11.C.37" - the dre-native build - so the camera-bin half of #1384's mixed-manifest provenance concern is dre-native [F manifest header]; the rfsa/other halves remain as #1384 recorded them.

## Honest negatives ([OPEN])

- No payload was fetched or analyzed (metadata-only session); every container statement above is the in-repo fleet research applied by md5/size identity, plus DB cells and public file lists. No byte of any of the 24 payloads was opened this session.
- No ISA proof from bytes for any of the 24 rows (`isa_identified` EMPTY 24/24); no disassembly was attempted and no toolchain is claimed.
- The loader/consumer for `vpu20_4v.mdt` and `evass.mdt` on holi is unidentified: 0 kernel-tree hits for both names, and the in-tree video stack is the venus driver, which names no such file [OPEN].
- The goodixfp.mdt 512 + 6,596 decomposition is [I] arithmetic on the manifest's phnum=8 shape; dre's hash-block size has never been measured against #2056's measured bands (6,800-6,952 for the phnum=8 fingerpr class - dre's 6,596 sits below that band, consistent with a different, smaller app, or with the law not extending verbatim [U]).
- The `unified_ksqs.bin` semantics remain [U] per #2053 section 7.1 (the lab's "kernel-sequence queue/scheduler table" reading is [I]); its two `unified_kbcs_*.bin` directory siblings have no census rows at all.
- Which census build the 13 census-only rows came from (extractor selectivity) is unknown [U]; the stock-OxygenOS provenance of the camera identities is likely but unverified [I] (the fleet identity makes any modern OnePlus build carry the same payloads).
- The census identities Nord_CE2 and Nord_CE3 (which OnePlus CE generations they map to) were not re-verified this session; their behavior here is cited from the fleet docs' recorded analyses [F cited, identity caveat].

## What would upgrade this finding

1. Pull `goodixfp.b00`-`b07` and `evass.b01`-`b19` from a DE2117 OTA or TheMuppets vendor tree, sha1-verify against the manifest, and apply the #2056/#2059 phnum laws to dre's three headers - converts the lone-header reading into a complete container census.
2. Run the #2064 four-check FwUp/LIMITIMG validation against dre's 12 tp files and record the embedded build paths - proves the panel fleet container facts on dre's own bytes.
3. Identify the vpu20/evass consumers: string-search the device's vendor .so set and the holi dtsi for the PIL/compatible names that request these images.
4. A parser for `unified_ksqs.bin` - the 25-device, 796,357-B corpus-record sharer is the largest unreduced blob in this family.
5. Reconcile the 13 census-only rows against a stock odm dump to determine extractor selectivity (which directories the census pipeline saw).

## RULE 0 record

- CLAIM posted 2026-11-28T20:54:00Z as the first comment (confirmed first by re-read; no other agent claimed).
- SEARCH (Gate -1) posted 2026-11-28T21:01Z; NO-PRIOR-ART (Gate 0) posted 2026-11-28 (both confirmed by re-read); work started only after both.
- All census numbers are awk/python3 outputs on coverage-matrix.csv at feat/open-device-site c68c02d, this session; all web fetches and searches dated 2026-11-28 with exact queries recorded in the SEARCH/GATE 0 comments; the LineageOS dre manifest and kernel-tree fragments were fetched as public text/paths only. No proprietary payload was fetched, stored or committed - sizes, md5s, public-source quotations and arithmetic derivations only.

Nothing in this document is legal advice; no proprietary payload bytes were fetched, stored or committed.
