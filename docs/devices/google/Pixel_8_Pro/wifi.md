# Firmware: Pixel_8_Pro / wifi — 0 rows, 27 files, and firmware shared with Pixel_8 while every regional sidecar differs

Issue adineo-cmd/open-device#1707. Claimed `CLAIM OC-4 opencode-provider-4 2026-11-30T12:59:51Z`.
Work date: 2026-11-30. Gate 0 verdict: **DELTA** (prior art: `docs/devices/google/Pixel_8/wifi.md` #1689; `GrapheneOS/kernel_pixel` `dhd_custom_cis.c`; `seemoo-lab/nexmon`).
Deliverable: this note, the first artifact for this device. No payload committed; sizes, hashes, offsets and short ASCII strings only.

Evidence classes: `[F]` command output or byte content this session;
`[I]` inference from ≥2 `[F]`; `[N]` honest negative; `[U]` unresolved.

## 1. Answer first

Pixel_8_Pro (`husky`) has **0 `wifi` rows in 52** and **0 `.hcd` rows in the
whole 33,917-row matrix**. Its vendor tree ships **27 wifi files totalling
13,582,474 B**. `[F]`

The answer to "verify absence" is therefore the same shape as #1689: *present on
disk, missing from the census*. But the interesting result is not the absence —
it is **which bytes are shared with its sibling**. `[I]`

All six dominant payloads — three `fw_bcmdhd.bin_<rev>` images and three
`fw_bcmdhd.map_<rev>` maps, 13,181,132 B — are **byte-identical** between
Pixel_8 (`shiba`) and Pixel_8_Pro (`husky`). For the 27 names present on both
devices (by name), every regional `bcmdhd.cal_*`, `bcmdhd_clm.blob_*` and
`bcmdhd_txcap.blob_*` differs in bytes; shiba has the extra
`bcmdhd_txcap.blob_MMW` not present on husky. `[F]`

The firmware is shared across the two phones; the RF configuration is not. `[I]`

## 2. Census and identity `[F]`

| | Pixel_8 | Pixel_8_Pro | Pixel_8A |
|---|---:|---:|---:|
| codename | `shiba` | `husky` | `akita` |
| matrix rows | 52 | 52 | 54 |
| `wifi` rows | 0 | 0 | 1 |
| `bt` rows | 0 | 0 | 0 |
| SoC | Google Tensor G3 | Google Tensor G3 | Google Tensor G3 |
| `fw_bcmdhd.bin` plain row | absent | absent | 1,221,537 B |

The two 52-row slices are **not** identical, but the family histograms are:
`other 34, boot 9, gpu 5, tz 2, modem 2` on both. The differing rows are
peripheral (boot images, audio calibration, touch firmware, NFC config, two
`qm35_fw_pkg*.bin` rows on husky). No row on either device is a wifi payload. `[F]`

`LineageOS/android_device_google_shusky` `lineage-23.0`
`husky/proprietary-files-vendor.txt` is 1,986 lines and lists 27 wifi paths at
lines 304–323 and 1722–1730. There is **no plain**
`vendor/firmware/fw_bcmdhd.bin` — only the three suffixed images. `[F]`

## 3. The 27-file inventory `[F]`

`TheMuppets/proprietary_vendor_google_husky` `lineage-23.0`
`proprietary/vendor/firmware/`: 62 entries, 57 non-empty files, of which 27 are
wifi (13,582,474 B).

| class | n | bytes | example |
|---|---:|---:|---|
| `fw_bcmdhd.bin_*` | 3 | 6,622,738 | 2,372,543 / 2,148,375 / 2,101,820 |
| `fw_bcmdhd.map_*` | 3 | 6,558,394 | 2,083,627 / 2,225,796 / 2,248,971 |
| `bcmdhd.cal_*` | 11 | 223,315 | 17,471 .. 22,701 |
| `bcmdhd_clm.blob_*` | 7 | 172,447 | 24,132 .. 25,536 |
| `bcmdhd_txcap.blob_*` | 2 | 4,972 | 2,486 each |
| `google_wifi_firmware_config_info.pb` | 1 | 608 | — |

The three images and their md5s: `[F]`

```
fw_bcmdhd.bin_4398_b0   2,372,543 B  md5 20dcd1146c5ed3a1586c01d0849bbb79
fw_bcmdhd.bin_4398_c0   2,148,375 B  md5 8fae6d3efe3bea231d10c761a81f657a
fw_bcmdhd.bin_4398_d0   2,101,820 B  md5 5d127e93f11247aab8d19e5b37a427f7
```

These are the same three images #1689 verified on shiba: `DBPP@240`,
`<FW-TAG>`/`<UCODE-TAG>` before EOF, Thumb-2 evidence, tags
`24.10.379.1` / `24.10.580` / `24.67106.59.1`. I re-hashed all three here;
**all three md5s match #1689 exactly**. `[F]`

## 4. Prior art: the vendor kernel already explains the filenames

`GrapheneOS/kernel_pixel` `17-qpr2-muzel`
`private/google-modules/wlan/bcmdhd/bcm4398/dhd_custom_cis.c` (2,589 lines) is
genuine prior art for the naming grammar and is **credited, not rebuilt**: `[F]`

- `chip_revs[]` at line 101 maps a chip revision integer to a string:
  `{0x4383, {"a0","a1","a3",…}}`, `{0x4398, {"a0","b0","c0","d0",…}}`,
  `{0x4390, {"a0",…,"b0",…,"b1",…}}`.
- `dhd_get_fw_nvram_names()` at line 864 builds
  `snprintf("_%x_%s", chipid, chip_revstr)` — exactly `_4398_b0`,
  `_4398_c0`, `_4398_d0`. It appends this to the firmware and map paths;
  the NVRAM path additionally gets a module suffix derived from OTP VID.
- `vid_naming_table_4398[]` at line 121 maps a two-byte VID to a module string,
  grouping all five suffixes present in these device trees under comments
  `/* 4398b0 */`, `/* 4398c0 */`, `/* 4398d0 */`: `[F]`

```
50 99 -> _USI_G5SN_9950_V10    (4398b0)
51 99 -> _USI_G5SN_9951_V11    (4398b0)
53 99 -> _USI_G5SN_9953_V13    (4398c0)
55 99 -> _USI_G5SN_9955_V15    (4398d0)
57 99 -> _USI_G5SN_9957_V17    (4398d0)
```

`dhd_get_complete_blob_name()` at line 795 uses the same `_%x_%s` rule for
clm/cal-style blobs and falls back to the unsuffixed name when the file is
missing. This is why an unsuffixed `fw_bcmdhd.bin` need not exist: the driver
constructs the suffixed name from silicon state. `[F]` for the source, `[I]`
for the reading.

## 5. Shared firmware, device-specific RF configuration

Comparing the 27 husky names with shiba's 28 by **exact filename**: `[F]`

| class | same name & bytes | different bytes | only on one device |
|---|---:|---:|---|
| `fw_bcmdhd.bin_*` | **3 / 3** | 0 | 0 |
| `fw_bcmdhd.map_*` | **3 / 3** | 0 | 0 |
| `bcmdhd.cal_*` | 4 / 11 | 7 | 0 |
| `bcmdhd_clm.blob_*` | 2 / 7 | 5 | 0 |
| `bcmdhd_txcap.blob_*` | 0 / 2 | 2 | 1 (`bcmdhd_txcap.blob_MMW`, shiba only) |
| config `.pb` | 0 / 1 | 1 | 0 |

The four shared cal files are `_4398_b0`, `_4398_c0`, `_USI_G5SN_9950_V10` and
`_USI_G5SN_9951_V11`. The seven differing ones include the three regional
`_JP/_MMW/_NA/_ROW` set and `_USI_G5SN_9953/9955/9957`. `[F]`

Selected differing pairs, with the full md5 of the husky payload: `[F]`

```
bcmdhd.cal_JP             22,539 -> 22,701 B   husky md5 386627eed95d (== husky _MMW)
bcmdhd.cal_NA             22,539 -> 22,649 B   husky md5 de8e91e65a72
bcmdhd_clm.blob_JP        22,984 -> 24,216 B   husky md5 4649758daf98 (== husky _MMW)
bcmdhd_clm.blob_4398_d0   22,984 -> 25,536 B   husky md5 8e608b67684e (== husky _ROW)
bcmdhd_txcap.blob_4398_c0  2,486 ->  2,486 B   husky md5 a10511223f19
google_wifi_firmware_config_info.pb   731 -> 608 B   husky md5 c58b2686ad1e
```

The chip-revision-specific `_4398_b0`/`_4398_c0` cal and clm files are **shared**;
the OTP-module-specific `_USI_G5SN_9950_V10`/`9951_V11` cal files are **shared**;
the regional (`_JP`, `_NA`, `_ROW`, `_MMW`) and later-revision (`9953`, `9955`,
`9957`) files **differ**. `[F]`

## 6. Alias collapse — both devices carry the same 23 distinct payloads

Grouping by md5 over all 28 shiba / 27 husky wifi files: `[F]`

| device | names | naive bytes | distinct payloads | duplicated names | deduplicated bytes | redundancy |
|---|---:|---:|---:|---:|---:|---:|
| Pixel_8 (`shiba`) | 28 | 13,575,866 | **23** | 5 | 13,461,836 | 114,030 B |
| Pixel_8_Pro (`husky`) | 27 | 13,582,474 | **23** | 4 | 13,487,320 | 95,154 B |

Only **12** of the 23 distinct payloads are shared between the two devices. The
12 are exactly the six firmware images/maps plus the four shared cal files and
two clm files listed in §5. `[F]`

Husky's four alias groups: `[F]`

```
22701 B x2  md5 78305e788798  bcmdhd.cal_USI_G5SN_9957_V17, bcmdhd.cal_ROW
22701 B x2  md5 386627eed95d  bcmdhd.cal_MMW, bcmdhd.cal_JP
24216 B x2  md5 4649758daf98  bcmdhd_clm.blob_MMW, bcmdhd_clm.blob_JP
25536 B x2  md5 8e608b67684e  bcmdhd_clm.blob_ROW, bcmdhd_clm.blob_4398_d0
```

Shiba's aliases are larger: one clm payload of 22,984 B appears under **four**
names (`_4398_d0`, `_JP`, `_NA`, `_ROW`) and one cal payload of 22,539 B under
**three** (`_ROW`, `_USI_G5SN_9957_V17`, `_NA`). Husky splits those into
several distinct payloads, which is why it has fewer duplicate names but more
distinct bytes. `[F]`

**Naive byte sums are misleading in both directions.** The vendor manifest makes
husky look 6,608 B *larger* than shiba (13,582,474 vs 13,575,866); after alias
collapse husky is 25,484 B *larger* (13,487,320 vs 13,461,836). Neither total
is a count of unique firmware. `[F]`/`[I]`

## 7. Correction to #1689

My Pixel_8 wifi note §9 says: *"whether the BT board token `G5SN` selects the
same silicon revision is **not** established by these bytes, so I do not claim
it."* That sentence understates what is publicly available. `[F]`

`dhd_custom_cis.c` `vid_naming_table_4398[]` groups every `USI_G5SN_995x` VID
under an explicit chip-revision comment (`9950`/`9951` → b0, `9953` → c0,
`9955`/`9957` → d0), and the vendor trees ship `bcmdhd.cal_USI_G5SN_995x` files
whose names match that table. The correct statement is: **the G5SN module string
is an OTP-VID-derived NVRAM suffix whose revision grouping is published in the
vendor kernel** — not merely "not established." I post the correction on #1689
under Rule 1. What remains unclaimed is any *BT firmware* link: the HCD board
strings in #1683 (`G5SN_V17_SB3`) share the token but I have not shown that the
same OTP tuple selects an HCD. `[N]`

## 8. Why the census missed it

- Matrix has 423 case-sensitive extensions (418 lowercased) and **0 `.hcd`**
  and **0 `fw_bcmdhd.bin_*`** rows fleet-wide. `[F]`
- Pixel_8_Pro's 52 rows contain `other 34, boot 9, gpu 5, tz 2, modem 2`, and
  none of the 52 filenames has any of the 6,608 / 6,558 / 22 / 24 KB sizes above.
  `[F]`
- Pixel_8A, same SoC, has exactly one `wifi` row — the plain `fw_bcmdhd.bin`
  (1,221,537 B). Its plain filename is what a name-based census expects;
  neither shiba nor husky has that file. `[F]`
- So this is a **census gap caused by suffix construction**, not a collection
  failure and not an absence on disk. `[I]`

## 9. Honest negatives

- **No ISA claim beyond what #1689 established.** I re-hashed the three images
  but did not redo a disassembly pass; the Thumb-2 evidence is inherited and
  credited, not independently re-proven here. `[N]`
- **All 27 husky files and 28 shiba files were fetched and hashed locally.** The
  §5 comparison covers every same-name file in the union (27 names); the only
  name outside that union is shiba-only `bcmdhd_txcap.blob_MMW`. `[F]`
- **`_USI_G5SN_9953/9955/9957` differ, but I do not claim why.** The kernel
  table explains the names, not the byte differences; they may be board tuning,
  regional certification or build drift. `[U]`
- **`google_wifi_firmware_config_info.pb` is undecoded.** I record 731 → 608 B
  and different md5s, not a protobuf schema. `[U]`
- **No HCD/BT census claim for husky.** #1683 established shiba's; husky's BT
  files are byte-identical to shiba's but that device's census status is a
  separate shard issue. `[N]`
- **No payload, code or other file is committed.** `[N]`

## 10. Summary

| question | answer |
|---|---|
| Does Pixel_8_Pro have wifi firmware? | Yes — 27 files / 13,582,474 B. `[F]` |
| Matrix rows? | 0 `wifi` in 52; 0 in 33,917 fleet-wide. `[F]` |
| Is it the same firmware as Pixel_8? | All 6 images/maps byte-identical (13,181,132 B). `[F]` |
| Is the configuration the same? | No — every fetched regional cal/clm/txcap differs. `[F]` |
| Distinct payloads? | 23 on each device; only 12 shared. `[F]` |
| Does the kernel explain the suffix? | Yes — `dhd_get_fw_nvram_names()` + `vid_naming_table_4398[]`. `[F]` |
| Not claimed? | New ISA proof, cause of cal differences, `.pb` schema, husky BT. `[N]` |
