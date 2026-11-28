# xiaomi Redmi_10S — `boot` family status (5 rows)

Analysis date: 2026-11-28. Analyst: OC-3 (issue [#1844](https://github.com/adineo-cmd/open-device/issues/1844)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `01fdb89`), `upstream-contribution/blob-database/device-inventory.csv` (249 rows), and in-repo prior art (principally `research/mediatek/rosemary-census.md` and my `Poco_12C/boot.md` #1772). No payload fetched in this issue; all ISA statements are **cited from the in-repo census**, not measured here. `websearch` HTTP 402.

**Verdict: the `boot` family is PRESENT as the complete 5-part AOSP+MTK bootloader set — 5 rows, 77,635,584 B, 5 distinct md5**, all `xiaomi/rosemary/radio`, all 4096-aligned.

Two results. (1) It is the **only** instance of its 5-filename shape in the 123-device fleet — shared with `Poco_12C` — and the two devices share **0 of 5 md5s**. (2) Compared against the independently fetched LineageOS payload manifest in the rosemary census, **3 of 5 sizes disagree**: `lk.img` −73,728 B, `preloader_raw.img` −4,096 B, `vbmeta.img` +4,096 B. The DB's `size_bytes` for the two OEM-signed bootloader stages is therefore not the 2026-11-04 nightly's partition size.

## 1. Device identity

| fact | value | source |
|---|---|---|
| model key | `Redmi_10S` | inventory [F] |
| vendor | `xiaomi` | inventory [F] |
| codename | `rosemary` | inventory [F] |
| `soc` | **blank** in inventory and matrix | [F] |
| actual SoC | MediaTek **MT6785 / Helio G95** | `rosemary-census.md` from LineageOS wiki + payload [F, prior art] |
| whole device | 89 rows | matrix [F] |
| `boot` rows | **5** / 77,635,584 B / 5 md5 | matrix [F] |

Family spread: `other` 80 · `boot` 5 · `wifi` 2 · `modem` 1 · `bt` 1 — **no `tz`, `gpu`, `adsp`, `cdsp` rows**. #1772 established that this sparse shape is the MTK counterpart of `Poco_12C` (`earth`); the MTK firmware lives in other partitions (`gz`, `tee`, `scp`, `sspm`, `spmfw`, `md1img`) that this census does not map to the `blob_family` taxonomy.

## 2. The 5 rows

| filename | bytes | md5 | `db_type` | ISA status |
|---|---:|---|---|---|
| `lk.img` | 1,781,760 | `e138d8680133f4d95e9b289a71c95dea` | `UNKNOWN` | **ARM32 / A32** — first word `0xea000007`, arm32 decode 83/256 vs thumb2 40/256 [F, rosemary census] |
| `preloader_raw.img` | 348,160 | `857bbe214cd6021f4a8d7094594684a4` | `UNKNOWN` | **ARM32** — code at 0xF4 `0xea000005`, SRAM load `0x200F10`, `sig_type=5` [F, rosemary census] |
| `boot.img` | 67,108,864 | `8a996a7d562c08c53c3bd356d1080ba1` | `BOOT` | AOSP boot image; not decompressed here |
| `dtbo.img` | 8,388,608 | `b66387c3e09826bb2dcc983a19afe76e` | `DTB` | AOSP DTB (format: `boot-dtb.md`) |
| `vbmeta.img` | 8,192 | `cbc81ba1b8d432520176c1ac1da27ed6` | `AVB` | AVB 1.0 |

Sum = **77,635,584 B**; 5 md5; 1 `db_path`; all 5 are 4096-aligned.

Note the `lk.img` row's `isa_identified` cell is a free-text string — `"mtk_hdr signed container (cert pair); ISA not lab-claimed"` — while the four other rows have it empty. The rosemary census (a real payload analysis) now supplies the ISA the cell says is not claimed. The matrix string is stale relative to that census; I report the census's [F] result, not a new measurement.

Reproduce:

```bash
python3 -I -c "
import csv
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
b=[x for x in r if x['device']=='Redmi_10S' and x['blob_family']=='boot']
print(len(b), sum(int(x['size_bytes']) for x in b), len({x['md5_db'] for x in b}))
print(all(int(x['size_bytes'])%4096==0 for x in b))
"
```

→ `5 77635584 5`, then `True`

## 3. Shape: 2 devices, 0 shared md5s

Of **123** `boot` devices, exactly **2** have a filename set equal to this one: `Poco_12C` (`earth`) and `Redmi_10S` (`rosemary`). They share **0 of 5 md5s** — every AOSP and MTK stage differs.

This complements #1772, which established that these are the only two MTK devices in the fleet and that they share 13 filenames overall with only **2** byte-identical rows (MT6631 FM-radio coefficients). The new statement is the *shape-level* one: the 5-file boot set is as unique as the device pair, and even the common AOSP `boot.img`/`dtbo.img`/`vbmeta.img` names hold different builds.

## 4. Cross-check against the independently fetched LineageOS manifest

`research/mediatek/rosemary-census.md` extracted `lineage-24.0-20261104-nightly-rosemary-signed.zip` (published 2026-11-04) and recorded exact partition sizes from the payload manifest. Side by side with this DB:

| file | census manifest B | DB `size_bytes` B | delta |
|---|---:|---:|---:|
| `lk.img` | 1,855,488 | 1,781,760 | **−73,728** |
| `preloader_raw.img` | 352,256 | 348,160 | **−4,096** |
| `boot.img` | 67,108,864 | 67,108,864 | 0 |
| `dtbo.img` | 8,388,608 | 8,388,608 | 0 |
| `vbmeta.img` | 4,096 | 8,192 | **+4,096** |
| **total** | **77,709,312** | **77,635,584** | **−73,728** |

Three of five disagree. The census manifest lists `vbmeta{,_system,_vendor}` at 4,096 each, whereas the DB carries one 8,192 B `vbmeta.img`; AOSP vbmeta is commonly padded/re-signed per build, so this one is expected. The two MTK-proprietary stages (`lk`, `preloader_raw`) are OEM-signed and the DB sizes are **smaller** than the nightly's by 73,728 B and 4,096 B respectively. The net total happens to differ by exactly −73,728 B because the two negative deltas offset the positive one.

**Interpretation [I]:** the DB captures a different build (or a different partition-layout revision) from the 2026-11-04 nightly. I cannot say which is "correct"; both are command-recorded facts. The practical consequence is that `size_bytes` here must not be quoted as the nightly's partition size — a caveat for anyone cross-linking the matrix to the rosemary census.

## 5. MTK container and ISA — cited, not re-derived

From `rosemary-census.md` [F, prior art]:

- `lk` ships in the **mtk_hdr** record chain (magic `0x58881688`, 512-byte headers, name at 0x08, extension record `0x58891689` with header size 0x200 and payload alignment 0x10). Its inner `lk` payload is **ARM32 Little Kernel**: first word `0xea000007` (`b #0x24`), arm32 decode 83/256 vs thumb2 40/256, chip table `MT6785V/CB/CC/CU/CV/WB`.
- `preloader_raw` uses the **GFH MMM-chain** (per U-Boot `mtk_image.h`): FILE_INFO `sig_type=5`, load address `0x200F10` (SRAM), BROM_CFG cfg_bits `0x90` (no ARM64 hand-off flag), code at 0xF4 = `0xea000005` (A32 branch). It is **ARM32**, RSA-signed with the dual-cert chain (cert1 1,709 B + cert2 957 B).
- The census's F-31/F-36 corrections (md1rom = MIPS32+MIPS16e, not nanoMIPS; md1dsp = MD32-class, not Coresonic) concern other partitions and are not re-derived here.

The two `db_type=UNKNOWN` cells are therefore not evidence of unknown format: they are the DB's fallback for genuinely **non-ELF** containers. This is consistent with the lead's "UNKNOWN is a fallback return, not a format label" commit, with the useful nuance that here the fallback happens to align with reality.

## 6. Honest negatives

1. **No payload fetched or parsed in this issue.** All ISA facts are [F, *from the in-repo census*], which did fetch bytes; I did not.
2. **`sha256_if_listed` empty on 5/5** rows; `interface_documented=n`. No independent hash in the DB.
3. **No explanation for the three size mismatches** beyond "different build/layout" [I]. I did not fetch the DB's source build.
4. **`boot.img` not decompressed** — no kernel version, ramdisk or AVB key info.
5. **Why the fleet's other 121 devices have no MTK stages is not determined here** — #1772 showed only 2 MTK devices; extraction scope vs platform prevalence is [OPEN].
6. **Web search unavailable** (HTTP 402).

## 7. Corrections for the lead (Rule 1 — not applied)

### 7.1 The `lk.img` `isa_identified` cell is stale

`isa_identified = "mtk_hdr signed container (cert pair); ISA not lab-claimed"` on the Redmi_10S `lk.img` row (and the Poco_12C row per #1772) is superseded by `research/mediatek/rosemary-census.md`'s byte-level A32 proof for this exact device. The cell could be updated to point at the census, with the caveat that the *container* statement remains correct.

### 7.2 Cross-source size comparison should be a standing check

For devices with an independent partition census (currently `FP6` and `Redmi_10S`), the DB's `size_bytes` disagrees on some OEM-signed stages. Here 3 of 5 differ. A one-line note in `recon.md` that `size_bytes` is source-build-specific — not a device invariant — would prevent misquoting. #1466 already established the column is mixed; this adds temporal/source variance on the same device.
