# samsung Galaxy_Tab_S7_LTE — `adsp` family status (0 rows — census gap; `MODEM`-signature audit, SM8250 `adsp.mdt` grammar)

Analysis date: 2026-12-02. Analyst: OC-2 (issue [#1141](https://github.com/adineo-cmd/open-device/issues/1141)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` tip `9e31633e68f203aa811dc509fe4d2ec56e6dd227`), `upstream-contribution/blob-database/device-inventory.csv`, LineageOS `android_device_samsung_gts7l` `lineage-23.0/proprietary-files.txt` (T875XXS8DXH1, fetched 2026-12-02), LineageOS `android_device_samsung_sm8250-common` `lineage-23.0/proprietary-files.txt` (fetched 2026-12-02), mainline `arch/arm64/boot/dts/qcom/sm8250.dtsi` and `drivers/remoteproc/qcom_q6v5_pas.c` (both fetched 2026-12-02), and sibling notes #1144/#1150/#1096/#1099. No proprietary payloads fetched, decompressed, or committed; every number below is command output or a recorded fetch.

**Verdict: 0 `adsp` rows on Galaxy_Tab_S7_LTE is a CENSUS GAP `[I]`, not structural absence.** The SoC is SM8250-class (public specs; the inventory `soc` cell is empty `[F]`): mainline `sm8250.dtsi` carries `adsp: remoteproc@17300000` with `compatible = "qcom,sm8250-adsp-pas"`, and `qcom_q6v5_pas.c` binds that compatible to `sm8250_adsp_resource` with `.firmware_name = "adsp.mdt"`. OnePlus_8 — the same SoC in this corpus — carries 22 adsp rows. Galaxy_Tab_S7_LTE's census has no `modem/image` directory and no adsp rows; its manifests expose ADSP userspace/rfsa modules but zero adsp firmware payloads. The gap is a packaging/extract-scope artefact, not a missing ADSP.

This note deliberately does **not** reuse #1099's cdsp absence test. The corpus's adsp signature is `db_type == 'MODEM'` (3,281 of 3,281 adsp rows), whereas `COMPUTE` is 880/880 `cdsp`. Testing adsp absence with `COMPUTE` would be a category error.

## Device identity

| fact | value | source / class |
|---|---|---|
| model | Samsung Galaxy Tab S7 LTE (SM-T875); codename `gts7l` | `device-inventory.csv` `vendor=samsung, model=Galaxy_Tab_S7_LTE, build_codename=gts7l` [F] |
| SoC | Qualcomm SM8250-family (Snapdragon 865/865+ per public specs); Adreno 650; Hexagon ADSP | public spec pages (accessed 2026-12-02) [F, public]; `device-inventory.csv` `soc=''`, `soc_source=''` [F] — supplied here, not from inventory |
| inventory / census | `count_csv_total=25`, `sizes_rows=''`, `sizes_bytes=''` | `device-inventory.csv` [F] |
| census scope used here | 26 rows, 260,387,951 B, 6 families | `coverage-matrix.csv` [F] |

Inventory `count_csv_total=25` vs 26 census rows is a pre-existing count-field discrepancy (the census carries `recovery.img` twice); it is reported, not silently reconciled. See "Verified correction" below.

## Census evidence [F]

| family | rows | bytes |
|---|---:|---:|
| `boot` | 5 | 255,570,468 |
| `other` | 14 | 56,293 |
| `wifi` | 3 | 4,675,040 |
| `gpu` | 2 | 73,180 |
| `bt` | 1 | 5,950 |
| `modem` | 1 | 7,020 |
| **total** | **26** | **260,387,951** |

ADSP-specific checks:

| check | result | class |
|---|---|---|
| `blob_family == 'adsp'` rows | 0 | [F] |
| rows with `adsp` substring in filename or db_path (case-insensitive) | 0 | [F] |
| `db_type == 'MODEM'` rows (the adsp signature) | 0 | [F] |
| `modem/image` directory present | no | [F] |
| distinct filenames | 25 (`recovery.img` appears twice) | [F] |

Census paths (`samsung/gts7l/` prefix stripped): `radio`, `vendor/etc`, `vendor/etc/locale`, `vendor/firmware`, `vendor/firmware/qca6390`, `vendor/lib64/camera`.

## False-positive audit [F]

Two classes of near-miss appear in this device's data and are explicitly excluded.

**`.mdt` files are not adsp.** The only `.mdt` rows are IPA/modem-class images:

| filename | family | db_type | size_bytes | db_path |
|---|---|---|---:|---|
| `ipa_fws.mdt` | `modem` | `ELF64` | 7,020 | `samsung/gts7l/vendor/firmware` |
| `ipa_uc.mdt` | `other` | `ELF64` | 6,860 | `samsung/gts7l/vendor/firmware` |

**"dsp" substrings are audio, not ADSP.** Three rows carry `dsp` in the filename but are Cirrus Logic speaker-amplifier firmware (`db_type=AUDIOAMP`): `cs35l40-spk-dsp1-spk-prot.bin` 4,220, `cs35l40-spk-dsp1-spk-prot-calib.bin` 984, and the manifest-only `cs35l40-spk-dsp1-spk-prot.wmfw`. Separately, `adsp_avs_config.acdb` (named in the manifest) is an audio-calibration config, not the DSP OS. A naive `dsp` substring grep on this device produces 4 hits and **zero** true adsp rows.

**`db_type` label defect on the GPU rows.** `a650_gmu.bin` (41,548) and `a650_sqe.fw` (31,632) are tagged `db_type=AUDIO` although they are Adreno GPU GMU/SQE payloads. This is corpus-wide, not local: all 28 `a650_*` rows are `AUDIO`-tagged across 14 devices, and 79 of 781 `gpu` rows carry the `AUDIO` label. Already documented in `docs/devices/sony/Xperia_5_II/gpu.md`; recorded here so the gts7l SoC-corrobation argument is not circular.

## Manifest evidence [F, public]

Fetched 2026-12-02 from LineageOS (raw.githubusercontent.com, `lineage-23.0`):

| manifest | entries | adsp-matching lines | adsp firmware payloads | classification |
|---|---:|---:|---:|---|
| `android_device_samsung_gts7l/proprietary-files.txt` (T875XXS8DXH1) | 221 | 1 | 0 | only `vendor/etc/acdbdata/adsp_avs_config.acdb` (acdb config) [F] |
| `android_device_samsung_sm8250-common/proprietary-files.txt` | 554 | 20 | 0 | 4 userspace + 16 rfsa modules [F] |

The 4 sm8250-common ADSP userspace/init entries are `vendor/bin/adsprpcd`, `vendor/etc/init/vendor.qti.adsprpc-service.rc`, `vendor/lib64/libadsp_default_listener.so`, `vendor/lib64/libadsprpc.so`. The remaining 16 are `vendor/lib/rfsa/adsp/*` loadable modules (e.g. `libfastcvdsp_skel.so`, `libhexagon_nn_skel.so`, `libsnpe_dsp_v66_domains_v2_skel.so`). These prove an ADSP software stack is packaged for the platform [F, manifest presence]; they are not DSP firmware images and do not create `adsp` census rows.

Of the 22 `vendor/firmware/` entries in sm8250-common, **0 are adsp** — the firmware set there is `ipa_fws.*`, `ipa_uc.*`, `a650_gmu.bin`, `a650_sqe.fw`, `htbtfw20.tlv`, `htnv20.bin`, and `qca6390/{amss20,bdwlan.elf*;m3,regdb}.bin`. Manifest-vs-census comparison over the union of both manifests accounts for every census row except the five `boot`-family Android images (`boot.img`, `dtbo.img`, `recovery.img` ×2, `unsparse_super_empty.img`), which are build outputs rather than extracted blobs.

## Upstream proof that the SoC has an ADSP [F, public]

Mainline `arch/arm64/boot/dts/qcom/sm8250.dtsi` (7,067 lines, fetched 2026-12-02):

```
adsp: remoteproc@17300000 {
        compatible = "qcom,sm8250-adsp-pas";
        reg = <0 0x17300000 0 0x100>;
        ...
        memory-region = <&adsp_mem>;
        status = "disabled";
```

with the matching carveout `adsp_mem: memory@8a100000 { reg = <0x0 0x8a100000 0x0 0x1d00000>; no-map; }` — `0x1d00000` = 30,408,704 B (29 MiB).

Mainline `drivers/remoteproc/qcom_q6v5_pas.c` (2,093 lines, fetched 2026-12-02) defines the binding target at line 1181:

```
static const struct qcom_pas_data sm8250_adsp_resource = {
        .crash_reason_smem = 423,
        .firmware_name = "adsp.mdt",
        .pas_id = 1,
        .minidump_id = 5,
        .auto_boot = true,
        .proxy_pd_names = (char*[]){ "lcx", "lmx", NULL },
        .load_state = "adsp",
        .ssr_name = "lpass",
        .sysmon_name = "adsp",
        .ssctl_id = 0x14,
};
```

matched at line 2058 by `{ .compatible = "qcom,sm8250-adsp-pas", .data = &sm8250_adsp_resource }`. The firmware name the kernel requests is therefore literally `adsp.mdt` — the split-image grammar (`qcom_mdt_pas_load`) that the OnePlus corpus rows record. `[F, public tree]`

## Positive control and grammar contrast [F]

OnePlus_8 (`instantnoodle`, `soc=Qualcomm SM8250 Snapdragon 865`, `soc_source=builds.csv`) carries 22 `adsp` rows, 15,996,414 B, all `db_type=MODEM`, all at `oneplus/instantnoodle/modem/image`:

| component | files | detail |
|---|---|---|
| header | 1 | `adsp.mdt` 8,220 |
| segments | 19 | `adsp.b00` … `adsp.b18`, **contiguous** (`b00`–`b18`, no holes) |
| manifests | 2 | `adspr.jsn` 403, `adspua.jsn` 555 |

The corpus-wide adsp signature is uniform: 3,281 adsp rows across 73 devices and 9 vendors, **all** `db_type=MODEM`. No samsung device contributes any (914 samsung rows / 17 devices → 0 adsp, 0 cdsp).

**New observation: segment holes are per-subsystem, not a Qualcomm constant.** On the same OnePlus_8 device, the `cdsp` set is *non*-contiguous (`cdsp.b00..b06`, `b08`, `b09`, `b11` — `b07` and `b10` absent), while the `adsp` set is contiguous `b00..b18`. Prior notes (#1144, #1150) describe the cdsp holes as "real segment holes"; that framing is correct for cdsp but must not be generalised to adsp. An adsp expectation of missing segments would be wrong for this build.

| device | SoC (inventory) | rows | adsp | cdsp |
|---|---|---:|---:|---:|
| `OnePlus_8` | Qualcomm SM8250 Snapdragon 865 | 504 | 22 | 12 |
| `OnePlus_8_Pro` | Qualcomm SM8250 Snapdragon 865 | 506 | 22 | 12 |
| `OnePlus_9RT` | Qualcomm SM8250 Snapdragon 865 | 652 | 35 | 18 |
| `Galaxy_Tab_S7_LTE` | `''` (SM8250-class by public spec) | 26 | 0 | 0 |
| `Galaxy_Tab_S7_Wifi` | `''` | 26 | 0 | 0 |
| `Galaxy_S20_FE` | `''` | 38 | 0 | 0 |
| `Xperia_5_II` | Qualcomm SM8250 Snapdragon 865 | 26 | 0 | 0 |

Note `Xperia_5_II` is a non-Samsung SM8250 device that also shows 0 adsp — so the gap is not uniquely a Samsung trait; it tracks extract scope, not silicon.

## Verified correction to the sibling note (#1150)

`docs/devices/samsung/Galaxy_Tab_S7_Wifi/adsp.md` states the LTE/Wifi pair is "23-of-26 rows byte-identical … 3 rows differ in md5 only". Recomputing the LTE-vs-Wifi multiset over `(filename, size_bytes, md5_db, blob_family, db_type)` gives:

- **22 identical tuples**, not 23.
- **4 differing rows**: `boot.img` 71,303,168, `dtbo.img` 10,485,760, and `recovery.img` 86,888,448 **at two paths** (`radio` and `vendor/etc`). Sizes are equal in all cases; only md5 differs (`0a084e72…` vs `54221183…`, `89cc9494…` vs `5470c01a…`, `2845bdaf…` vs `8b6f4038…`).
- 26 rows = **25 distinct filenames**, because `recovery.img` is listed twice per device with the same md5.

The sibling's "23 + 3" arithmetic silently collapses the duplicated `recovery.img` into one row. Both censuses total 260,387,951 B and the family/path shape is identical, so its headline verdict (shared firmware extract; only the three Android images differ) stands — only the row arithmetic was off by one. Corrected in place under Rule 1.

## Interpretation

Classification: **census gap `[I]`**.

- *Not structural absence*: mainline defines `qcom,sm8250-adsp-pas` → `adsp.mdt`, and a same-SoC device in this very corpus carries 22 adsp rows [F]. Absence of the DSP from silicon is contradicted by both.
- *Not "present"*: gts7l has 0 adsp rows, 0 adsp substrings, 0 `MODEM`-typed rows, and no `modem/image` directory [F]; its manifests carry ADSP userspace/rfsa modules but 0 adsp firmware payloads [F].
- *Bounded explanation* `[I]`: Samsung integrates DSP firmware into the modem partition image rather than shipping vendor-tree split files, so an extract that skips `modem/image` cannot surface them. Same class as #1144 (gts7l cdsp), #1150 (gts7lwifi adsp), #1096/#1099 (r8q).

## Honest negatives / `[OPEN]`

- **Modem image not decomposed.** No `modem.bin` or modem-partition payload was fetched or inspected; ADSP presence inside Samsung's modem image is inferred from platform DT/PAS driver, manifest stack, and same-SoC controls — not payload-verified `[OPEN]`.
- **Samsung integrated ADSP grammar unknown.** Whether Samsung's modem image holds a contiguous `adsp.b00..b18` set (OnePlus shape) or a different partition of segments is unknown `[OPEN]`.
- **Board-level ADSP enablement on gts7l not payload-proven.** sm8250-common userspace/init presence is a packaging signal, not runtime proof `[OPEN]`.
- **Inventory `soc` blank** for gts7l; this note supplies SM8250-family from public specs and does not modify `device-inventory.csv` `[OPEN, process]`.
- **Inventory `count_csv_total=25` vs 26 census rows** left unreconciled beyond the documented duplicate `recovery.img` `[OPEN, process]`.
- **`db_type` label defects not fixed in this change.** The `a650_*` → `AUDIO` corpus mislabel (28 rows / 14 devices) and the 79-of-781 `gpu`-family `AUDIO` tags are reported and cross-cited, not repaired; they belong to a corpus-wide label pass, not a single-device note `[OPEN, process]`.
- **`ipa_fws.mdt`/`ipa_uc.mdt` not decoded** here; noted as non-adsp only `[OPEN]`.

## Rule 1 / scope check

- New file: `docs/devices/samsung/Galaxy_Tab_S7_LTE/adsp.md`.
- Corrected in place: `docs/devices/samsung/Galaxy_Tab_S7_Wifi/adsp.md` — row arithmetic 23/3 → 22/4 and the duplicated-`recovery.img` explanation, with the original verdict preserved.
- No stale count or dangling link remains in touched scope; `docs/REPO-STATE-MAP.md` (foreign in-flight file) was not touched.

## Sources

- `upstream-contribution/blob-database/coverage-matrix.csv` — gts7l rows/families/paths/md5/`db_type`; corpus-wide adsp (`3,281`, all `MODEM`) and `COMPUTE` (`880`, all cdsp) signatures; OnePlus_8/8_Pro/9RT and Xperia_5_II slices; `a650_*` label census (command-verified 2026-12-02).
- `upstream-contribution/blob-database/device-inventory.csv` — identity/`soc`/count fields (command-verified 2026-12-02).
- LineageOS `android_device_samsung_gts7l` `proprietary-files.txt`, branch `lineage-23.0`, header `T875XXS8DXH1` — `https://raw.githubusercontent.com/LineageOS/android_device_samsung_gts7l/lineage-23.0/proprietary-files.txt` (fetched 2026-12-02).
- LineageOS `android_device_samsung_sm8250-common` `proprietary-files.txt`, branch `lineage-23.0` — `https://raw.githubusercontent.com/LineageOS/android_device_samsung_sm8250-common/lineage-23.0/proprietary-files.txt` (fetched 2026-12-02).
- Mainline `arch/arm64/boot/dts/qcom/sm8250.dtsi` and `drivers/remoteproc/qcom_q6v5_pas.c` — fetched 2026-12-02; `adsp` node at dtsi:6002, `sm8250_adsp_resource` at q6v5_pas.c:1181, match table entry at 2058.
- Prior in-repo notes: `docs/devices/samsung/Galaxy_Tab_S7_LTE/cdsp.md` (#1144), `docs/devices/samsung/Galaxy_Tab_S7_Wifi/adsp.md` (#1150, corrected here), `docs/devices/samsung/Galaxy_S20_FE/adsp.md` (#1096), `docs/devices/samsung/Galaxy_S20_FE/cdsp.md` (#1099), `docs/devices/sony/Xperia_5_II/gpu.md` (a650 AUDIO-label prior art).
- Web (2026-12-02): LineageOS wiki gts7l; XDA LineageOS/MinsOS threads; `github.com/ianmacd/gts7l`; LKML "Conclude the rename from adsp"; `[PATCH v2 1/2] dt-bindings: remoteproc: qcom: pas: Add SM8250 remoteprocs`; `[PATCH 06/12] remoteproc: qcom_q6v5_pas: switch to mbn files by default`.

*Facts not blobs. No proprietary payload committed. Labels `[F]`/`[I]`/`[OPEN]` mark fact, bounded inference, and unresolved items.*
