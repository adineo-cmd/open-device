# samsung Galaxy_S20_FE — `cdsp` family status (0 rows — census gap, not structural absence; SM8250 CDSP proven by same-SoC positive control)

Analysis date: 2026-11-30. Analyst: OC-2 (issue [#1099](https://github.com/adineo-cmd/open-device/issues/1099)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` tip `63c9081fc4056fca6b6ff61a3d9c0d1b33036f2d` at analysis time), `upstream-contribution/blob-database/device-inventory.csv`, LineageOS `android_device_samsung_r8q` `lineage-23.0/proprietary-files.txt` (G780GXXSHEYJ1, fetched 2026-11-30), LineageOS `android_device_samsung_sm8250-common` `lineage-23.0/proprietary-files.txt` (fetched 2026-11-30), sibling notes #1096/#1144, and public spec pages (accessed 2026-11-30 via web search). No proprietary payloads fetched, decompressed, or committed; every number below is from command output or a recorded fetch.

**Verdict: 0 `cdsp` rows on Galaxy_S20_FE is a CENSUS GAP `[I]`, not structural absence.** The SoC is Qualcomm SM8250 Snapdragon 865 (public specs; the device-inventory `soc` cell is empty `[F]`, same gap noted in #1096). Mainline `sm8250.dtsi` carries the CDSP remoteproc (`remoteproc@8300000`, cited by #1144), and OnePlus_8 — the same SM8250 — has 12 cdsp rows in this corpus at `oneplus/instantnoodle/modem/image`. Galaxy_S20_FE's census has no modem/image directory and no cdsp-family rows; LineageOS r8q/sm8250-common manifests expose CDSP userspace/init/rfsa modules but zero cdsp firmware payloads. The gap is consistent with Samsung's modem-image-integrated DSP packaging, not with a missing CDSP on the SoC.

## Device identity

| fact | value | source / class |
|---|---|---|
| model | Samsung Galaxy S20 FE 5G (SM-G781B family context); codename `r8q` | `device-inventory.csv` `vendor=samsung, model=Galaxy_S20_FE, build_codename=r8q` [F] |
| SoC | Qualcomm SM8250 Snapdragon 865; Adreno 650; Hexagon DSP | public spec / LineageOS wiki r8q (accessed 2026-11-30) [F, public]; `device-inventory.csv` `soc=''`, `soc_source=''` [F] — supplied here, not invented by inventory |
| inventory / census | `count_csv_total=37`, `sizes_rows=''`, `sizes_bytes=''`, `in_devices_sql=y`, `blob_rows_devices_sql=38`, `total_bytes_devices_sql=246012751` | `device-inventory.csv` [F] |
| census scope used here | 38 rows, 246,012,751 B, 6 families | `coverage-matrix.csv` [F] |

## Corpus evidence [F]

Galaxy_S20_FE family counts (38 rows total):

| family | rows |
|---|---:|
| `other` | 26 |
| `boot` | 5 |
| `wifi` | 3 |
| `gpu` | 2 |
| `bt` | 1 |
| `modem` | 1 |

Path distribution (by `db_path`, `samsung/r8q/` prefix stripped): `vendor/firmware` 15, `vendor/etc` 6, `radio` 4, `vendor/etc/locale` 4, `vendor/lib64/camera` 3, `vendor/firmware/qca6390` 3, `vendor/etc/nfc` 2, `vendor/firmware/nfc` 1.

CDSP-specific checks:

| check | result | class |
|---|---|---|
| `blob_family == 'cdsp'` rows | 0 | [F] |
| rows with `cdsp` substring in filename or db_path (case-insensitive) | 0 | [F] |
| `db_type == 'COMPUTE'` rows | 0 | [F] |
| modem/image directory present | no — no `modem/image` path in census | [F] |

`.mdt` rows present (false-positive audit for "mdt means DSP image"):

| filename | family | db_type | size_bytes | db_path |
|---|---|---|---:|---|
| `ipa_fws.mdt` | `modem` | `ELF64` | 7,020 | `samsung/r8q/vendor/firmware` |
| `ipa_uc.mdt` | `other` | `ELF64` | 6,860 | `samsung/r8q/vendor/firmware` |

Neither `.mdt` is CDSP firmware; both are IPA/modem-class ELF64 images already visible in the census [F].

## Manifest / packaging evidence [F, public]

Fetched 2026-11-30 from LineageOS (raw.githubusercontent.com, `lineage-23.0`):

| manifest | cdsp-related lines (case-insensitive) | cdsp firmware payloads (`.mdt/.bNN/.mbn/.elf` image patterns, excluding userspace libs/binaries/init/rfsa modules) | classification |
|---|---:|---:|---|
| `android_device_samsung_r8q/proprietary-files.txt` (G780GXXSHEYJ1) | 0 | 0 | no device-specific cdsp userspace or firmware entry [F] |
| `android_device_samsung_sm8250-common/proprietary-files.txt` | 8 | 0 | CDSP userspace/init/rfsa only [F] |

The 8 sm8250-common cdsp-related lines are: `vendor/lib/rfsa/adsp/libcdsp_face_skel.so`, `# CDSP`, `vendor/bin/cdsprpcd`, `vendor/etc/init/vendor.qti.cdsprpc-service.rc`, `vendor/lib/libcdsprpc.so`, `vendor/lib64/libcdsp_default_listener.so`, `vendor/lib64/libcdsprpc.so`, `vendor/lib64/libsysmon_cdsp_skel.so`. These prove a CDSP software stack is packaged for the SM8250 platform [F, manifest presence], but they are not DSP firmware payloads and do not create corpus `cdsp` blob rows.

## Same-SoC positive control [F]

OnePlus_8 (`vendor=oneplus`, `model=OnePlus_8`, `build_codename=instantnoodle`, `soc=Qualcomm SM8250 Snapdragon 865`, `soc_source=builds.csv`) carries 12 `cdsp` rows, 4,137,481 B total, at `oneplus/instantnoodle/modem/image`:

| filename | size_bytes | db_type |
|---|---:|---|
| `cdsp.b00` | 468 | COMPUTE |
| `cdsp.b01` | 7,192 | COMPUTE |
| `cdsp.b02` | 235,420 | COMPUTE |
| `cdsp.b03` | 105,980 | COMPUTE |
| `cdsp.b04` | 1,076 | COMPUTE |
| `cdsp.b05` | 2,803,308 | COMPUTE |
| `cdsp.b06` | 83,426 | COMPUTE |
| `cdsp.b08` | 830,592 | COMPUTE |
| `cdsp.b09` | 2,800 | COMPUTE |
| `cdsp.b11` | 59,156 | COMPUTE |
| `cdsp.mdt` | 7,660 | COMPUTE |
| `cdspr.jsn` | 403 | UNKNOWN |

The split form is non-contiguous (`b07`, `b10` absent) — a real segment-hole pattern, not a census artifact [F]. This proves SM8250 CDSP firmware exists as split modem/image files in the OnePlus packaging style.

## Samsung SM8250 sibling contrast [F]

| device | codename | SoC (inventory) | cdsp rows | adsp rows | note |
|---|---|---|---:|---:|---|
| `Galaxy_S20_FE` | `r8q` | empty (SM8250 by public spec) | 0 | 0 | this doc; #1096 covers adsp packaging gap |
| `Galaxy_Tab_S7_LTE` | `gts7l` | empty (SM8250/SM8250-AB by public spec) | 0 | 0 | #1144 classifies cdsp as census gap with same OnePlus_8 positive control |
| `OnePlus_8` | `instantnoodle` | Qualcomm SM8250 Snapdragon 865 | 12 | 22 | positive control (split modem/image) |

Both Samsung SM8250 devices share the same census shape: no modem/image directory, DSP userspace/manifests may exist in vendor packaging, but split DSP firmware files are not exposed as census rows [F, pattern].

## Interpretation

Classification: **census gap `[I]`**.

Why not structural absence: the SM8250 platform has a CDSP remoteproc in mainline (`sm8250.dtsi`, cited by #1144 [F, public tree]); OnePlus_8 proves split cdsp firmware is present in-corpus for the same SoC [F]. A structural-absence claim would contradict those positive controls.

Why not "present": there are 0 cdsp-family rows, 0 cdsp filename/path hits, 0 COMPUTE rows, and no modem/image directory for Galaxy_S20_FE in the corpus [F]. The r8q/sm8250-common manifests contain no cdsp firmware payloads [F].

Most plausible explanation `[I, bounded]`: Samsung packages SM8250 DSP firmware inside the modem partition image rather than as vendor-tree split files; the census mirrors the extract/source scope and therefore does not surface those images. This is the same packaging-grammar difference documented for Galaxy_S20_FE adsp (#1096) and Galaxy_Tab_S7_LTE cdsp (#1144).

## Honest negatives / `[OPEN]`

- **Modem image not decomposed.** No `modem.bin` / modem partition payload was fetched or inspected. The presence/location of CDSP firmware inside Samsung's modem image is inferred from platform/manifests/positive controls, not payload-verified `[OPEN]`.
- **Samsung integrated CDSP grammar unknown.** Whether Samsung's modem image carries the same `cdsp.mdt` + non-contiguous `cdsp.b*` + `cdspr.jsn` split grammar seen on OnePlus_8 is unknown `[OPEN]`.
- **Board-level CDSP enablement not payload-proven.** sm8250-common userspace/init presence is a packaging signal, not runtime proof on r8q hardware `[OPEN]`.
- **Inventory SoC metadata gap.** `device-inventory.csv` has empty `soc`/`soc_source` for Galaxy_S20_FE; this doc supplies SM8250 from public specs but does not alter the inventory CSV `[OPEN, process]`.
- **No RIL/modem family expansion performed.** `ipa_fws.mdt` / `ipa_uc.mdt` are noted as false positives only; they are not decoded here `[OPEN]`.

## Rule 1 / scope check

- New file only: `docs/devices/samsung/Galaxy_S20_FE/cdsp.md`. No existing in-repo file referenced `Galaxy_S20_FE/cdsp.md` before this change; no stale count or dangling link was introduced in touched scope [F, repo search].
- Foreign in-flight file `docs/REPO-STATE-MAP.md` not touched.

## Sources

- `upstream-contribution/blob-database/coverage-matrix.csv` — Galaxy_S20_FE rows/families/paths/mdt/cdsp checks; OnePlus_8 cdsp rows (command-verified 2026-11-30).
- `upstream-contribution/blob-database/device-inventory.csv` — device identity/soc/count fields (command-verified 2026-11-30).
- LineageOS `android_device_samsung_r8q` `proprietary-files.txt`, branch `lineage-23.0`, file header `G780GXXSHEYJ1` — fetched 2026-11-30 from `https://raw.githubusercontent.com/LineageOS/android_device_samsung_r8q/lineage-23.0/proprietary-files.txt`.
- LineageOS `android_device_samsung_sm8250-common` `proprietary-files.txt`, branch `lineage-23.0` — fetched 2026-11-30 from `https://raw.githubusercontent.com/LineageOS/android_device_samsung_sm8250-common/lineage-23.0/proprietary-files.txt`.
- Prior in-repo notes: `docs/devices/samsung/Galaxy_S20_FE/adsp.md` (#1096), `docs/devices/samsung/Galaxy_Tab_S7_LTE/cdsp.md` (#1144).
- LineageOS wiki / public SM8250 device specs for r8q (web search, accessed 2026-11-30).
- Mainline `sm8250.dtsi` CDSP remoteproc reference as cited by #1144 (not re-fetched as payload; cited as prior recorded public-tree fact).

*Facts not blobs. No proprietary payload committed. Labels `[F]`/`[I]`/`[OPEN]` mark fact, bounded inference, and unresolved items.*
