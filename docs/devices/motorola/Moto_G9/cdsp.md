# motorola Moto_G9 - `cdsp` family status (11 rows)

Analysis date: 2026-11-28/29 UTC. Analyst: ZC-1 (issue [#1342](https://github.com/adineo-cmd/open-device/issues/1342)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, feat/open-device-site 744d438), `upstream-contribution/blob-database/device-inventory.csv`, torvalds/linux master `sm6115.dtsi`/`sm4250.dtsi` (fetched 2026-11-28), LineageOS wiki `guamp` hub + variant1/variant2 pages (fetched 2026-11-28), GSMArena Moto G9 Play page (fetched 2026-11-28), GitHub code searches (2026-11-28), linux-firmware WHENCE facts cited from sibling issue [#1252](https://github.com/adineo-cmd/open-device/issues/1252) (recorded fetch 2026-11-21). Evidence classes: [F] fact (command output or recorded fetch) / [I] inference (labeled). No payloads fetched.

**Verdict: the cdsp family is PRESENT and structurally complete on guamp** - 11 rows, 2,977,539 B total: one full Qualcomm split-PIL CDSP container (cdsp.mdt + 9 payload segments b00..b06, b08, b10; b07/b09/b11 absent) plus the cdspr.jsn FastRPC resource manifest, all packaged in the modem image directory (`motorola/guamp/modem/image`). 3 of 11 md5s are corpus-unique to guamp (mdt, b01, b05); the other 8 are shared with the SD662-era Moto fleet - guamp is the anchor build whose b02/b03/b08 the bathena/cebu/borneo siblings byte-share. The CDSP subsystem is mainline-attested and wired into the device kernel driver stack. This is presence, not a census gap.

## Device identity

| fact | value | source |
|---|---|---|
| model | Motorola Moto G9 Play (XT2083-1/-3/-5/-6/-7); same hardware sold as Moto G9 (XT2083-3, India) and Lenovo K12 Note | LineageOS wiki `guamp` hub and variant pages, variant names "moto g9 play", "moto g9", "K12 Note" (fetched 2026-11-28) [F] |
| codename | `guamp` | `device-inventory.csv` [F]; official [LineageOS/android_device_motorola_guamp](https://github.com/LineageOS/android_device_motorola_guamp) covers moto g9 play / moto g9 / K12 Note (fetched 2026-11-28) [F]. Inventory codename cell is CORRECT - codename traps are common in this corpus (playbook: rhodep/gta4xl) |
| SoC | Qualcomm **SM6115 Snapdragon 662** (Kryo 260 octa-core, Adreno 610) | LineageOS wiki variant pages, exact string "Qualcomm SM6115 Snapdragon 662" on both (fetched 2026-11-28) [F]; GSMArena "Qualcomm Snapdragon 662" (fetched 2026-11-28) [F]. Inventory SoC cell is **EMPTY - correction for the lead** (already flagged in #1252 line 72, re-verified today with fresh fetches). Corpus-internal corroboration: guamp's `bdwlan_guamna_ipa.bin` (26,328 B, md5 `1ddd3ff4ef040a6aaca808bede8a1aac`) is byte-identical with the SM6115-attested group (bathena, caprip, borneo, cebu) while the SM4250 pair (guam, capri) carries md5 `6120f9789b6abfb764029de9d1f44141` - the WLAN blob flavors split along the SoC line and guamp sits in the SM6115 group [I] |
| release | August 2020; ship build generation Android 10 | LineageOS wiki "Released: August 2020" (fetched 2026-11-28) [F]; GSMArena "Announced Aug 2020" (2026-11-28) [F]; the ship-OS generation read from the cdsp grammar below is [I] |
| census scope | 224 rows, 9 families, priority P3, extract status "fails", 561,128,588 B total | `device-inventory.csv` [F] |
| platform family | Trinket: mainline `sm4250.dtsi` is a thin overlay that `#include`s `sm6115.dtsi` | torvalds/linux master (fetched 2026-11-28) [F] |

Family histogram [F]: adsp 39, boot 9, bt 11, cdsp 11, gpu 14, modem 43, other 52, tz 5, wifi 40 - sums to 224 (verified with python3 before writing).

## Row decomposition [F]

```
awk -F, '$1=="Moto_G9" && $4=="cdsp"{print $6" "$7" "$8" "$13" "$14}' upstream-contribution/blob-database/coverage-matrix.csv
```

11 rows, one component set, all `db_path = motorola/guamp/modem/image`, all priority P3:

| file | bytes | md5 (upstream DB) | db_type |
|---|---:|---|---|
| cdspr.jsn | 403 | `f2bd80d5f0b19b5b0d36d28383948149` | UNKNOWN |
| cdsp.mdt | 7,580 | `1c8accbb1659e90c88b56a76aac574a3` | COMPUTE |
| cdsp.b00 | 436 | `074aa5ca1131ff3432b56bf82e472f7a` | COMPUTE |
| cdsp.b01 | 7,144 | `a6b45d77aee6bd9f5a6b27334d740ee7` | COMPUTE |
| cdsp.b02 | 234,904 | `24b6c8b61df97ca19330d8f642c6ae42` | COMPUTE |
| cdsp.b03 | 106,620 | `c53d62d49c6d60ebd4cd9c998198023d` | COMPUTE |
| cdsp.b04 | 1,068 | `c69dd780be80b22abce11cec49f37903` | COMPUTE |
| cdsp.b05 | 2,443,100 | `7e9003213b9cae5b2a29a804fb68b429` | COMPUTE |
| cdsp.b06 | 22,896 | `bd93fc24037ea5480d7d1ea9d5039245` | COMPUTE |
| cdsp.b08 | 94,488 | `7ff84e8c6fbad7ff2354fc52d867d58e` | COMPUTE |
| cdsp.b10 | 58,900 | `063e55ea48ffe7baaab4d35b829c7926` | COMPUTE |

Structure law [F]: one split-PIL set = mdt + 9 payload segments (b00..b06 contiguous, then b08, b10; **b07, b09, b11 are absent** - a strict name match over the whole device returns 0 cdsp rows for those three names). This is the standard Qualcomm ELF-less split grammar: the .mdt carries the ELF program headers, each .bNN is one raw loadable segment [I, corpus-established in #1252 and `research/fleet/dsp-tz-map.md`]. `cdspr.jsn` is the FastRPC user-PD resource manifest [I]: the qualcomm/fastrpc repository documents the exact "10 split PIL + cdspr.jsn + 21 DSP libs" bundle grammar ([fastrpc issue 400](https://github.com/qualcomm/fastrpc/issues/400), accessed 2026-11-28), and linux-firmware co-ships `cdspr.jsn` beside `cdsp.mbn` for sibling platforms (WHENCE lines 7452/7494/7507/7523, recorded fetch 2026-11-21 in #1252) [F].

The b07/b09/b11 absence is a build property, not a census-recording gap [I, with evidence]: `cdsp.b07` exists on 30 corpus devices and `cdsp.b09`+`cdsp.b11` on 49 (the Android-11-era grammar - Moto_G30 and Pro_1X carry b09 280 B + b11 58,900 B with b10 absent); on guamp itself the split grammar produces those same indices for sibling subsystems in the same directory - adsp has .b07/.b09 among its 35 bNN names, modem has .b07/.b09/.b11 among its 27, and venus.b07/b09 + bdwlan.b07/b09 rows exist in other families [F]. The census records split segments exhaustively where they ship, so what is missing is what Motorola shipped, matching the Android-10-era 11-row grammar of the guam/capri/cebu/borneo/bathena cohort (#1252) [I].

Sum checks [F, python3-verified]: all 11 rows = 2,977,539 B; the 10 COMPUTE rows = 2,977,136 B; the 9 payload segments alone = 2,969,556 B; largest segment b05 = 2,443,100 B = 82.3% of payload bytes. No b07/b09/b11 rows exist anywhere under the device's cdsp family [F].

## Cross-corpus md5-sharing facts [F]

Corpus context [F]: 63 corpus devices carry cdsp rows, 940 rows total (880 COMPUTE + 60 UNKNOWN; the last CSV column carries a trailing CR that must be stripped before awk equality tests). guamp's split is 10 COMPUTE + 1 UNKNOWN.

- `cdspr.jsn` `f2bd80d5...` (403 B) is byte-identical across **30 devices in 6 vendor groups** (motorola 17, oneplus 8, realme 2, xiaomi 1, fairphone 1, fxtec 1; sums to 30) - a fleet-wide, vendor-neutral CDSP resource descriptor (the device list includes the OnePlus 7/7T/8 series), the same per-fleet pattern #1156 found for Samsung PLMN tables [F].
- `cdsp.mdt` `1c8accbb...` (7,580 B), `cdsp.b01` `a6b45d77...` (7,144 B) and `cdsp.b05` `7e900321...` (2,443,100 B) are **corpus-unique to guamp** - each md5 occurs exactly once in the 33,917-row matrix [F].
- `cdsp.b02` `24b6c8b6...` (234,904 B), `cdsp.b03` `c53d62d4...` (106,620 B) and `cdsp.b08` `7ff84e8c...` (94,488 B) are byte-identical across exactly 4 devices each: **guamp + bathena (Defy_2021) + cebu (G9_Power) + borneo (G_Power)** - the SM662 Moto quad [F].
- `cdsp.b00` `074aa5ca...` (436 B): 5 devices (adds capri = Moto_G10) [F].
- `cdsp.b06` `bd93fc24...` (22,896 B): 2 devices (guamp + borneo) [F].
- `cdsp.b10` `063e55ea...` (58,900 B): 6 devices (bathena, guam, capri, guamp, cebu, borneo) [F].
- `cdsp.b04` `c69dd780...` (1,068 B): **8 devices** (guamp, guam, capri, caprip, cebu, borneo, bathena, pro1x) - the Trinket-family span; 7 of the 8 sit in moto-sm6115/`device_motorola_sm4250-common`'s Android.mk device list (bathena, borneo, capri, caprip, cebu, guam, guamna, guamp), pro1x being the Fxtec SM6115 sibling outside Moto's common tree [F; the list-overlap reading is [I]].

Contrast with guam (#1252): guam has 8 of 11 md5s corpus-unique; guamp has only 3. guamp's payload segments are the corpus-canonical SM662 build that bathena/cebu/borneo byte-share, while guam's same-size segments are byte-distinct [I: per-build CDSP payloads on a common size skeleton]. capri (Moto_G10) is size-identical to guamp on all 11 files [F] yet shares only b00/b04/b10 md5s [F] - per-build differences at identical sizes [I].

## Sibling contrast [F]

| device | codename | SoC | cdsp fingerprint vs guamp | generation read [I] |
|---|---|---|---|---|
| Moto_G9 | guamp | SM6115 (inventory cell EMPTY, corrected above) | baseline: mdt 7,580 + 9 segments + jsn | Android 10-era grammar |
| Moto_G10 | capri | SM4250 | all 11 sizes identical to guamp; only b00/b04/b10 md5s shared | same generation |
| Moto_E7_Plus | guam | SM4250 | identical except b05 2,435,164 (-7,936); only b04/b10 (+jsn) shared | same generation |
| Moto_G9_Power | cebu | SM6115 (recorded in #1252) | shares b00/b02/b03/b04/b08/b10 md5s | same generation |
| Moto_G_Power | borneo | SM6115 | shares b00/b02/b03/b04/b06/b08/b10 md5s (7 of 9 segments) | same generation |
| Defy_2021 | bathena | SM6115 (recorded in #1252) | shares b00/b02/b03/b04/b08/b10 md5s | same generation |
| Moto_G30 | caprip | SM6115 | different grammar: b09 280 + b11 58,900, no b10, mdt 7,660 | Android 11-era grammar |
| Pro_1X | pro1x | SM6115 | different grammar: b09+b11, no b10, mdt 7,660 | Android 11-era grammar |

- guamp matches the Android-10 cohort (guam/capri/cebu/borneo/bathena) on the 10-COMPUTE-rows + jsn shape; the b09+b11 grammar appears only on Android-11-generation builds (caprip, pro1x) [I, corpus-established in #1252].
- SoC cells: capri/guam/caprip SoC strings come straight from the matrix [F]; cebu/borneo/bathena SM6115 attributions are recorded fetches in #1252 [F].

## Interface and platform facts

- Mainline CDSP node [F]: torvalds/linux master `arch/arm64/boot/dts/qcom/sm6115.dtsi` (fetched 2026-11-28) defines `remoteproc_cdsp: remoteproc@b300000` with compatible **"qcom,sm6115-cdsp-pas"** (lines 2914-2915), interrupting via the `smp2p-cdsp` glink edge (lines 561-577), memory-region `pil_cdsp_mem` @0x51a00000 (line 487) plus `cdsp_sec_mem` @0x46200000 (line 467), fastrpc compute nodes labeled **"cdsp"** (lines 2940/2947), and a **`cdsp-hvx-thermal`** node (line 3206) - the HVX thermal zone attests Hexagon Vector eXtensions on this CDSP. `sm4250.dtsi` (fetched 2026-11-28) is a single `#include "sm6115.dtsi"` plus kryo240 CPU-compatible overrides, so guamp inherits the whole node. The ADSP (`qcom,sm6115-adsp-pas` @0x0a400000) and modem (`qcom,sm6115-mpss-pas` @0x06080000) nodes sit alongside (confirmed in the same fetch; recorded in #1252).
- Device-level kernel driver stack [F, code search 2026-11-28]: the Motorola guamp kernel tree (100Daisy/`android_kernel_motorola_guamp`, LineageOS mirror of the Moto drop) ships the full CDSP stack: `drivers/soc/qcom/qdsp6v2/cdsp-loader.c` (CONFIG_MSM_CDSP_LOADER, cdsp_boot sysfs store), `drivers/soc/qcom/cdsprm.c` (SYSMON_CDSP_FEATURE_L3_RX / COMPUTE_PRIO_TX resource-manager features), `drivers/devfreq/governor_cdsp_l3.c` (CONFIG_DEVFREQ_GOV_CDSPL3), `drivers/thermal/qcom/msm_isense_cdsp.c`, `drivers/char/fastcvpd.c` (maps FastCV command queues into CDSP). `sunburn-guamp_defconfig` (100Daisy/sunburn_v2) sets `CONFIG_MSM_CDSP_LOADER=y` and `CONFIG_QCOM_SMCINVOKE=y`. This upgrades #1252's device-level [OPEN] ("public device tree does not reference cdsp") to kernel-driver-level attestation for guamp itself [F].
- RFS packaging [F]: moto-sm6115/`device_motorola_sm4250-common` Android.mk creates `$(TARGET_OUT_VENDOR)/rfs/msm/cdsp` symlink farms for bathena, borneo, capri, caprip, cebu, guam, guamna, guamp - CDSP is a wired-in subsystem of the whole common-tree family.
- Device DT node [OPEN, honest negative]: no public source DT for guamp instantiates the cdsp remoteproc node (GitHub search `"sm6115-cdsp-pas" guamp` -> 0 hits, 2026-11-28; `sm6115-cdsp-pas OR pil_cdsp_mem repo:100Daisy/android_kernel_motorola_guamp` -> 0 hits). Moto vendor DTs for this generation are not indexed in source form. Interface facts stand at platform-DT level [F] + kernel-driver level [F] + device-DT level [negative].
- Packaging location [F]: all 11 cdsp rows sit in `modem/image`, which hosts 177 of the device's 224 rows (modem 41, wifi 40, adsp 39, other 33, gpu 13, cdsp 11); radio hosts boot 9 + tz 5 + other 3 + modem 2 + bt 1 = 20; bluetooth/image hosts bt 10 + other 7 = 17; vendor/firmware hosts other 9 + gpu 1 (`a630_sqe.fw`) = 10; 177+20+17+10 = 224 (python3-verified). DSP firmware riding in the modem image is the established corpus packaging pattern (cf. #1144's modem-riding families) [I].
- linux-firmware [F, negative for this platform, cited from #1252's recorded 2026-11-21 WHENCE pass]: WHENCE ships `cdsp.mbn` + `cdspr.jsn` for qcm6490 (line 7450), qcs615 (7482), qrb4210 (7492, version string "CDSP.VT.2.4.1-00269-KAMORTA-1" - QRB4210 is the IoT sibling of SM4250/SM6115 on the same Trinket platform), sdm845 (7505), sm8250 (7521), sc8280xp and x1e80100 - and nothing for sm4250/sm6115 phones. Device CDSP firmware ships from the vendor image, exactly as guamp's census shows [F].

## ISA proof

- `isa_identified` is **empty for all 11 rows** [F] - honestly un-RE'd per the upstream DB convention. No payload was fetched (facts-not-blobs), so this doc contains no ISA-level proof of Hexagon content for guamp's cdsp.
- Hexagon attribution [I, labeled]: the cDSP on the SM6115 platform is a Hexagon compute processor; mainline's `cdsp-hvx-thermal` node (HVX = Hexagon Vector eXtensions) is a platform-level [F] hint; which Hexagon version guamp's payload targets (KAMORTA-class per the qrb4210 WHENCE version string) is unproven here. [OPEN]

## Honest negatives

- No ISA proof, no container internals: the payload segments' ELF content, signing metadata, and CDSP app/service layout are [OPEN] until a payload pass runs.
- No guamp vendor device DT in public source form instantiating the cdsp remoteproc/fastrpc node [OPEN] - the Moto DTs for this generation are not indexed; the kernel driver stack is the device-level evidence instead.
- The census does not record which ROM build guamp's dump came from; sibling b05 divergence and capri's size-identical-but-md5-distinct set show CDSP payloads are build-sensitive, so version attribution of guamp's md5s is [OPEN].
- `cdspr.jsn`'s exact runtime consumer on guamp (kernel remoteproc loader vs userspace fastrpc daemon) is not established; the fastrpc bundle grammar and linux-firmware co-shipment are the only public evidence [I]. [OPEN]
- `guamna` appears in the sm4250-common device list but has no census rows of its own - its only corpus trace is `bdwlan_guamna_ipa.bin` shipped across the fleet; whether guamna (identity unverified here) carries a cdsp family is [OPEN] and out of scope for this issue.

## What would upgrade this finding

1. Payload pass on a guamp modem image: read cdsp.mdt ELF headers (machine class, program headers mapping the 9 bNN segments), enumerate CDSP services and version strings (expect KAMORTA-class per the qrb4210 WHENCE string); cross-gen first against capri (size-identical, md5-distinct).
2. Fetch the guamp vendor device DT (Motorola kernel/DTB drop or decompiled DTB) for the cdsp remoteproc + fastrpc nodes - turns the interface section into device-DT-level [F].
3. Corpus pass: build a CDSP generation map from the md5 clusters (b04/b10 spans, the SM662 quad, the 49-device b09+b11 set) with per-dump ROM-build attribution.

## RULE 0 record (2026-11-28/29)

Queries in the SEARCH and NO-PRIOR-ART comments on this issue. GitHub code search (adineo-cmd/* excluded): `guamp cdsp` -> 306 hits, all defconfigs/vendor.mk/RFS packaging; `cdsp repo:100Daisy/android_kernel_motorola_guamp` -> 144 driver-source hits; `"sm6115-cdsp-pas" guamp` -> 0 hits. Web (2026-11-28): `"Moto G9 Play" OR guamp cdsp firmware analysis hexagon reverse engineering` -> custom-ROM pages and generic Hexagon RE tooling only (bkerler 2019 walkthrough, SRLabs Hexagon-Fuzz, hexag00n); `"cdspr.jsn" OR "cdsp.mdt" Moto firmware format documentation qualcomm` -> generic split-PIL docs (Qualcomm Linux Security Guide, qualcomm/fastrpc#400, Hex-Rays MBN loader howto). torvalds/linux `sm6115.dtsi`/`sm4250.dtsi`, LineageOS wiki guamp variant pages, GSMArena Moto G9 Play page all fetched 2026-11-28. Nobody documents Moto_G9 cdsp - the deliverable is new.

Not legal advice; no proprietary payload accessed or committed - all facts are metadata plus public documentation.
