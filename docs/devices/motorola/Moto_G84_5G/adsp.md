# motorola Moto_G84_5G (bangkk) - `adsp` family status (44 rows - PRESENT, census-complete; split-PIL audio-DSP image at modem/image plus the six-file bm2n QNN/HTP graph set at vendor/lib/rfsa/adsp; the missing `adsp.b11` is STRUCTURAL on the 2022-2024 mid-tier fleet, not a census gap)

Analysis date: 2026-11-28. Analyst: ZC-1 (issue [#1330](https://github.com/adineo-cmd/open-device/issues/1330)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, feat/open-device-site c870629), `upstream-contribution/blob-database/device-inventory.csv`, LineageOS `android_device_motorola_bangkk` proprietary-files.txt and lineage.dependencies plus `android_device_motorola_sm6375-common` proprietary-files.txt (lineage-22.2 branch, fetched 2026-11-28), TheMuppets `proprietary_vendor_motorola_sm6375-common` tree listing via GitHub API (file paths and sizes only, fetched 2026-11-28), torvalds/linux master `arch/arm64/boot/dts/qcom/sm6375.dtsi`, `drivers/remoteproc/qcom_q6v5_pas.c` (fetched 2026-11-28), linux-firmware WHENCE (git.kernel.org, fetched and grepped 2026-11-28), public spec pages (GSMArena, LineageOS wiki, retail listings via web search 2026-11-28), in-repo family research `research/laptop/qualcomm-adsp-bm2n-container-header.md`, `-fleet.md`, `-fleet-content.md`, `-variant-matrix.md` (2026-11-18) and sibling device docs docs/devices/motorola/Moto_G34_5G/adsp.md (#1294), docs/devices/motorola/Moto_G82_5G/cdsp.md (#1324), docs/devices/motorola/Moto_G52/adsp.md, docs/devices/motorola/Moto_G30/adsp.md. No device payload was fetched or committed; no binary was parsed beyond what the cited in-repo research already measured. Every number is command output or a recorded fetch; sums re-verified with python3 this session.

**Verdict: the `adsp` family is PRESENT on Moto_G84_5G and the census is COMPLETE - 44 rows, 24,025,978 B, 44 distinct md5s, all db_type=MODEM, priority P3, in two containers.** Container (a), 38 rows at `motorola/bangkk/modem/image`, is the signed split-PIL audio-DSP (ADSP) firmware image in Qualcomm's split-ELF convention: `adsp.mdt` 9,500 B + 34 segment files `adsp.b00`-`adsp.b34` (15,141,899 B together) + the 3-file servreg manifest trio (`adspr.jsn`, `adsps.jsn`, `adspua.jsn`, 1,363 B together). The b00-b34 range has exactly one gap, `adsp.b11`, and that gap is **structural, not a census gap**: the derived ELF has e_phnum 36 (b00 = 52 + 36 x 32 exactly), and the shipped set {b00..b34} minus exactly one index requires a file-less program header 11 - the same two-BSS-only-phdr pattern proven against the public linux-firmware QCM2290 build in #1258 and fleet-proven in #1294, whose 11-device mid-tier sweep explicitly includes Moto_G84_5G and is re-verified at the current commit here. Container (b), 6 rows at `motorola/bangkk/vendor/lib/rfsa/adsp` (`bm2n06/08/12/13/14/15.bin`, 8,873,216 B), is the SM6375-tree six-file set of the corpus-wide `bm2nXX` fleet: serialized QNN/HTP neural-network graph payloads delivered over FastRPC, **not modem code** despite the MODEM db_type (in-repo content research, cited below). The rfsa half is proven 6/6 complete against the public LineageOS sm6375-common packaging manifest that bangkk's device tree depends on, and the public TheMuppets vendor tree carries all six files at exactly the census byte sizes.

## Device identity

| fact | value | source |
|---|---|---|
| model | Motorola Moto G84 5G, XT2347 (XT2347-1/-2) | public spec pages and retail listings (GSMArena, LineageOS wiki, eBay/Whirlpool listings; fetched via web search 2026-11-28) [F, secondary] |
| codename | `bangkk` (db_path, LineageOS wiki, device tree agree) | `device-inventory.csv` [F]; wiki.lineageos.org/devices/bangkk (fetched 2026-11-28) [F] |
| SoC | Qualcomm **SM6375 Snapdragon 695 5G** (6 nm), Kryo 660, Adreno 619 | inventory cell [F]; public spec pages (2026-11-28) [F]. **The inventory SoC cell is CORRECT for this device** - unlike the known-wrong dubai/tundra cells. Decisive structural evidence: `android_device_motorola_bangkk/lineage.dependencies` lists exactly one dependency, `android_device_motorola_sm6375-common` (fetched 2026-11-28) [F] |
| DSP | Hexagon 686 (spec listings for SM6375); architecture v68/v69 SDK target generation | public spec listings (2026-11-28) [F, secondary]; QAIRT SDK target mapping [I] |
| released | inventory `released_year` cell EMPTY (data hygiene); public pages: released September 2023 | device-inventory.csv [F]; public spec pages (2026-11-28) [F] |
| stock build | `bangkk_g V1TC35H.88-16` | LineageOS bangkk proprietary-files.txt header "All unpinned blobs are extracted from bangkk_g V1TC35H.88-16" (fetched 2026-11-28) [F]; independently corroborated by a public build-info document for the same build string (Scribd, via web search 2026-11-28) [F, secondary] |
| census scope | 345 rows in 9 families (wifi 99, other 61, tz 50, modem 47, adsp 44, bt 14, cdsp 12, gpu 10, boot 8; sum 345 = inventory `blob_rows_devices_sql`) | coverage-matrix.csv + device-inventory.csv [F] |
| priority | P3 | coverage-matrix.csv, all 44 adsp rows [F] |

Inventory flags for the lead: (a) `released_year` EMPTY for bangkk [F]; (b) `extract_status_22.2` = "fails" [F]; (c) `in_count_csv` = n with `count_csv_total` EMPTY - no per-family count-drift cell exists for this device (unlike fogos' 37-vs-44 drift flagged in #1294), so the 44-row census is witnessed only by the coverage matrix [F cells]; (d) re-citing corpus cells already flagged in #1240/#1294: Nord_CE3's cell carries a leading mojibake byte and OnePlus_7 is labeled "MSM8998 Snapdragon 835" but is SM8150 per public specs; (e) new observation, no action required: three bm2n sharers carry the known-EMPTY soc cells (G_Stylus_5G-2-2022, Moto_G_Stylus_5G, OnePlus_9 - #1294 already public-identified Moto_G_5G_2024 as SM4375-correct and Moto_G_Stylus_5G as generation-ambiguous) [F cells].

## Census evidence [F]

All 44 adsp rows: `blob_subfamily` empty, `sha256_if_listed` empty, `isa_identified` empty, `interface_documented=n`, db_type `MODEM`, priority P3 (single `uniq -c` line `44 |||n|P3`, this session); 44 distinct md5s and 44 distinct filenames (no internal duplication). db_type=MODEM is genuinely accurate for the image half - it ships in the modem partition (below) - and is a path artifact for the rfsa half (see the bm2n section).

| container | rows | bytes | db_path |
|---|---|---|---|
| split-PIL firmware (`adsp.mdt` + 34 `adsp.bNN`, b00-b34 minus b11) | 35 | 15,151,399 | `motorola/bangkk/modem/image` |
| servreg manifest trio (`adspr.jsn`, `adsps.jsn`, `adspua.jsn`) | 3 | 1,363 | `motorola/bangkk/modem/image` |
| bm2n QNN/HTP graph set (`bm2n06/08/12/13/14/15.bin`) | 6 | 8,873,216 | `motorola/bangkk/vendor/lib/rfsa/adsp` |
| total | 44 | 24,025,978 | - |

Verified decomposition: 9,500 (mdt) + 15,141,899 (34 bNN) + 1,363 (3 jsn: 403+405+555) = 15,152,762 image half; 15,152,762 + 8,873,216 (6 bm2n) = 24,025,978 (python, this session). The image half is 63.07% of family bytes, the rfsa half 36.93%. The rfsa path carries NO other census family for bangkk - exactly 6 rows, all adsp (awk, this session). Min segment 140 B (`adsp.b24`), max 6,620,348 B (`adsp.b25`, 27.55% of family bytes). The whole G84 census sits at 9 db_paths; `modem/image` is the largest with 283 rows across families, of which these 38 are adsp (awk, this session).

### Shell and manifest files (4)

| file | bytes | md5 | distinct devices sharing md5 |
|---|---|---|---|
| adsp.mdt | 9,500 | `0b616b129c2e89a5da1da5987c4366db` | 1 (Moto_G84_5G only) |
| adspr.jsn | 403 | `40d6edf129dec063ca3fe6cb6837488f` | 30 |
| adsps.jsn | 405 | `c7253d84bff46e4cf5cb0585e9a851c5` | 24 |
| adspua.jsn | 555 | `d0bd5030a03f631c9af5060a5645d02e` | 30 |

The jsn trio bytes are the exact identities #1258/#1240 byte-verified against the public linux-firmware files `qcom/qcm2290/{adspr,adsps,adspua}.jsn` (WHENCE lines 7435-7437; line numbers re-confirmed by fetch 2026-11-28) and schema-verified in #1294: sr_version 1.1.1, sr_domain {soc "msm", domain "adsp", qmi_instance_id 74}, subdomains adspr = root_pd, adsps = sensor_pd, adspua = audio_pd; adspua additionally declares the avs/audio service. Stock Android's proprietary `pd-mapper-svc` parses these files at boot (public boot logs; recorded at Gate 0 of #1294) - the schema is public-adjacent prior art, the files themselves are fleet-generic, not device RE targets. The counts here (30/24/30) are one device higher than #1294's (29/23/29 at 1edfc16): the corpus gained bangkk itself between the two sessions; the identities are unchanged (python, this session).

### Segment files (34; b00-b34 minus b11)

`devices` = distinct corpus devices carrying that byte identity (md5 sweep over all 33,917 rows, python this session):

| file | bytes | md5 | devices |
|---|---|---|---|
| adsp.b00 | 1,204 | `d3c2ee4e91644f650b6cdab38d90fb50` | 1 |
| adsp.b01 | 8,296 | `4d055a9221ae782a9a90cf33b533590b` | 1 |
| adsp.b02 | 85,800 | `a2e8f4fe0e4797391902b28bffedc3bb` | 1 |
| adsp.b03 | 387,456 | `ad83fa348862d70348d86294f72edd39` | 1 |
| adsp.b04 | 1,821,388 | `32580a2e794dd2cfaee9a37629197b6a` | 1 |
| adsp.b05 | 2,230,204 | `e030970bca6af7b3241790a11f3ec6cc` | 1 |
| adsp.b06 | 3,000 | `b26980013da673b62dbecb34aa3840c2` | 2 (Moto_G34_5G, Moto_G84_5G) |
| adsp.b07 | 17,512 | `94ff7f4ee78b886f895853b693282f95` | 7 (Edge_30_Neo, G_Stylus_5G-2-2022, G34, G82, G84, G_5G_2024, G_Stylus_5G) |
| adsp.b08 | 28,620 | `3dad7dfa25fefaa22a20d3962e6a7348` | 6 (Edge_30_Neo, G_Stylus_5G-2-2022, G34, G82, G84, G_5G_2024) |
| adsp.b09 | 4,868 | `70fd518a2cf079eaab03785965cee344` | 3 (G34, G84, G_5G_2024) |
| adsp.b10 | 260 | `1fba82ad4830c8c9752ce6d26eadf424` | 11 (the entire shape fleet below) |
| adsp.b12 | 61,760 | `0057287ae52cdc18bd44b20ec0ff3da4` | 1 |
| adsp.b13 | 72,456 | `cc0b4ec57c239b3204d1bdf238fd7ae0` | 1 |
| adsp.b14 | 757,760 | `31e5837d8c6a33617b06f406bbafb155` | 1 |
| adsp.b15 | 1,329,180 | `53a2ed478fb157bf8edd098fe93533b4` | 1 |
| adsp.b16 | 24,580 | `f5af6a8aaf929bde49b065336f641788` | 1 |
| adsp.b17 | 10,366 | `aa5f4b9d6415eec318acdf1cc03f8a9f` | 2 (G82, G84) |
| adsp.b18 | 10,616 | `44f441823cb8cae5058006f94fffcb92` | 7 (Edge_30_Neo, G_Stylus_5G-2-2022, G34, G82, G84, G_5G_2024, G_Stylus_5G) |
| adsp.b19 | 3,862 | `3fe0af271e5ab87b1ab447da860a035e` | 1 |
| adsp.b20 | 16,952 | `b64d3e355826e674919466d27fc7b9a6` | 1 |
| adsp.b21 | 50,148 | `d290fa273a1ca6de58015c42b2fec844` | 1 |
| adsp.b22 | 234,400 | `c4c4cc1039defa3f6a3c572f04028974` | 1 |
| adsp.b23 | 185,304 | `75263a0a90c05a8ba5add30565d22ad4` | 1 |
| adsp.b24 | 140 | `76305a1cd3312ec1eaba3fc861c6e943` | 1 |
| adsp.b25 | 6,620,348 | `5dcd8ef18ba11523e00d68ebcea86467` | 1 |
| adsp.b26 | 288,504 | `6b8551a573e282812575cada163af453` | 1 |
| adsp.b27 | 3,032 | `2d1bc9721add6edea7b1c46be793307b` | 1 |
| adsp.b28 | 17,544 | `8ce835965a5028cbf900142cdab3e6c3` | 4 (Edge_30_Neo, G34, G84, G_5G_2024) |
| adsp.b29 | 491,520 | `dfc9e8c7bd3d50f404d6f0b6ada20b0c` | 6 (Edge_30_Neo, G34, G82, G84, G_5G_2024, G_Stylus_5G) |
| adsp.b30 | 17,913 | `0f05f67796f4023c1e23cdea20d85659` | 4 (Edge_30_Neo, G34, G84, G_5G_2024) |
| adsp.b31 | 4,628 | `a74525490cfb1ab04ff9ae8869a36a34` | 6 (Edge_30_Neo, G34, G82, G84, G_5G_2024, G_Stylus_5G) |
| adsp.b32 | 659 | `79cf6aa1363e4c489d6e9ee88ae23410` | 4 (Edge_30_Neo, G34, G84, G_5G_2024) |
| adsp.b33 | 62,279 | `1165303da1115d74dc2be2052aa7801d` | 1 |
| adsp.b34 | 289,340 | `a33356927e3e8d1792a983c65206a7ce` | 1 |

23 of 38 image rows (the mdt + 22 segments) are Moto_G84_5G-exclusive corpus-wide - device-signed firmware is not shared; only the generic manifests and 12 small low/high-index segments of the mid-tier fleet (b06/b07/b08/b09/b10/b17/b18/b28/b29/b30/b31/b32) cross device boundaries [F].

### bm2n rfsa files (6)

| file | bytes | md5 | distinct devices carrying identity |
|---|---|---|---|
| bm2n06.bin | 864,824 | `9010bb1a7c08222a058aaef7edd938c6` | 25 |
| bm2n08.bin | 3,091,896 | `1275a2d212e5bccce734d3055ff10156` | 25 |
| bm2n12.bin | 2,623,528 | `5c86c8fcc7451f51e11d38276253aac8` | 26 |
| bm2n13.bin | 1,106,944 | `bf635d9084b54633526f9ad8a84d299b` | 25 |
| bm2n14.bin | 103,168 | `805176afaae27821520b79647fa5d498` | 26 |
| bm2n15.bin | 1,082,856 | `2ce8163cda60f33cbf2b50f03a3d0ea1` | 26 |

These are exactly the six canonical identities of the in-repo bm2n primary fleet table (`qualcomm-adsp-bm2n-container-header.md` section 1, "DB devices 25/25/26/25/26/26" - consistent with the sweep above; python, this session). Sharers' SoC cells span SM4350/SM4375/SM6375 (9 devices)/SM7250/SM7325(-AE)/SM8250/SM8350(-AC)/QCM6490 plus 3 empty cells (awk/python, this session) across Motorola, OnePlus, Sony, Realme, Fairphone, Nothing - the established 25-26-device leverage set of the variant matrix, which already listed Moto_G84_5G.

## Container layout - derived from two exact arithmetic laws

All arithmetic python-verified this session; the split-ELF convention is public (torvalds/linux `drivers/soc/qcom/mdt_loader.c`).

- **Law 1: `adsp.b00` = 1,204 = 52 + 36 x 32.** A little-endian ELF32 header is 52 B and each program header entry 32 B; program header 0 in Qualcomm split-ELF images is a self-referential segment holding the header table itself (public anchor: the linux-firmware QCM2290 build parsed in #1258 has phdr 0 = 52 + 30 x 32 with e_phnum 30). So **bangkk's ADSP ELF has e_phnum = 36** [F arithmetic + public anchor].
- **Law 2: mdt = b00 + b01 exactly: 1,204 + 8,296 = 9,500.** The mdt retains the header table (phdr 0) plus the hash/metadata segment (phdr 1); the kernel mdt loader reads the header from the mdt and the hash table from the mdt itself (`mdt_loader.c`; fetched 2026-11-28) [F].
- The loader names split segments `b%02d` by **program-header index** (`mdt_loader.c`) and requests them only for PT_LOAD headers with `p_filesz > 0` [F].
- **Shipped-set model [I]:** with e_phnum 36, indices 0..35; phdr 35 (last) is the generational trailing BSS (QCM2290 witness: phdr 29 = p_filesz 0, p_memsz 3,575,808) so no b35 file; the shipped set is {b00..b34} (35 slots) and the census holds 34 - exactly one interior file-less phdr, index 11. **Boot-time request set [I]:** applying the loader rules, the kernel at boot would fetch `adsp.b02`-`adsp.b34` minus b11 (32 files) - phdr 0 rides in the mdt and phdr 1 is the hash segment; b00/b01 exist on the device filesystem because Motorola's packaging tool dumps every file-backed segment, but are not fetched at boot.

## The b11 absence is STRUCTURAL, not a census gap

Four independent lines of evidence, all command-verified:

1. **Public generational witness [F, from #1258/#1294]:** the public QCM2290 (SM4250-generation) ADSP build `qcom/qcm2290/adsp.mbn` has program header 11 with p_filesz 0 (BSS-only) AND a file-less trailing phdr - exactly the two-BSS pattern the bangkk size laws require. A filesz-0 PT_LOAD produces no `.bNN` file (loader rule, `mdt_loader.c`). [I] the bangkk build follows the same generational layout (its own mdt bytes are not in the corpus; linux-firmware ships NO SM6375 adsp build - WHENCE grep for sm6375 returned zero entries, fetched 2026-11-28).
2. **Corpus fleet sweep [F]:** every corpus device with the mid-tier 2022-2024 shape skips **exactly** b11 with identical spans - 11 devices hold 44 adsp rows, 34 segments spanning b00..b34 (python, this session): Moto_G34_5G, Moto_G82_5G, **Moto_G84_5G**, Edge_30_Neo, G_Stylus_5G-2-2022, Moto_G_5G_2024, Moto_G_Stylus_5G, Nord_CE2, Nord_CE3, Realme_9_Pro, Realme_10_Pro - the identical list #1294 recorded. Public identities on the Moto members: G34 = SM6375 [F], G84 = SM6375 (GSMArena primary; this session's identity verification) [F], G Stylus 5G (2022) = SM6375 [F], G 5G (2024) = **SM4375** [F - the corpus cell is CORRECT], G Stylus 5G (2023) = **SM6450** [F - the corpus device `Moto_G_Stylus_5G` is generation-ambiguous; shape matches either way]. The fleet therefore spans SM4375/SM6375/SM6450-class Moto builds and SM6375 OnePlus/Realme builds - one generation of Qualcomm mid-tier packaging, not one SoC.
3. **Contrast cohort [F]:** 37 corpus devices census `adsp.b11`/`adsp2.b11` at the current commit (python, this session: 35 with `adsp.b11` + 2 with `adsp2.b11` - Nord_4 and Poco_F5) - flagship-class/older-generation builds (SM8150/SM8250/SM8350/SM8475/SM8550, SM7250, SM7325-AE, MSM8998, QCM6490) plus devices with empty soc cells publicly of 7xxx/8xxx class [I]. Mi_A3 (SD665-class, 2019 build) also censuses b11 - so the skip is a firmware-generation property, not strictly a SoC one. Inside the mid-tier cohort there is no counter-example: 0 of 11 shape-fleet devices have b11, FP4 (SM7225 cell) also skips b11 with a 33-segment b00..b33 image, and #1258 already proved 10/10 bengal Moto devices skip b11 with a different phnum - the cross-OEM uniformity (Motorola + OnePlus + Realme) rules out a Moto-extractor artifact.
4. **Shell-size clusters [F]:** all 11 fleet devices carry b00 = 1,204 B (e_phnum 36 for all), b10 = 260 B byte-identical, and byte-identical jsn trio md5s; two shell clusters exist - Moto mdt 9,500 / b01 8,296 (G34, G82, G84, Edge_30_Neo, G_5G_2024 - bangkk's own mdt 9,500 / b00 1,204 / b01 8,296 verified this session) vs OnePlus+Realme mdt 9,348 / b01 8,144 (Nord_CE2, Nord_CE3, Realme_9_Pro, Realme_10_Pro) (python, this session; cluster membership re-cited from #1294). The 260-B `adsp.b10` is byte-identical across all 11 - a fleet marker segment.

Conclusion: the 34-segment census is the complete shipped file set; there is no missing b11 to find. #1294 proved this pattern for the same fleet including bangkk; this document re-verifies the sweep at the current commit (c870629) and extends it with bangkk's own row-level md5 analysis.

## Cross-corpus facts

- **Shape-fleet payload sharing:** bangkk's b07/b08/b18 (17,512 / 28,620 / 10,616 B) are byte-identical across 7 Moto members of the fleet (incl. G_5G_2024 on SM4375 - cross-SoC code sharing within one Motorola packaging generation [I]); b29/b31 across 6; b28/b30/b32 across 4; b09 across 3 (G34, G84, G_5G_2024); b06 across 2 (G34+G84); b17 across 2 (G82+G84 only - a pair-specific identity inside the fleet). No bangkk image-half byte is shared with any non-fleet device [F].
- **Sibling G82 contrast [F]:** G82 (hawao) and G84 (bangkk) share exactly 16 of their 44 adsp rows (python, this session): the 6 bm2n identities, the 3 jsn manifests, and 7 fleet segments (b07/b08/b10/b17/b18/b29/b31). The other 31 image rows differ byte-wise - including same-size-different-bytes slots (mdt, b00-b05, b12-b14, b16, b21, b24, b33, b34 are the 15 slots where fogos and bangkk also match sizes but not md5s; bangkk's b17/b19 are 1 B smaller than fogos', 10,366/3,862 vs 10,367/3,863) - device-signed builds of one packaging generation [I].
- **Packaging [F]:** the LineageOS `android_device_motorola_sm6375-common` manifest (fetched 2026-11-28) packages, under its "# ADSP modules" block, exactly `vendor/lib/rfsa/adsp/bm2n06/08/12/13/14/15.bin` - 6 of 23 rfsa/adsp entries, the other 17 being `.so` DSP shared objects (not census adsp family); the bangkk device-tree manifest packages NO rfsa/adsp file at all (only `vendor/etc/acdbdata/adsp_avs_config.acdb`), and bangkk's `lineage.dependencies` pulls in sm6375-common. The split-PIL image ships in the modem partition and is extracted from there, matching the census db_path 1:1 and making the census the only completeness witness for the image half - while the rfsa half is independently witnessed 6/6 by the public manifest.
- **Public byte witness [F, fetched 2026-11-28]:** TheMuppets `proprietary_vendor_motorola_sm6375-common` (lineage-22.2) git tree listing via GitHub API carries all six bm2n files under `proprietary/vendor/lib/rfsa/adsp/` at exactly the census sizes - bm2n06 864,824 / bm2n08 3,091,896 / bm2n12 2,623,528 / bm2n13 1,106,944 / bm2n14 103,168 / bm2n15 1,082,856 B. The manifest header names the fogos build (`fogos_g V1UGS35H.75-14-13-1`); the tree serves bangkk's build via the sm6375-common dependency; bangkk's own stock build string is `bangkk_g V1TC35H.88-16` [F].
- **Sony contrast [I, re-cited from #1294]:** the SM6375 Sony devices in the corpus (Xperia_10_IV, Xperia_10_V, Xperia_5_III) census bm2n rows ONLY (the 6-file rfsa set) with zero modem/image rows - a census-scope difference (their modem partitions are not in the extraction corpus), not a structural absence; the same 6 bm2n identities on both OEMs show the rfsa payloads are platform-common while the signed image is per-device.

## The bm2n half - what the six files are

The in-repo fleet research (all [F], MEASURED PAYLOADS, 2026-11-18) applies to bangkk's six files because their md5s are the canonical fleet identities:

- **Container [F]:** little-endian load-header + segment table, validated 48/48 - magic `0xfa0000fa` at 0x14, build-id 7 ASCII chars + NUL at 0x0c with length prefix at 0x08, load base at 0x00/0x1c (one of 0x200000/0x400000/0x800000), segment count at 0x20, segment table at 0x24, terminator `((~n & 0xffff) << 16) | n`; addresses are LOAD addresses, not file offsets. bangkk's `bm2n13.bin` (build-id `5371806`, 3 segments, terminator `0xfffc0003`) is the section-1 worked example of that document.
- **Content [F]:** serialized QNN/HTP neural-network graph payloads - record tag `TENSOR_MAGIC 0x1337beef` from public `QNN/HTP/core/tensor.h:100`, prologue RTTI name `14ConcreteTensorIN5Tdefs10QuantUint8EE`, `hnnx`-namespaced operator classes, one fleet member a standard HTP pickle (`0x7309F72B`); entropy 3.5-7.6 bits/byte (structured, not encrypted). Per-file facts for the six: bm2n06 build-id `4bd22b0`, N=2, 781 records; bm2n08 `32da3bd`, N=3, 1,227; bm2n12 `2c855d1`, N=3, 17,241; bm2n13 `5371806`, N=3; bm2n14 `2a8527c`, N=2, 885; bm2n15 `5371806`, N=3, 4,348.
- **Delivery [F]:** runtime FastRPC, not boot PIL - `vendor/lib/rfsa/adsp` is the FastRPC ADSP-domain path (`ADSP_DOMAIN_ID (0)` in `drivers/misc/fastrpc.c:31`); the MODEM db_type is a corpus labeling artifact of the adsp family, established for diting in the Mi_12T_Pro doc and holding here by identity.
- Parser and 86-test suite: `implementations/adsp-fleet/` (in-repo).

## Interface and ISA facts

- **Mainline support state [F]:** torvalds/linux `sm6375.dtsi` (fetched 2026-11-28) declares `pil_adsp_mem: pil-adsp@86700000` with `reg = <0 0x86700000 0 0x2000000>` = 33,554,432 B (32 MiB), `no-map` (lines 580-583); `remoteproc_adsp: remoteproc@a400000`, compatible `qcom,sm6375-adsp-pas`, `memory-region = <&pil_adsp_mem>`, glink edge label "lpass", power-domains SM6375_VDD_LPI_CX/MX (lines 1567-1603); `qcom_q6v5_pas.c` line 2051 registers `{ .compatible = "qcom,sm6375-adsp-pas", .data = &sm6350_adsp_resource }` (resource struct line 1135, `.pas_id = 4` line 1154). Mainline sm6375.dtsi has NO fastrpc node (grep count 0, fetched 2026-11-28); 32 MiB carve-out fits the 14.45 MiB image half with headroom [I].
- **Firmware location [I]:** with modem-partition shipping, a booted stock device exposes the image under the firmware mount of the modem partition (`image/adsp.*`), which is what the extraction corpus recorded as `motorola/bangkk/modem/image`; the exact firmware-name string in bangkk's non-public vendor DT is unconfirmed. The plain `adsp` naming (vs bengal's `adsp2`) matches the per-build packaging choice documented in #1258, and matches mainline's default `adsp` fw name for the PAS driver [I].
- **ISA [F + honest negative]:** SM6375's DSP is Hexagon 686 per public spec listings (2026-11-28); Hexagon QDSP6 as the ELF machine type is attested by the public QCM2290 sibling build's e_machine 164 (#1258 parse). The corpus records `isa_identified` EMPTY and `interface_documented=n` on all 44 rows - the segments are honestly un-RE'd here; no disassembly was performed. By size alone the likely code/resource-bearing segments are b25 (6,620,348 B, 27.55% of family), b05 (2,230,204), b04 (1,821,388), b15 (1,329,180) and b14 (757,760) - together 12,758,880 B = 53.10% of family bytes [I - no disassembly performed].

## Honest negatives ([OPEN])

- No payload of this device was fetched or analyzed (metadata-only; the 38 device-signed image files exist in the corpus as hashes only; the 6 bm2n identities are covered by the in-repo fleet research's own payload work, not re-fetched here).
- The bangkk phdr-level facts (e_phnum 36; phdr 11 BSS-only; phdr 35 trailing BSS) are derived from two exact size laws plus fleet uniformity plus the public generational witness - not from bangkk's own mdt bytes. A program-header dump of the real `adsp.mdt` (9,500 B) remains the direct proof and is [OPEN].
- No Hexagon ISA proof: no segment was disassembled; Hexagon 686 / v68-v69 generation is from spec pages and SDK targets, not from the blobs.
- Record-level semantics of the bm2n graphs (record payload semantics, segment `kind` values, window field, prologue scalars) remain [OPEN] per the in-repo fleet research.
- Which Moto board DT string boots this image on bangkk (mainline PAS default is `adsp`; bangkk's vendor DT unverified) is [OPEN].
- The 1-B size drift between fleet builds on identical slots (bangkk b17 10,366 vs fogos 10,367; b19 3,862 vs 3,863) is unexplained [OPEN] - signing-table or padding delta, not derived from bytes here.
- Whether bangkk's stock build V1TC35H.88-16 ships any rfsa/adsp content beyond the 23-entry sm6375-common set (6 bm2n + 17 .so) is unverified against a bangkk-native public tree; the census holds none and the sm6375-common tree witnesses the six [OPEN].
- `Nord_CE2` corpus identity (retail Nord CE 2 is Dimensity 900; SM6375 device is CE 2 Lite) and `Moto_G_Stylus_5G` generation (2022 = SM6375 vs 2023 = SM6450) remain unresolved from #1294 [OPEN] - shape analysis is unaffected.

## What would upgrade this finding

1. Extract the stock modem partition (fastboot image or OTA payload of V1TC35H.88-16), byte-verify all 38 image-row md5s, and dump the ELF program headers of `adsp.mdt` (9,500 B): expect e_phnum 36, phdr 11 with p_filesz 0, phdr 35 with p_filesz 0, phdr 1 as the hash segment - that would convert the structural-b11 [I] into a direct [F].
2. Disassemble b25/b05/b04/b15 with a public Hexagon toolchain (Ghidra Hexagon module or a Capstone fork) and record the Hexagon ISA revision - fills `isa_identified` for the image half.
3. Diff bangkk's b25/b05 against the fogos and G82 builds (the largest diverging segments: b25 6,620,348 vs fogos' 6,774,696, delta -154,348 B; b15 delta -57,792 B) to map which ADSP code is shared across the Moto mid-tier generation vs per-device.
4. Trace the bm2n graph set's runtime consumer on SM6375 (which vendor service loads `bm2nXX.bin` via FastRPC - QNN runtime session cache) and diff against the SM8475 diting set documented in the Mi_12T_Pro doc.
5. Obtain a bangkk-native public vendor manifest or dump to confirm the rfsa/adsp set for V1TC35H.88-16 independently of the fogos-headed sm6375-common tree.

## RULE 0 record

- CLAIM posted 2026-11-28T17:37:40Z as the first comment (confirmed first by re-read at 17:37:45Z; no other agent claimed).
- SEARCH (Gate -1) and GATE 0/DELTA posted 2026-11-28; work started only after both.
- All census numbers are awk/python outputs on coverage-matrix.csv at feat/open-device-site c870629, this session; all web fetches and web searches dated 2026-11-28 with queries recorded in the SEARCH/GATE 0 comments; the LineageOS manifests, TheMuppets tree metadata (GitHub API paths/sizes only), torvalds sources and WHENCE were fetched as public text/metadata only. No proprietary payload was fetched, stored or committed - sizes, md5s, public-source quotations and arithmetic derivations only.

Nothing in this document is legal advice; no proprietary payload bytes were fetched, stored or committed.
