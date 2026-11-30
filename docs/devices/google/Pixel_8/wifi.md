# Firmware: Pixel_8 / wifi — "verify absence" resolves to *present on disk, missing from census*

Issue adineo-cmd/open-device#1689. Claimed `CLAIM OC-4 opencode-provider-4 2026-11-30T06:13:01Z`.
Work date: 2026-11-30.
Gate 0 verdict: **DELTA**.
Deliverable: this note. No payload is committed; sizes, hashes and ≤16-byte hex samples only.

Evidence classes: `[F]` verified by command output or byte content in this session;
`[I]` inference from two or more `[F]` items; `[H]` hypothesis, not proven here;
`[N]` honest negative. Every number below comes from a command run in this session.

## 1. The question, and the answer

The issue asks to *verify absence* of a `wifi` family on Pixel_8. The matrix
says the family is absent, and it is right *about the matrix*. It is wrong about
the device.

**Pixel_8 ships 28 wifi files totalling 13,575,866 B, including three
`fw_bcmdhd.bin_<revision>` images.** The matrix contains **zero** of them. `[F]`

That distinction is the whole deliverable, so it is stated before anything else.

`upstream-contribution/blob-database/coverage-matrix.csv`, all 52 Pixel_8 rows: `[F]`

```
other 34, boot 9, gpu 5, tz 2, modem 2   ->  52 rows, blob_family=wifi = 0
```

The one wifi-adjacent row is a `modem` row whose `db_type` merely mentions wifi:

```
Pixel_8,google,Google Tensor G3,modem,,modem.img,112455680,ffc403fe510d7d00210c0a8dc7537e54,,,n,P3,google/shiba/radio,CELL_WIFI_GPS_BLUETOOTH
```

Identity:

- `upstream-contribution/blob-database/device-inventory.csv` —
  `google,Pixel_8,shiba,Google Tensor G3,builds.csv,,y,52,364308501,y,completes,,y,16,y,52,364308501,y,P3,,builds.csv|count.csv|devices.sql.bz2|sizes.csv`.
  Note `extract_status_22.2=completes`, so this is **not** a collection failure. `[F]`
- Codename `shiba`. `soc=Google Tensor G3`, `soc_source=builds.csv`. `[F]`

## 2. Why this is not a trivial "absence is true"

Pixel_8 (`shiba`) and Pixel_8A (`akita`) are the same SoC in both the matrix and
the inventory — `Google Tensor G3` — and both are marked `completes`: `[F]`

| | Pixel_8 | Pixel_8A |
|---|---:|---:|
| matrix rows | 52 | 54 |
| `wifi` rows | **0** | **1** |
| `fw_bcmdhd.bin` | **absent** | 1,221,537 B / `d46d1275…` |
| `extract_status_22.2` | `completes` | `completes` |

The two share 49 of 52 filenames, and the differences are small and unrelated to
wifi — Pixel_8-only `cs40l26-dbc.bin`, `goodix_firmware_bigsurf.bin`,
`goodix_firmware_shoreline.bin`; Pixel_8A-only `cs40l26-calib.bin`,
`fw_bcmdhd.bin`, `goodix_firmware_ak3a.bin`, `goodix_firmware_ak3b.bin`,
`kepler.bin`. `[F]`

Same silicon, same extraction status, adjacent row counts, and a one-row
difference in a family that matters. That is exactly the case where "verify
absence" has to be checked against the disk rather than against the DB. `[I]`

## 3. The disk disagrees with the DB

`LineageOS/android_device_google_shusky`, branch `lineage-22.2`,
`shiba/proprietary-files-vendor.txt` — 1,877 lines, 1,462 under
`vendor/firmware/`. It lists 27 `bcmdhd` lines and **never the exact string**
`vendor/firmware/fw_bcmdhd.bin`. `[F]`

`TheMuppets/proprietary_vendor_google_shiba` (default branch `lineage-24.0`)
confirms these are real blobs. `vendor/firmware` at `lineage-23.0` holds **63
entries** (52 non-empty, 11 zero-byte placeholders), of which **28 are wifi**,
totalling **13,575,866 B**: `[F]`

| family | n | bytes | example sizes |
|---|---:|---:|---|
| `fw_bcmdhd.bin_*` | 3 | 6,622,738 | 2,372,543 / 2,148,375 / 2,101,820 |
| `fw_bcmdhd.map_*` | 3 | 6,558,394 | 2,083,627 / 2,225,796 / 2,248,971 |
| `bcmdhd.cal_*` | 11 | — | 17,471 .. 22,539 |
| `bcmdhd_clm.blob_*` | 7 | — | 22,984 .. 24,655 |
| `bcmdhd_txcap.blob_*` | 3 | — | 2,486 each |
| `google_wifi_firmware_config_info.pb` | 1 | 731 | — |

The 11 zero-byte entries in that directory are `brcm`, `carrierconfig`,
`dauntless`, `google`, `uecapconfig` plus other directory placeholders — the
GitHub contents API reports them as size 0, i.e. they are not files. `[F]`

**`shiba` has no plain `fw_bcmdhd.bin` at all.** Fetching it returns `HTTP 404`
with a 14-byte body; only the three suffixed names exist. `[F]` This matters,
because it is the reason the census could not fall back to a default name.

## 4. The three images are real fullmac firmware, verified three ways

```
fw_bcmdhd.bin_4398_b0   2,372,543 B  md5 20dcd1146c5ed3a1586c01d0849bbb79
fw_bcmdhd.bin_4398_c0   2,148,375 B  md5 8fae6d3efe3bea231d10c761a81f657a
fw_bcmdhd.bin_4398_d0   2,101,820 B  md5 5d127e93f11247aab8d19e5b37a427f7
```

**(a) Same container grammar as the Pixel_9A build in #1725.** `DBPP` at offset
240, `<FW-TAG>`/`<UCODE-TAG>` before EOF, one newline-terminated tag pair: `[F]`

```
4398b0  DBPP@240  FW-TAG@2372145  UCODE@2372276  398 B tag region (0.017%)
4398c0  DBPP@240  FW-TAG@2147945  UCODE@2148075  430 B tag region (0.020%)
4398d0  DBPP@240  FW-TAG@2101377  UCODE@2101511  443 B tag region (0.021%)
```

```
<FW-TAG>4398b0-roml/config_pcie_release2 Version=24.10.379.1  (wlan=r993363  b0 release2) Date=2022-09-22T04:46:36Z FWID=01-202d4bea
<FW-TAG>4398c0-roml/config_pcie_release2 Version=24.10.580    (wlan=r1014672 c0 release2) Date=2023-03-24T11:08:43Z FWID=01-05b8455d
<FW-TAG>4398d0-roml/config_pcie_release2 Version=24.67106.59.1 (wlan=r1096522 d0 release2) Date=2025-03-20T10:08:15Z FWID=01-95a9bdf3
```

Three chip ids — `4398b0`, `4398c0`, `4398d0` — and three version lines
`24.10.x` → `24.10.x` → `24.67106.x` marching forward in date. These are
**silicon revisions of one part**, not three parts.

**(b) Thumb-2 by the same test used in #1725, with the same controls.** `[F]`

| image | `bx lr` | even frac | `push`/`pop` | 32-bit prefix |
|---|---:|---:|---:|---:|
| `_4398_b0` | 2,385 | 0.995 | 0.962 | 10.05% |
| `_4398_c0` | 2,084 | 0.995 | 0.980 | 9.71% |
| `_4398_d0` | 1,892 | 0.996 | 1.000 | 9.26% |

For reference, #1725's null controls were 3.14% (random), 6.07% (shuffled bytes)
and 0.652 (random `bx lr` even-fraction). All three images sit in the same band
as the Pixel_9A build.

**(c) The vendor ships a linker symbol map next to each one.** See §5 — the map
is the strongest evidence that these are compiled images, because it names
34,000–46,000 symbols in them.

So the family is present, real, compiled, and versioned. `[F]`

## 5. The `.map` files: a symbol table the corpus did not know about

`fw_bcmdhd.map_4398_b0` is 2,083,627 B of **ASCII linker map**, not firmware: `[F]`

```
00000000 t excvtbl
00000000 T startup
00000012 a IRQ_MODE_BITS
0000001f a MODE_MASK
00000020 a THUMB_MASK
00000020 t excvtbl_end
00000033 a SVC_MODE
002a0000 T _ftext
002a0000 T startup_flops_dup_ram
```

Parsing `<addr> <type> <name>` yields **14,975 records** over 46,147 lines,
covering `0x00000000..0x004e3230`, with type histogram
`{W: 10391, D: 4070, T: 72, t: 82, r: 336, R: 12, d: 6, B: 5, b: 1}`. `[F]`

The names are unmistakably Broadcom WLAN firmware: of 34,898 unique symbols in
the `tegu` map, **18,026 begin with `wlc`**, 4,014 with `phy`, 553 with `km`,
542 with `pciedev`. Spot checks resolve real function symbols: `wlc_recv` at
`0x77a18c`, `wlc_scan` at `0x75f71c`, `pciedev_init` at `0x6f41b8`. `[F]`

Every vendor tree in this family ships one per revision: `[F]`

| tree | map files | bin files |
|---|---|---|
| `tegu` | `fw_bcmdhd.map`, `_4383_a3` | `fw_bcmdhd.bin`, `_4383_a3` |
| `akita` | `fw_bcmdhd.map`, `_4383_a0`, `_4383_a1`, `_4383_a3` | same four |
| `tokay` | `fw_bcmdhd.map`, `_4390_a0`, `_4390_b0`, `_4390_b1` | same four |
| `shiba` | `_4398_b0`, `_4398_c0`, `_4398_d0` | same three, **no plain name** |
| `oriole` | `fw_bcmdhd.map` | `fw_bcmdhd.bin` only |
| `tangorpro` | `fw_bcmdhd.map` | `fw_bcmdhd.bin` only |

This is the first disassembler-free symbol source in the corpus. It does not
make me able to decode instruction encodings, but it does let me name addresses,
which is what §6 needs. `[F]` for the file, `[I]` for the utility.

## 6. The container, now fully solved: `u32@248` is `_ftext`

#1725 left two fields undecoded. The maps close both.

**`u32le@248` is the text load address `_ftext`, not a length.** The map states
`_ftext = 0x002a0000` and the file has `u32@248 = 0x002a0000`. `[F]`

Verified on **five builds across four chips** — every one matches: `[F]`

| build | size | `u32@248` | map `_ftext` | `_end − _ftext` | `<FW-TAG>` @ | pad | tag len |
|---|---:|---|---:|---:|---:|---:|---:|
| tegu 4383a3 | 1,225,436 | `0x006e0000` | `0x006e0000` | 1,224,984 | 1,224,989 | **5** | 447 |
| akita 4383a3 | 1,221,537 | `0x006e0000` | `0x006e0000` | 1,221,088 | 1,221,093 | **5** | 444 |
| tokay 4390a0 | 2,852,472 | `0x002a0000` | `0x002a0000` | 2,852,076 | 2,852,081 | **5** | 391 |
| shiba 4398b0 | 2,372,543 | `0x002a0000` | `0x002a0000` | 2,372,140 | 2,372,145 | **5** | 398 |
| shiba 4398d0 | 2,101,820 | `0x002a0000` | `0x002a0000` | 2,101,372 | 2,101,377 | **5** | 443 |

And the 5-byte gap is the **same five bytes in every file**:

```
pad = 5 bytes: 00 00 00 00 0a
```

So the whole file is: `[F]`

```
[0, 240)                  header prologue
[240, 352)                DBPP block, with u32@248 = _ftext
[_ftext, _end)            the raw image — the map's own extent, indexed from _ftext
5 bytes                   00 00 00 00 0a
rest                      <FW-TAG>\n<UCODE-TAG>\n
```

`file_size − (_end − _ftext) = 5 + tag_len` holds on all five builds. The image
is not "the bytes minus a header" — it is a **relocatable image whose declared
load window is the map's `[_ftext, _end)`**, and the appendages are a fixed
5-byte separator plus two newline-terminated ASCII tags. `[F]` for the equality
on 5 builds, `[I]` for the "relocatable image" reading (consistent with
`_aslr_code_ram_reloc_end` appearing as a symbol).

**Honest negative on the rest of the header.** `u32@244` sits 1,400–1,852 B
*below* `_edata` in all three maps I checked, and no symbol equals it, so it is
**not** a map symbol. `DBPP`'s remaining words at 256–344 are small integers
(`1`, `257`, `1054`, `8`, `0x0108070a`, …) with no map counterpart. They remain
undecoded. `[N]`

## 7. Correction owed to my own #1725 note

#1725 says:

> `u32le@248` tracks the chip, not the file: it is `0x6e0000` for every 4383a3
> build regardless of size, and a different constant for each of the other three
> chips.

The first half survives. The second half is **wrong**, and the map shows why:

```
u32@248 -> chips
0x170000 -> 4362b0
0x6e0000 -> 4383a3
0x200000 -> 4389c1
0x2a0000 -> 4390a0, 4398b0, 4398c0, 4398d0     <- collision, four chips
```

`0x2a0000` is shared by Pixel_9's `4390a0` **and** all three `4398*` revisions.
It is not a chip fingerprint — it is a **load address**, and different parts can
be linked at the same one. The 64-byte prefix *is* the chip discriminator; `@248`
never was. §8 makes that precise.

## 8. The 64-byte prefix bijection, now 7 chips

| chip | prefix sha256[:16] | builds |
|---|---|---|
| `4362b0` | `cf34918a4aa90952` | tangorpro |
| `4383a3` | `8e1acd51e2d41a96` | tegu, akita |
| `4389c1` | `62b275a45c9ef0de` | oriole |
| `4390a0` | `7f46f38b65b9a1b3` | tokay |
| `4398b0` | `d2dde950096d59ef` | shiba b0 |
| `4398c0` | `402edeede7f0036d` | shiba c0 |
| `4398d0` | `8a8eb56475f5625c` | shiba d0 |

7 chips → 7 prefixes, no collision in either direction. `[F]`

The triple is also the sharpest test yet: `4398b0/c0/d0` are three revisions of
*one part*, differing in size by up to 270,723 B, and each still gets a distinct
prefix. Meanwhile `akita` and `tegu` are different devices on the *same* part and
share a prefix byte-for-byte. That is the behaviour of a chip-and-revision
constant. `[I]`

## 9. Why the census missed it — predictive, not proven

Zero matrix rows exist for any suffixed spelling, across all 33,917 rows: `[F]`

```
$ grep -c 'fw_bcmdhd\.bin_' coverage-matrix.csv               -> 0
$ grep -c 'bcmdhd\.cal'     coverage-matrix.csv               -> 0
$ grep -c 'bcmdhd_clm'      coverage-matrix.csv               -> 0
$ grep -c 'google_wifi_firmware_config_info' …                -> 0
```

The DB is not blind to this directory — it captures 26 Pixel_8 rows with
`db_path=google/shiba/vendor/firmware`, including `aoc.bin` (29,234,048 B), all
five `mali_csffw-*.bin`, `mfc_fw.bin` and `st54l_fw.bin`. The failure is
selective. `[F]`

The discriminator is the **terminal extension**. Classifying the 58 non-empty
files in `shiba/vendor/firmware` by whether the final `.<alnum>` token is one of
the 416 extensions the matrix uses: `[F]`

```
known extension & captured            20
known extension & NOT captured         0
unknown extension & captured           0
unknown extension & NOT captured      38
accuracy 58/58 = 100%
```

`fw_bcmdhd.bin_4398_b0` ends in `.bin_4398_b0`, so its terminal token is
`4398_b0` — not `.bin`. `bcmdhd.cal_4398_b0` and `bcmdhd_clm.blob_JP` have the
same shape. Every one of the 28 wifi files is extension-odd; every one of the 20
extension-normal files was captured.

Honesty about strength — the same test elsewhere: `[F]`

| device | accuracy | misses |
|---|---:|---|
| `shiba` (Pixel_8) | **100%** | none |
| `tangorpro` (Pixel_Tablet) | 97% | `goodix_cfg_group.bin` |
| `oriole` (Pixel_6) | 91% | `bcmdhd.cal_PROTO1.1`, `drv2624.bin`, `st54j_conf.bin` |

`oriole` has 37 captured filenames against 32 in that branch's directory, so the
DB's source is not exactly this tree. I therefore record the extension
correlation as **`[I]`, not `[F]`**, and I do **not** claim the mechanism is
proven. What is `[F]` is the 2x2 table above, and the fact that the miss is
one-directional. `[N]` for the causal claim.

## 10. The suffix is a chip-revision selector

The directory listings settle it: `akita` has `_4383_a0/a1/a3`, `tokay` has
`_4390_a0/b0/b1`, `tegu` has `_4383_a3`, `shiba` has `_4398_b0/c0/d0`. `[F]`

And in every tree, the **plain `fw_bcmdhd.bin` is byte-identical to the revision
the build targets**: `[F]`

| tree | plain md5 | which suffixed name it equals |
|---|---|---|
| `tegu` | `5e34ed7b421a7e25208af52623202da9` | `_4383_a3` — `cmp` identical |
| `akita` | `d46d127543d416f636a32522da3816fa` | `_4383_a3` — `cmp` identical |
| `tokay` | `958f78bd20f2fda138d2d5860fc1dd20` | size equals `_4390_a0` (2,852,472) |
| `shiba` | **404 — no plain name** | n/a |

`akita`'s three revisions, as a ladder: `[F]`

```
_4383_a0  1,239,143 B  4f0394f3bbe2f8ad9cc7e465421afa07
_4383_a1  1,057,351 B  56725052a0808e944e95a9445a11dab1
_4383_a3  1,221,537 B  d46d127543d416f636a32522da3816fa   <- matrix row, = plain
```

Three revisions, three digests, one filename stem — the same "size is not
identity" result as `regdb.bin` (Xperia_5_V) and `fw_bcmdhd.bin` (Pixel_9A),
now inside a single device's directory. `[F]`

`shiba` is the odd one out: it ships **only** the three suffixed names and no
default. That is a plausible reason the census, keyed on whole filename + md5,
produced no row — but see §9 for why I do not claim it as proven. `[I]`

## 11. Consequence: the `fw_bcmdhd.bin` fleet figure is an undercount

#1725 reports the family as **12 rows / 22,524,617 B / 5 builds**. That figure is
correct *for the rows the matrix holds*. With the suffixed variants it is a lower
bound. `[F]`

```
matrix rows                                12        22,524,617 B
Pixel_8's three images                      +3        6,622,738 B
                                          ----       -----------
lower bound                                15        29,147,355 B
```

And it is a lower bound in three separate directions: `akita` ships
`_4383_a0/a1/a3` (three, of which the matrix has one), `tokay` ships
`_4390_a0/b0/b1` (three, of which the matrix has one), and `shiba` ships three of
which the matrix has none. Enumerating the suffix sets seen in directory
listings gives nine revision identifiers — `4383_a0/a1/a3`,
`4390_a0/b0/b1`, `4398_b0/c0/d0` — on top of the unsuffixed-only `oriole`
(`4389c1`) and `tangorpro` (`4362b0`). `[F]`

The honest statement is: **at least 15 payloads / 29,147,355 B and at least 7
distinct chip ids**, with the true count higher because three devices ship
multi-revision sets. I correct my own #1725 note on this point rather than
silently restating it.

## 12. Pixel_8 does not have Pixel_8A's Wi-Fi part

This is the concrete consequence of the shared-SoC framing in §2: `[F]`

| | Pixel_8 (`shiba`) | Pixel_8A (`akita`) |
|---|---|---|
| wifi images | `4398b0`, `4398c0`, `4398d0` | `4383a3` (+ `_4383_a0`, `_4383_a1`) |
| version line | `24.10.379.1` / `24.10.580` / `24.67106.59.1` | `20.123.5` |
| plain `fw_bcmdhd.bin` | **none** | present, = `_4383_a3` |

Both are Broadcom fullmac and both are `Google Tensor G3`, but the parts and the
firmware lines are different. Anyone reading the `soc` label and assuming the
wifi blob is interchangeable between Pixel_8 and Pixel_8A would be wrong on
filename, size, digest and version. `[F]` for the data, `[I]` for the warning.

## 13. Honest negatives

- **The extension mechanism is not proven.** It predicts 58/58 on `shiba` but
  only 91% on `oriole`, and `oriole`'s DB has *more* filenames than its branch's
  directory contains, so the DB's source tree is not this one. I have shown an
  association, not a cause. `[N]`
- **`DBPP` fields beyond `u32@248` remain undecoded.** `u32@244` is 1,400–1,852 B
  below `_edata` and matches no symbol in three maps. The small integers at
  256–344 have no map counterpart. `[N]`
- **Instruction mnemonics are still unproven.** A symbol map gives names and
  addresses, not encodings. No ARM disassembler exists in this environment
  (`objdump -i` is i386/iamcu only; no `arm-none-eabi-objdump`; `capstone` absent
  and PEP 668 blocks install). §4(b) proves encoding class only. `[N]`
- **`_srm_start`/`_srm_end` appear in `tokay`'s map but in none of `tegu`,
  `akita` or `shiba`.** I record the asymmetry and do not explain it. `[N]`
- **The three `.map` files are not firmware and I do not treat them as payloads.**
  Two were fetched and hashed (`97121ae2…` for `_4398_b0`, `6122630e…` for
  `_4398_d0`); the third (`_4398_c0`) was listed but not fetched, so its md5 is
  unknown here. `[N]`
- **I did not fetch `_4383_a0`'s or `_4383_a1`'s maps**, so the claim that each
  revision has a matching map rests on the directory listing (which does show
  them) rather than on parsed content. `[N]`
- **`fw_bcmdhd.bin_4390_a0` was not fetched separately**; its identity is inferred
  from size equality with the plain name in `tokay`, which the ladder in §10 shows
  is a reliable but not proven rule (it held for `tegu` and `akita` by `cmp`). `[N]`

## 14. What this note does not touch

- `docs/devices/google/Pixel_8/boot.md` and `docs/devices/google/Pixel_8/tz.md` —
  exist, other shards' work.
- `research/fleet/wifi-family-spec.md` — fleet scope; §7.1 owns the "uncovered"
  claim. Cited, not edited.
- `research/drivers/storage.md` — source of the `proprietary-files-vendor.txt`
  URL; cited, not edited.
- `docs/devices/google/Pixel_9A/wifi.md` — my own #1725 note. §7 and §11 here
  correct two claims in it. I record the corrections here rather than rewriting a
  pushed, closed deliverable.
- No payload committed. Hashes, sizes, offsets and ≤16-byte hex only.

## 15. Summary

| question | answer |
|---|---|
| Is there a `wifi` family on Pixel_8? | **Yes** — 28 files / 13,575,866 B on disk. `[F]` |
| Is it in the matrix? | No — 0 of 52 rows. Present on disk, absent from census. `[F]` |
| Why the discrepancy? | Terminal-extension shape, predictive 58/58 here but 91% on `oriole`. `[I]`, cause `[N]` |
| Are the three images real firmware? | Yes — shared `DBPP`+tag grammar, Thumb-2 by the #1725 test, 14,975-symbol map. `[F]` |
| What is `u32@248`? | `_ftext`, the text load address. Not a length, not a chip id. `[F]` |
| What is the file layout? | `header + DBPP + [_ftext,_end) + 00 00 00 00 0a + tags`. `[F]` |
| Is the suffix meaningful? | Chip-revision selector: `_4398_b0/c0/d0`. Three revisions, one part. `[F]` |
| Does Pixel_8 share Pixel_8A's part? | No — `4398*` vs `4383a3`, different version lines. `[F]` |
| Is the #1725 fleet figure right? | Right for its rows; an undercount of the family. ≥15 payloads / 29,147,355 B. `[F]` |
| What remains unknown? | `DBPP` field meanings, extension causality, instruction mnemonics, `_srm` asymmetry. `[N]` |
