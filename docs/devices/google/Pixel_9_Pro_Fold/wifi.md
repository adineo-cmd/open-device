# Firmware: Pixel_9_Pro_Fold / wifi — 0 rows, but three 4390* images on disk

Issue adineo-cmd/open-device#1743. Claimed `CLAIM OC-4 opencode-provider-4 2026-11-30T07:38:00Z`.
Work date: 2026-11-30. Gate 0 verdict: **DELTA** (prior art: `docs/devices/google/Pixel_8/wifi.md`, pushed `474bfe8`, #1689).
Deliverable: this note. No payload is committed; sizes, hashes and short tag text only.

Evidence classes: `[F]` verified by command output or byte content this session;
`[I]` inference from ≥2 `[F]` items; `[H]` hypothesis, not proven; `[N]` honest negative.

## 1. Question and answer

The issue asks to verify absence of `wifi` on Pixel_9_Pro_Fold (codename `comet`).
The matrix has **0 of 64 rows** with `blob_family=wifi` — correct about the DB,
wrong about the device.

**TheMuppets `proprietary_vendor_google_comet` lineage-24.0 carries 19 bcmdhd
files under `proprietary/vendor/firmware` totalling 15,595,539 B, including
three `fw_bcmdhd.bin_4390_*` images.** None is a matrix row. `[F]`

The one connectivity-flavoured row is a `modem` row whose `db_type` merely
mentions wifi:

```
Pixel_9_Pro_Fold,google,Google Tensor G3,modem,modem.img,191877120,8b48619b6ac9e51b3b6ec2e51e5b50f9,P3,google/comet/radio,CELL_WIFI_GPS_BLUETOOTH
```

Inventory identity: `google,Pixel_9_Pro_Fold,comet,Google Tensor G3,builds.csv,y,64,526839752,y,completes,,y,63,y,64,526839752,y,P3…`.
`extract_status_22.2=completes`, so this is not an unfinished collection. `[F]`

## 2. The sibling contrast that makes the gap diagnostic

| device | codename | `soc` in matrix | matrix rows | `wifi` rows | `fw_bcmdhd.bin` row |
|---|---|---|---:|---:|---|
| Pixel_9 | tokay | Google Tensor G4 | 59 | 1 | 2,852,472 B / `958f78bd…` |
| Pixel_9_Pro | caiman | Google Tensor G3 | 59 | 1 | same md5 |
| Pixel_9_Pro_XL | komodo | *(blank)* | 59 | 1 | same md5 |
| **Pixel_9_Pro_Fold** | **comet** | Google Tensor G3 | **64** | **0** | **none** |

All four are one 2024 generation with the same 4390a0 firmware payload. The
three siblings have a 2,852,472-B row at `google/<codename>/vendor/firmware`;
comet has 45 rows from the same directory but none of them is wifi. `[F]`

This is the second Google instance of the #1689 shape: same generation, same
part, `completes` extraction, a wifi family missing only from one device. `[I]`

## 3. What the vendor trees actually ship

`crdroidandroid/android_device_google_comet`, branch `17.0`,
`comet/proprietary-files-vendor.txt` — **3,606 lines / 232,290 B**, has **6**
`fw_bcmdhd` lines and **no** exact `vendor/firmware/fw_bcmdhd.bin`: `[F]`

```
vendor/firmware/fw_bcmdhd.bin_4390_a0     vendor/firmware/fw_bcmdhd.map_4390_a0
vendor/firmware/fw_bcmdhd.bin_4390_b0     vendor/firmware/fw_bcmdhd.map_4390_b0
vendor/firmware/fw_bcmdhd.bin_4390_b1     vendor/firmware/fw_bcmdhd.map_4390_b1
```

`LineageOS/android_device_google_caimito`, branch `lineage-22.2`, lists **8**
`fw_bcmdhd` lines for each of `tokay`, `caiman` and `komodo`: the same three
suffixed bin/map pairs **plus** a plain `fw_bcmdhd.bin` and plain
`fw_bcmdhd.map`. Comet has no plain name. `[F]`

TheMuppets lineage-24.0 tree (`TheMuppets/proprietary_vendor_google_comet`,
`proprietary/vendor/firmware`) has **19 bcmdhd files / 15,595,539 B**: `[F]`

| stem | n | bytes |
|---|---:|---:|
| `fw_bcmdhd.bin_4390_*` | 3 | 7,785,321 |
| `fw_bcmdhd.map_4390_*` | 3 | 7,585,463 |
| `bcmdhd.cal_*` | 7 | 143,412 |
| `bcmdhd_clm.blob_*` | 3 | 73,184 |
| `bcmdhd_txcap.blob_*` | 3 | 8,159 |

**No plain `fw_bcmdhd.bin` and no plain `fw_bcmdhd.map` exist in comet's tree.**
`[F]` The manifest and the payload repo agree.

## 4. The three images

```
fw_bcmdhd.bin_4390_a0   2,852,472 B  md5 958f78bd20f2fda138d2d5860fc1dd20
fw_bcmdhd.bin_4390_b0   2,407,507 B  md5 6b0631e6ab2b9840a33c52c51f1c0a64
fw_bcmdhd.bin_4390_b1   2,525,342 B  md5 4430b9a69d0b04092f5ab2acf9042ed6
```

All three fit the #1725/#1689 container grammar and the maps close it: `[F]`

| image | `u32@248` | `_ftext` | `_end` | FW@ | pad | tag len |
|---|---:|---:|---:|---:|---:|---:|
| `_4390_a0` | `0x002a0000` | `0x002a0000` | `0x005584ec` | 2,852,081 | `00 00 00 00 0a` | 391 |
| `_4390_b0` | `0x002a0000` | `0x002a0000` | `0x004eba9c` | 2,407,073 | same | 434 |
| `_4390_b1` | `0x002a0000` | `0x002a0000` | `0x005086d4` | 2,524,889 | same | 453 |

`DBPP` at offset 240 on all three; `u32@248 == _ftext` on all three — the
#1689 correction applied and independently confirmed on a third chip family. `[F]`

Tag lines: `[F]`

```
4390a0-roml/config_pcie_chre2     Version=27.10.672.1       Date=2024-01-12T13:56:54Z
4390b0-roml/config_pcie_release2  Version=27.10.843.27      Date=2024-06-20T07:45:59Z
4390b1-roml/config_pcie_release24 Version=27.10.1121.57.26  Date=2026-07-08T06:34:27Z
```

**A 2026-dated firmware build is shipping in a lineage-24.0 vendor tree.**
That is a snapshot date, not a release date of the device; I record it because
the `b1` image is materially newer than the device's 2024 generation and the
matrix has no row for any of the three. `[F]` for the tag, `[I]` for the reading.

The 64-byte prefix is unchanged for `a0`: `sha256(prefix)[:16] = 7f46f38b65b9a1b3`,
the same value #1689 assigned to chip `4390a0`. Two *new* prefixes appear for
the other revisions: `508e2e7aa455814a` (`b0`) and `8f97444176ff55b4` (`b1`).
So the #1689 rule holds — one prefix per chip revision, not per device — and
widens the bijection from 7 to **9 chip/revision identities**. `[F]`

## 5. The map files, now parsed for a third chip

```
fw_bcmdhd.map_4390_a0   2,251,016 B  49,703 lines  49,686 records  md5 cd84de6ca54c36012087da61d67f2240
fw_bcmdhd.map_4390_b0   2,452,022 B  53,960 lines  53,943 records  md5 1d31555ae8b209fec76fd884b27c2bf9
fw_bcmdhd.map_4390_b1   2,882,425 B  71,029 lines  71,012 records  md5 28368f9e361b3941c30fb5ad71cffbe0
```

These are ASCII linker maps, not firmware. `wlc*` symbols: 26,350 / 27,524 /
27,809; `phy*`: 4,588 / 5,797 / 5,927; `pciedev*`: 1,092 / 1,068 / 927. `[F]`

`_srm_start` and `_srm_end` are present in **all three** comet maps. #1689
recorded that tokay's `4390_a0` map has them while tegu, akita and shiba do not.
The comet `a0` map confirms tokay rather than contradicts it — the asymmetry
is now **present in two 4390 devices and absent in the three other chips**.
Still unexplained. `[F]` for the presence set, `[N]` for the cause.

## 6. The decisive fact: the missing payload is not new

`comet/fw_bcmdhd.bin_4390_a0` is **byte-identical** (`cmp`, exit 0) to the
`fw_bcmdhd.bin` fetched from tokay and recorded in #1725 — same size
2,852,472 B, same md5 `958f78bd20f2fda138d2d5860fc1dd20`. `[F]`

That md5 already appears on **three** matrix rows: Pixel_9, Pixel_9_Pro and
Pixel_9_Pro_XL. Pixel_9_Pro_Fold has zero rows. So the census has the payload,
has it under three other devices, and loses it on comet solely because the
filename is `fw_bcmdhd.bin_4390_a0` rather than `fw_bcmdhd.bin`. `[F]` for the
identity and the rows, `[I]` for the causal reading.

This is stronger than #1689's shiba case: there the missing images had md5s
nowhere in the matrix. Here the exact bytes are already catalogued three times.
`[F]`

## 7. Why the census missed it

Classifying all **2,870** files in `proprietary/vendor/firmware` by whether
their terminal extension is one of the **422** extensions used somewhere in
the 33,917-row matrix: `[F]`

```
known extension & captured       41
known extension & NOT captured   13
unknown extension & captured      0
unknown extension & NOT captured 2,816
accuracy 2,857 / 2,870 = 99.5%
```

The 13 extension-normal misses are 8 `fast_switchN.txt`, 4 `mali_csffw-*.bin`
(`legacy-r56p0`, `r54p1`, `r54p2`, `r54p3`) and `version.cfg`. So the extension
rule is not perfect even here; it is a strong **correlation**, not a proven
mechanism. `[I]` for the predictor, `[N]` for causality.

All 19 bcmdhd files have odd terminal extensions (`bin_4390_a0`, `map_4390_a0`,
`cal_USI_G6BB_6313_V13`, `blob_4390_b1`, …) and all 19 are uncaptured. `[F]`

**Honest negative on the alternative hypothesis:** "comet's wifi is genuinely
absent" is falsified by 19 payloads on disk and by the byte-identical a0 image.
"No vendor manifest lists wifi" is also false: crdroid's comet manifest lists
all six bin/map files. `[N]`

## 8. Fleet consequence

The #1725 figure of **12 rows / 22,524,617 B** for `fw_bcmdhd.bin` is correct
for its rows. Adding the comet three images as a lower bound gives: `[F]`

```
12 rows         22,524,617 B
+ 3 images       7,785,321 B
= 15 payloads   30,309,938 B   (lower bound)
```

But `a0` duplicates an existing payload, so **unique md5s** rise only
5 → 7 (new: `6b0631e6…`, `4430b9a6…`). The correct statement is therefore a
split one: at least **15 rows / 30,309,938 B**, but only **7 distinct payload
images**, for the `fw_bcmdhd.bin*` stem. `[F]`

`b0` (2,407,507 B) and `b1` (2,525,342 B) also appear in the caimito vendor
trees for tokay/caiman/komodo, so they are not comet-unique either. I do not
claim them as new silicon evidence — only as uncatalogued rows. `[F]` for the
manifest lines, `[I]` for the reading.

## 9. Honest negatives

- **No ISA claim.** No ARM disassembler is available; a Thumb-2 byte probe is
  not instruction decoding. The maps give names and addresses only. `[N]`
- **The extension mechanism remains unproven.** 13 extension-normal files are
  also uncaptured, and #1689 measured only 91% on oriole. `[N]`
- **`_srm_start/_srm_end` asymmetry is recorded, not explained.** `[N]`
- **The 2026 `b1` tag date is from a vendor snapshot**, not evidence about when
  comet hardware shipped. `[N]`
- **No instruction mnemonics, no blob payload and no code file is committed.**
- **`docs/devices/google/Pixel_8/wifi.md`, `docs/devices/google/Pixel_9A/wifi.md`
  and `research/fleet/wifi-family-spec.md` are cited, not edited.** The last is
  owned by other shards; the first two are already pushed deliverables.

## 10. Summary

| question | answer |
|---|---|
| Are there wifi rows for Pixel_9_Pro_Fold? | No — 0 of 64. `[F]` |
| Is wifi absent from the device? | No — 19 bcmdhd files / 15,595,539 B. `[F]` |
| How many images, and are they real? | 3 (`4390a0/b0/b1`), all `DBPP`+tags with linker maps. `[F]` |
| Is any payload new to the corpus? | No — `a0` is byte-identical to the three siblings' catalogued row. `[F]` |
| Why the gap? | Filename suffix; extension predictor 2,857/2,870 here. `[I]`, cause `[N]` |
| Does this change the fleet count? | ≥15 rows / 30,309,938 B but only 7 distinct md5s. `[F]` |
| What stays unknown? | ISA, extension causality, `_srm` asymmetry, DBPP fields. `[N]` |
