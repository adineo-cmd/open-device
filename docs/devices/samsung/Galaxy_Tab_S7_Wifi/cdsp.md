# samsung Galaxy_Tab_S7_Wifi — `cdsp` family status (0 rows — census gap; userspace stack shipped, signed image not extracted)

Analysis date: 2026-12-02. Analyst: OC-2 (issue [#1153](https://github.com/adineo-cmd/open-device/issues/1153)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 rows / 123 devices), `device-inventory.csv`, LineageOS `android_device_samsung_gts7lwifi` + `android_device_samsung_sm8250-common` `proprietary-files.txt` (branch `lineage-23.0`, fetched 2026-12-02), mainline `arch/arm64/boot/dts/qcom/sm8250.dtsi` (7,067 lines) and `drivers/remoteproc/qcom_q6v5_pas.c` (2,093 lines) fetched 2026-12-02, public spec pages. No payload fetched; every number below is command output or a recorded fetch.

**Verdict: 0 `cdsp` rows is a CENSUS GAP `[I]`, not structural absence.** The device is an SM8250-AB (Snapdragon 865+, codename `gts7lwifi`, SM-T870). Three independent lines establish the CDSP is present in silicon and in the platform software, and only the signed firmware image is missing from the census:

1. Mainline defines the SM8250 CDSP remoteproc (`sm8250.dtsi:3789`, `cdsp: remoteproc@8300000`, `compatible = "qcom,sm8250-cdsp-pas"`) and `qcom_q6v5_pas.c:1328` binds that compatible to `sm8250_cdsp_resource` with `.firmware_name = "cdsp.mdt"`.
2. The **platform userspace stack ships for this device** — `sm8250-common` carries 7 cdsp lines (`cdsprpcd`, `libcdsprpc.so`, the RPC service init, two rfsa skels), so Samsung did not remove CDSP support.
3. The **firmware half is absent from 22 `vendor/firmware/` slots** in that same manifest and from all 26 census rows — and the census has **no `modem/image` directory at all**, which is exactly where the corpus records cdsp split images on every one of its 63 cdsp-bearing devices.

The gap is packaging/extract scope: the signed CDSP image rides inside Samsung's modem partition image, which this census never reads.

## Device identity

| fact | value | source |
|---|---|---|
| model | Samsung Galaxy Tab S7 Wi-Fi (SM-T870); codename `gts7lwifi` | `device-inventory.csv` `[F]`; LineageOS wiki `[S, external]` |
| SoC | Qualcomm **SM8250-AB Snapdragon 865+**, Adreno 650, Hexagon CDSP | LineageOS wiki gts7lwifi page (accessed 2026-12-02) `[S, external]`; mainline `sm8250.dtsi:3789` `[F]`; inventory `soc=''`, `soc_source=''` `[F]` |
| census scope | 26 rows in 6 families (other 14, boot 5, wifi 3, gpu 2, bt 1, modem 1); 260,387,951 B | `coverage-matrix.csv` `[F]` |
| inventory reconciliation | `blob_rows_devices_sql = 26`, `total_bytes_devices_sql = 260387951`, but `count_csv_total = 25`; `extract_status_22.2 = 'fails'`; `priority = P3` | `device-inventory.csv` `[F]` |

**SoC-variant correction (Rule 1, 2026-12-02).** Earlier notes in this family recorded the SoC as `SM8250-AC`. That is wrong: `SM8250-AC` is the **Snapdragon 870** (3.2 GHz prime, Jan 2021), while `SM8250-AB` is the **Snapdragon 865+** (3.1 GHz prime, Jul 2020) and is the part LineageOS lists for all four gts7 variants. Corrected here and in the sibling notes; see the Rule 1 section at the end.

## Census evidence `[F]`

- **0 cdsp rows; 0 cdsp substrings in filename or path; 0 `db_type=COMPUTE` rows.**
- Path prefixes present, exhaustively: `samsung/gts7lwifi/radio`, `vendor/etc`, `vendor/etc/locale`, `vendor/firmware`, `vendor/firmware/qca6390`, `vendor/lib64/camera`. **No `modem/image`.**
- The modem family is a single row (`ipa_fws.mdt`, 7,020 B) — the Samsung shape already recorded in #1096/#1108/#1144.
- The only other `.mdt` is `ipa_uc.mdt` (6,860 B, `other`/ELF64). Both are IPA (IP accelerator) images, not DSP firmware — a naive `.mdt` grep gives 2 hits, 0 real cdsp.
- The 2 gpu rows (`a650_gmu.bin` 41,548 + `a650_sqe.fw` 31,632) independently corroborate the SM8250 identity from the firmware side. Both carry `db_type=AUDIO` — a known corpus mislabel for `a650_*` files (prior art: `docs/devices/sony/Xperia_5_II/gpu.md`), not evidence about this family.

## The positive control `[F]`

| device | SoC | cdsp rows | cdsp bytes | form |
|---|---|---:|---:|---|
| OnePlus_8 (instantnoodle) | SM8250 | **12** | 4,137,481 | `cdsp.mdt` 7,660 + `cdsp.b00..b06`, `b08`, `b09`, `b11` + `cdspr.jsn` 403, at `oneplus/instantnoodle/modem/image` |
| OnePlus_8_Pro (instantnoodlep) | SM8250 | 12 | 4,137,481 | identical set |
| OnePlus_9RT (martini) | SM8250 | 18 | 6,008,371 | larger split set |
| Pad_Pro (caihong) | **SM8650** — not SM8250 | 21 | 5,958,449 | includes `cdsp_dtb.mdt` + `cdsp_dtb.b00..b02` |
| **Galaxy_Tab_S7_Wifi (gts7lwifi)** | SM8250-AB | **0** | 0 | no `modem/image` extraction |
| Galaxy_Tab_S7_LTE (gts7l) | SM8250-AB | 0 | 0 | same shape (#1144) |
| Galaxy_S20_FE (r8q) | SM8250 | 0 | 0 | same shape (#1099) |
| Xperia_5_II (pdx206) | SM8250 | 0 | 0 | same shape, non-Samsung |
| Mi_10T_5G (gauguin) | — | 0 | 0 | 4 adsp rows, 0 cdsp |

The OnePlus_8 set is the corpus's window into SM8250 CDSP grammar: **non-contiguous segments** (`b07` and `b10` absent). That is a property of the *packaging*, not a rule about the SoC — `Pad_Pro` on SM8650 ships a contiguous `b00..b13` plus `b15`. Corpus-wide, cdsp `.bNN` suffixes span `b00..b15` and `b17` (17 distinct values); no device carries every one.

## Corpus signature: `COMPUTE` is the cdsp payload label `[F]`

| quantity | value |
|---|---:|
| `cdsp` rows corpus-wide | 940 |
| devices with any `cdsp` row | 63 |
| **samsung** devices with any `cdsp` row | **0** (914 samsung rows / 17 devices: 0 cdsp, 0 adsp) |
| `cdsp` rows with `db_type=COMPUTE` | **880** |
| `cdsp` rows with `db_type=UNKNOWN` | 60 — **all of them `cdspr.jsn`** |
| cdsp devices that ship `cdsp.mdt` | **63 of 63** |

Two consequences worth recording:

- `COMPUTE` is the cdsp **payload** signature (880/880), and the only non-`COMPUTE` cdsp member is the JSON resource manifest. This retroactively validates the absence test used in #1099 (cdsp side) and sharpens the contrast with #1141, where the adsp signature is `MODEM` (3,281/3,281) and `COMPUTE` would have been the wrong test.
- `cdsp.mdt` is universal across cdsp-bearing devices (63/63), so its presence is a necessary condition for a "cdsp present" claim and its absence here is meaningful.

## Manifest evidence: platform shipped, firmware withheld `[F]`

**`android_device_samsung_gts7lwifi/proprietary-files.txt`** (169 entries):

- **0 cdsp-matching lines.**
- 1 adsp line.
- 4 `vendor/firmware/` entries: `cs35l40-spk-dsp1-spk-prot.bin`, `...-calib.bin`, `....wmfw` (audio-amp DSP, `AUDIOAMP`), `CAMERA_ICP.elf` (camera ICP). **0 cdsp.**
- **0 `.mdt` / `.mbn` entries.**

**`android_device_samsung_sm8250-common/proprietary-files.txt`** (554 entries):

- **7 cdsp lines, all userspace:** `vendor/bin/cdsprpcd`, `vendor/etc/init/vendor.qti.cdsprpc-service.rc`, `vendor/lib/libcdsprpc.so`, `vendor/lib64/libcdsprpc.so`, `vendor/lib64/libcdsp_default_listener.so`, `vendor/lib64/libsysmon_cdsp_skel.so`, `vendor/lib/rfsa/adsp/libcdsp_face_skel.so`.
- **22 `vendor/firmware/` entries, of which 0 are cdsp:** `htbtfw20.tlv`, `htnv20.bin`, `a650_gmu.bin`, `a650_sqe.fw`, `ipa_fws.{b00..b04,elf,mdt}`, `ipa_uc.{b00..b02,elf,mdt}`, `qca6390/{amss20.bin,bdwlan.elf,elf1,elf2,m3.bin,regdb.bin}`.
- 20 adsp lines (4 userspace + 16 rfsa) — the #1141 finding, unchanged.

**This is the load-bearing evidence for the census-gap verdict.** If Samsung had removed CDSP support, the platform manifest would not ship `cdsprpcd`, the RPC service, and the rfsa skels for this SoC. It does. What it does not ship is the signed `cdsp.mdt` image — because on Samsung SM-class devices that image is integrated into the modem partition rather than exposed as vendor-tree split files.

## Upstream proof `[F]`

`arch/arm64/boot/dts/qcom/sm8250.dtsi` (fetched 2026-12-02):

- `cdsp: remoteproc@8300000` at line 3789, `compatible = "qcom,sm8250-cdsp-pas"`, `reg = <0 0x08300000 0 0x10000>`.
- `interrupts-extended`: `GIC_SPI 578` (wdog) + 4 smp2p `fatal/ready/handover/stop-ack`.
- `power-domains = <&rpmhpd RPMHPD_CX>`; `memory-region = <&cdsp_mem>`; `status = "disabled"` in the SoC dtsi (boards enable it).
- `cdsp_mem: memory@87800000` size `0x1400000` = **20,971,520 B (20 MiB)**, `no-map`; `cdsp_secure_heap` size `0x4600000` at `0x8bf00000`.
- `glink-edge` with `qcom,remote-pid = <5>`, `fastrpc` marked `qcom,non-secure-domain`, `compute-cb@1` with `iommus = <&apps_smmu 0x1001 0x0460>`.

`drivers/remoteproc/qcom_q6v5_pas.c` (fetched 2026-12-02):

- `sm8250_cdsp_resource` at line 1328 — `.firmware_name = "cdsp.mdt"`, `.crash_reason_smem = 601`, `.pas_id = 18`, `.auto_boot = true`, `.proxy_pd_names = {"cx"}`, `.load_state = .ssr_name = .sysmon_name = "cdsp"`, `.ssctl_id = 0x17`.
- Match table line 2059: `{ .compatible = "qcom,sm8250-cdsp-pas", .data = &sm8250_cdsp_resource }`.

## New grammar finding: the `dtb_firmware_name` generation split `[F]`

`sm8250_cdsp_resource` has **no `dtb_firmware_name`**. Enumerating every `qcom_pas_data` struct in the driver shows the companion CDSP device-tree image is a newer-generation feature:

| resource | `.firmware_name` | `.dtb_firmware_name` |
|---|---|---|
| `sm8150_cdsp_resource` | `cdsp.mdt` | **none** |
| `sdm845_cdsp_resource_init` | `cdsp.mdt` | **none** |
| `sm6350_cdsp_resource` | `cdsp.mdt` | **none** |
| **`sm8250_cdsp_resource`** | **`cdsp.mdt`** | **none** |
| `sm8350_cdsp_resource` | `cdsp.mdt` | **none** |
| `sm8550_cdsp_resource` | `cdsp.mdt` | `cdsp_dtb.mdt` |
| `sm8650_cdsp_resource` | `cdsp.mdt` | `cdsp_dtb.mdt` |
| `x1e80100_cdsp_resource` | `cdsp.mdt` | `cdsp_dtb.mdt` |
| `hawi_cdsp_resource` | `cdsp.mdt` | `cdsp_dtb.mdt` |
| `milos` / `nord_cdsp{0..3}` / `eliza` | `cdsp.mbn` | `cdsp_dtb.mbn` |

The corpus agrees exactly: `cdsp_dtb.*` appears in **52 rows across 13 devices**, and every one is SM8550-or-newer (Edge_40_Pro and OnePlus_11_5G are inventory-confirmed SM8550; the rest are that generation). `Pad_Pro` is the apparent SM8250 counterexample only because it is **`caihong` = OnePlus Pad Pro = SM8650**, not SM8250.

Consequence: **the absence of `cdsp_dtb.*` on this device is expected and is not a second gap.** Recording it here pre-empts a false "missing cdsp_dtb" claim on every SM8250 note in the corpus.

## LTE / Wifi census identity `[F]`

The two variants are 26 rows each with 25 distinct filenames (`recovery.img` is listed twice per device, at `radio` and `vendor/etc`, with the same md5). A multiset comparison over `(filename, size_bytes, md5_db)`:

- **22 tuples identical** between gts7l and gts7lwifi.
- **4 rows differ on each side**, and they are the same three filenames: `boot.img` 71,303,168, `dtbo.img` 10,485,760, `recovery.img` 86,888,448 — differing in md5 only, sizes identical.
- Consequence: both censuses total 260,387,951 B. The variant split is confined to the Android boot images; every firmware row is shared.

## Honest negatives

- **Where the CDSP image sits inside Samsung's modem partition is [OPEN].** This note proves the gap is packaging, not that it is recoverable without payload decomposition. A `modem.bin` fetch + split would settle it; I did not perform one.
- **The integrated-image grammar is [OPEN].** Whether Samsung's packaged CDSP uses the `cdsp.mdt` + `cdsp.bNN` split at all, or a monolithic `cdsp.mbn`, is unverified. If it is monolithic, the OnePlus split-form control is a grammar mismatch even though the silicon is identical.
- **Board-level CDSP enablement is not proven for gts7lwifi `[OPEN]`.** The SoC dtsi sets `status = "disabled"`; a board dts must enable it. I did not find a mainline `sm8250-samsung-gts7lwifi.dts` — postmarketOS support for this tablet is not established by the evidence I gathered.
- **Inventory `soc` is empty** for this device and `soc_source` is empty, so the SM8250-AB identity rests on external public specs plus the `a650_*` firmware rows, not on inventory metadata.
- **`count_csv_total = 25` vs 26 census rows** is unexplained beyond the documented duplicated `recovery.img`. Same defect as the #1141 sibling.
- **`extract_status_22.2 = 'fails'`** for this device — the extraction pipeline does not succeed here at all, which is a stronger statement than "cdsp was skipped" and may mean the whole census is partial.
- **The `a650_*` → `AUDIO` mislabel** (2 rows here; 28 rows / 14 devices corpus-wide) is reported, not repaired — that needs a corpus-wide label pass.

## What would upgrade this finding

1. **Payload fetch (gts7lwifi stock modem image)**: decompose for an embedded `cdsp`/`cdsp_r` image. That would produce the first Samsung-SM8250 CDSP record in the corpus and resolve the monolithic-vs-split grammar question in one step.
2. **Fix `extract_status_22.2 = 'fails'`** for gts7l/gts7lwifi first — if the extractor fails, every family note on these two devices inherits an unknown amount of missing scope, and the census-gap conclusion is weaker than it looks.
3. **Lead-level**: the Samsung census-gap rule ("SM-class devices show census gaps for families riding in the modem image; Exynos devices show structural absences") is now supported by six devices across four issues and is ready to be promoted from per-device notes into a single family-classification document.

## Rule 1 corrections applied this session (2026-12-02)

Found while verifying this note's SoC cell; all are factual defects, not style:

1. **SoC variant `SM8250-AC` → `SM8250-AB`.** `SM8250-AC` is the Snapdragon 870 (3.2 GHz, Jan 2021); `SM8250-AB` is the Snapdragon 865+ (3.1 GHz, Jul 2020), which is what LineageOS lists for gts7l, gts7lwifi, gts7xl and gts7xlwifi. Affected notes: `Galaxy_Tab_S7_Wifi/adsp.md`, `Galaxy_Tab_S7_Wifi/other.md`, `Galaxy_Tab_S7_LTE/cdsp.md`, and the cross-reference row in `Galaxy_S20_FE/cdsp.md`. The verdicts in all four are unaffected — the family is SM8250 either way, and every cdsp/adsp conclusion rests on the SoC *family*, not the variant suffix.
2. The untracked in-flight gts7l notes (`boot.md`, `bt.md`, `gpu.md`, `modem.md`, `other.md`) already record `SM8250-AB` correctly and were **not touched**.

## RULE 0 record (2026-12-02)

Queries and full evidence list in the SEARCH comment on [#1153](https://github.com/adineo-cmd/open-device/issues/1153). Summary: no `docs/devices/samsung/Galaxy_Tab_S7_Wifi/cdsp.md` existed and no external writeup covers the gts7lwifi cdsp gap. Web search returned only LineageOS download/wiki/build/install pages, an /e/OS thread, MinsOS and googlebook-os-t870 install guides — none analysing the DSP census. Prior art cited, not rebuilt: #1144 (gts7l cdsp twin), #1150/#1141 (gts7lwifi/gts7l adsp), #1096/#1099 (Samsung SM8250 packaging), mainline `sm8250-cdsp-pas` DT + PAS driver, `mayusi.github.io/odin3-npu-teardown` for the independent firmware-mount/`status=no` mechanism (different SoC — cited for mechanism only).

Not legal advice; no proprietary payload accessed or committed — all facts are metadata, manifest line counts, and verified public trees.
