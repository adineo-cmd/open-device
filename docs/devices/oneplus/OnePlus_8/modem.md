# OnePlus_8 — `modem` family (9 rows, 6 payloads, all verified)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1506](https://github.com/adineo-cmd/open-device/issues/1506).

Gate −1: extends the device-stub pattern; `research/fleet/bdwlan-format.md`
(FAT extraction) and the `cdspr.jsn` service-registry finding from #1504 are
cited, not rebuilt. Gate 0: comment 7245845863, decision **PARTIAL** — 5 exact
GitHub code-search queries returned wikis, porting plans and generic firmware
inventories; no structural analysis of these 9 rows.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| filename | rows | size (B) | md5 prefix | `db_path` |
|---|---:|---:|---|---|
| `efs1.bin` | 2 | 512 | `e5650d720a59…` | `modem/image`, `modem/image/sdx55m` |
| `efs2.bin` | 2 | 512 | `b00cc0ff1d62…` | same two paths |
| `efs3.bin` | 2 | 512 | `b20a57134dc4…` | same two paths |
| `modemr.jsn` | 2 | 562 | `17b878530e83…` | same two paths |
| `ipa_fws.mdt` | 1 | 7,020 | `ae1cb9162beb…` | `vendor/firmware` |
| `modem.img` | 1 | 192,278,528 | `4247dd4ee3e6…` | `radio` |

9 rows / 6 filenames / 6 md5 / 6 distinct sizes / 192,289,182 B total. The
four small files are each duplicated across two `db_path` values, so 9 rows
represent **6 distinct payloads** `[F]`. All 9 rows match byte-identical local
payloads (md5 + size): the four FAT-resident files appear under both
`modem-fat-lfn/` (long names) and `modem-fat/` (8.3 short names), while
`ipa_fws.mdt` and `modem.img` appear at their tree locations `[F]`.

## 2. FAT16 container `[F]`

`modem.img` has a FAT16 boot sector: OEM `MSDOS5.0`, 4,096 B/sector, 4
sectors/cluster, 1 reserved sector, 2 FATs, 512 root entries, signature
`0x55aa` `[F]`. Its 192,278,528 B size is 46,925 sectors of 4,096 B exactly
`[I]`. It is a filesystem container, not an ELF image `[F]`.

## 3. EFS files and service registry `[F]`

The three `efs*.bin` files are 512 B each with distinct md5s; first-8-byte
samples: `efs1.bin` `1000000003000000`, `efs2.bin` `1100000003000000`,
`efs3.bin` `1400000003000000` `[F]`. `modemr.jsn` is a 562-B UTF-8
service-registry JSON: `sr_version` 1.1.1, `sr_domain` `{soc: mdm, domain:
modem, subdomain: root_pd, qmi_instance_id: 165}`, one `sr_service` provider
`tms`/`servreg` `[F]` — the same manifest pattern as `cdspr.jsn` (#1504), with
a different SoC domain and QMI instance `[I]`.

## 4. `ipa_fws.mdt` ISA correction `[F]` / `[I]`

`ipa_fws.mdt` carries `db_type=ELF64`, but parsed bytes show ELF32 LE (`EI_CLASS=1`),
`e_type=2` (`ET_EXEC`), `e_machine=164` (gABI `EM_QDSP6`, Qualcomm DSP6),
`e_shoff=0` `[F]`. The database tag is wrong, just as for `a650_zap.mdt` in
the `gpu` family (#1505) `[I]`. No `ipa_fws.bNN` segments appear in this family
or in the corpus, so no SHA-384 slot law can be verified here `[N]`/`[U]`.

## 5. Honest negatives `[U]`

- No decoder is claimed for the 512-B EFS files; only sizes, md5s and hex
  samples are reported `[F]`/`[U]`.
- The FAT directory structure was not fully enumerated; only the four
  matrix-indexed files and their short-name mappings are reported `[F]`.
- `db_type=CELL_WIFI_GPS_BLUETOOTH` on `modem.img` is a database tag, not a
  parsed container fact `[I]`.
- Internal contents of the 192 MB FAT image are `[U]`; no partition decoding
  beyond the boot sector is asserted.

## 6. Status

The `modem` family on OnePlus_8 is **present**: 9 rows / 6 payloads, all
matched locally. The substantive results are the 9→6 path-duplication
collapse, the FAT16 geometry of `modem.img`, the service-registry manifest, and
the corrected ELF32/QDSP6 identity of `ipa_fws.mdt` (contradicting `ELF64`).
Deep decoding remains `[U]`.
