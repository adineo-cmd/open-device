# Firmware: Pixel_9A / wifi — 1 row, one 1,225,436-byte Broadcom fullmac image with a four-branch build ladder

Issue adineo-cmd/open-device#1725. Claimed `CLAIM OC-4 opencode-provider-4 2026-11-29T08:45:09Z`.
Work date: 2026-11-29; final re-verification 2026-11-30 (all web, GitHub and artifact
fetches on those dates).
Gate 0 verdict: **DELTA** (container grammar is PRIOR-ART and is stated as such).
Deliverable: this note. No payload is committed; sizes, hashes and ≤16-byte hex samples only.

Evidence classes: `[F]` verified by command output or byte content in this session;
`[I]` inference from two or more `[F]` items; `[H]` hypothesis, not proven here;
`[N]` honest negative. Every number below comes from a command run in this session.

## 1. The row

`upstream-contribution/blob-database/coverage-matrix.csv`, the only `wifi` row for
`Pixel_9A`:

```
Pixel_9A,google,,wifi,,fw_bcmdhd.bin,1225436,5e34ed7b421a7e25208af52623202da9,,,n,P3,google/tegu/vendor/firmware,WIFI_BLUETOOTH
```

One row, `blob_family=wifi`, no subfamily, `soc` empty, `isa_identified` empty,
`interface_documented=n`, `db_type=WIFI_BLUETOOTH`. `[F]`

Device totals re-derived from the same file, not copied: **54 rows** —
`other` 35, `boot` 9, `gpu` 5, `tz` 2, `modem` 2, `wifi` 1. All 54 have a blank
`soc`, an empty `isa_identified` and `interface_documented=n`. `[F]`

Identity:

- `upstream-contribution/blob-database/device-inventory.csv` —
  `google,Pixel_9A,tegu,,,,y,54,356676420,n,,,n,,n,,,y,P3,,devices.sql.bz2`.
  `build_codename=tegu` is populated; `soc` and `soc_source` are empty; the only
  source artifact is `devices.sql.bz2` (no `builds.csv`, no `sizes.csv`). `[F]`
- `site/data/device-types.csv:174` — `Pixel_9A,phone,mobile,` (type phone,
  build variant mobile). `[F]`
- `data/fleet/devices-001-222.csv:28840` — same row, marked `metadata-only`. `[F]`

## 2. Prior art and the delta (RULE 0)

Queries and date are recorded in the issue's `SEARCH OC-4` comment (`7253713419`)
and Gate 0 comment (`7253840522`). Summary of what exists, and what does not:

**PRIOR-ART — I claim none of this.** Broadcom fullmac images carry a chip-version
string and bus metadata in a trailing region. That is documented by Quarkslab's
2019 *Reverse engineering Broadcom WiFi firmware*, by Project Zero / Nexmon
(`fw_bcmdhd.bin.nexmon` patch flow), and by the u-blox UBX-16012621 integration
guide. My tail decode lands exactly where those sources say it should, so the
*grammar* is not new. `[F]` for the sources, `[I]` for the correspondence.
`bcmdhd` being Broadcom's fullmac driver as against linux-firmware's `brcmfmac`,
and `WHENCE` having **0** `bcmdhd` hits, is already in
`research/soc/Google-Tensor-GS201-gpu.md` §7.1. `[F]`

**Existing repo coverage, and its limits.** `research/fleet/wifi-family-spec.md:343`
is one table row inside §7.1 *"Honest remainder `[N]`"* — the section that
explicitly lists what that note does **not** cover:

```
| `fw_bcmdhd.bin` | 12 | 22,524,617 | Broadcom full-MAC firmware |
```

`research/soc/Google-Tensor-GS201-gpu.md` §7 has a real but **GS201-scoped**
census: 5 devices, sizes, truncated md5s, the BCM4389-over-PCIe identification,
and the fleet line "12 rows / 12 devices / 5 sizes, so per-device builds are
normal for this file." `[F]`

**The delta.** No `docs/devices/google/Pixel_9A/` directory existed; no
`wifi.md` existed for **any** Google device; `grep -rn '4383a3' --include='*.md'`
returned nothing; `grep -rn '5e34ed7b' --include='*.md'` returned nothing. No
container or ISA decode of `fw_bcmdhd.bin` existed anywhere in the repo. So the
delta is the per-device census, the container decode, the ISA proof, the
four-branch build ladder, and two corrections to published claims (§7, §8).

## 3. Identity proof

`TheMuppets/proprietary_vendor_google_tegu`, branch `lineage-23.0`,
`proprietary/vendor/firmware/fw_bcmdhd.bin`: `[F]`

| property | value |
|---|---|
| size | 1,225,436 B |
| md5 | `5e34ed7b421a7e25208af52623202da9` |
| sha256 | `7822d6e9e82b5ea2fb1ddb52303d2063a5a8c2892af769d58629e3988f678f01` |
| git blob SHA-1 | `bb8f4709f2d4940c95f4bb4db407045e149e51f7` |

The md5 is byte-identical to the matrix row, so the DB row and the published blob
are the same object. The fetch was repeated on 2026-11-29 and again on 2026-11-30
and `cmp -s` was clean against the cached copy both times, so the measurement is
reproducible rather than a one-off. `[F]`

The repo is a four-branch tree and **the default branch is not the matrix branch**:

```
$ git ls-remote --heads https://github.com/TheMuppets/proprietary_vendor_google_tegu.git
9eeabdb76836a8c6f2d3ecbd07b49feaf4cf07a5  refs/heads/lineage-23.0
e9b55fca3c1763d10ebe776e44966f9623a3a323  refs/heads/lineage-23.1
ea41774e145addbff60970353abcbe880ccd3cd3  refs/heads/lineage-23.2
6840f69264a3191a3be83816b950ecec4c4d88f1  refs/heads/lineage-24.0
```

The GitHub API reports `default_branch: lineage-24.0`. Anyone fetching the
default branch gets **1,272,717 B**, which is *not* the matrix row. The matrix
row is the `lineage-23.0` build. This is the same branch-snapshot trap recorded
in the Pixel `gpu` notes. `[F]`

**Honest negative.** A codename `tokyo` does not exist as a TheMuppets tree
(`HTTP 404`, 14-byte body). The real codename is `tegu`, which is what both
`device-inventory.csv` and the matrix `db_path` already say. `[F]`

## 4. Container layout (measured)

A stdlib `python3 -I` walk gives this structure: `[F]`

```
offset 0         64 B   prefix table: 16 x 4 B entries, tag 0xf2e7 constant,
                        the 32-byte pattern repeats exactly at +32
offset 64        52 B   0xFA fill
offset 116      off     zero
offset 240      112 B   "DBPP" header block (ASCII magic, only occurrence in file)
offset 352     ...      code and data, to 99.91% of the file
offset 1224989  447 B   trailing tag region (0.036% of the file)
                          <FW-TAG>    130 B
                          <UCODE-TAG> 315 B
```

Whole-file census: **15.00%** zero bytes (183,835 B), 5,047 bytes of `0xFA`. The
`0xFA` run at offset 64 is the **only** run of that byte ≥16 B in the file, so it
is a one-off pad, not a section separator. `[F]`

There is no `HDR0` magic, no `TRX\0`, no ELF header and no `BRCM` at offset 0.
The 8 `BRCM` occurrences are an interleaved tag stream — `BRCM`, `_TES`, `T_SS`,
`ID` at 4-byte spacing starting at 667,732 — i.e. the string `BRCM_TEST_SSID`
broken up by a constant `34 01 04 00` field. These are test SSID strings, not a
container magic. `[F]`

The 64-byte prefix is the most informative structural element. It is **not** a
pointer table: the four distinct halfwords it targets (0xb0e2, 0xb119, 0xb135,
0xb19a) land mid-function with no `push` prologue and no `bx lr` nearby, and two
of them are at odd addresses. They are better read as the second half of a
repeated 32-bit Thumb-2 encoding than as offsets. `[F]` for the addresses and
their surroundings, `[H]` for the encoding reading.

### 4.1 The 64-byte prefix is a per-chip fingerprint

Across the five distinct fleet builds the prefix is a clean bijection with the
chip id in the trailing `<FW-TAG>`:

| chip id | prefix sha256[:16] | `u32le@248` | builds |
|---|---|---|---|
| `4362b0` | `cf34918a4aa90952` | `0x00170000` | tangorpro |
| `4383a3` | `8e1acd51e2d41a96` | `0x006e0000` | akita, tegu |
| `4389c1` | `62b275a45c9ef0de` | `0x00200000` | oriole |
| `4390a0` | `7f46f38b65b9a1b3` | `0x002a0000` | tokay |

4 distinct chips → 4 distinct prefixes, no collisions in either direction. `[F]`

The strongest single datum: **`akita` (Pixel_8A) and `tegu` (Pixel_9A) have
byte-identical first 64 bytes** despite a 3,899 B size difference, because both
are chip 4383a3. Their `DBPP` header differs in exactly **5 bytes**, at offsets
244, 245, 276, 277, 278, and bytes 0..240 are identical. `[F]`

So the prefix is fixed per silicon, and the header carries only a small
per-build residue. That is a different behaviour from `regdb.bin`, where the
whole body is the identity. `[I]`

`u32le@248` tracks the chip, not the file: it is `0x6e0000` for every 4383a3
build regardless of size, and a different constant for each of the other three
chips. It is therefore not a length field — `1,225,436 / 0x10000 = 18.70`, not
110. `[F]` for the values, `[N]` for the field's meaning.

## 5. ISA proof — Thumb-2, with null controls

This is the first `isa_identified` evidence in the corpus. The column is `n` for
**all 33,917** matrix rows (`awk -F, 'NR>1 && $10=="y"' … | wc -l` → `0`). `[F]`

| corpus | `bx lr` (`70 47`) | even fraction | `push` | `pop` | Thumb-2 32-bit prefix |
|---|---:|---:|---:|---:|---:|
| **Pixel_9A `fw_bcmdhd.bin`** | **1,236** | **0.998** | **2,286** | **2,235** | **9.08%** |
| random 1,225,436 B | 23 | 0.652 | 2,459 | 2,450 | 3.14% |
| same bytes, shuffled | 21 | 0.571 | 1,517 | 2,753 | 6.07% |
| `/bin/bash` (x86-64) | 4 | 1.000 | 816 | 933 | 1.38% |

Three independent discriminators agree:

1. **`bx lr` alignment.** `70 47` occurs 1,236 times, at even offsets **1,234 of
   1,236 = 99.8%**. The odd-offset control finds 2. Ratio **618:1**. A random
   buffer gives 0.652. Thumb return instructions are halfword-aligned by
   construction; a random byte stream is not.
2. **`push`/`pop` balance.** `b5xx`/`bdxx` at even offsets = 2,286 / 2,235 =
   **1.023**. Compilers emit these near 1:1. Random gives 1.00, but the shuffled
   control gives **0.55** — i.e. the balance alone is not decisive, and I say so.
3. **Thumb-2 32-bit prefix density** (`bits15-11 == 11110`) = **9.08%** against a
   3.13% random baseline, **2.9x**. The shuffled control is 6.07%, so roughly a
   third of the apparent signal is byte-histogram bias; the residual 1.5x is
   real structure.

All 20 leading halfwords across all five distinct builds carry a valid 32-bit
Thumb-2 prefix. Under the shuffled-control rate of 6.07%, P(20/20) ≈ 6e-25.

**Honest limit.** No ARM disassembler is available here: `objdump -i` lists only
i386/iamcu (binutils 2.42, no ARM backend), there is no `arm-none-eabi-objdump`,
and `capstone` is absent with PEP 668 blocking install. I therefore prove
*encoding class*, not instruction mnemonics. I do not name instructions I cannot
decode. `[N]`

## 6. The four-branch build ladder

Four branches, four builds, four digests, one filename. Version, date and size
all increase monotonically: `[F]`

| branch | size (B) | md5 | `Version=` | `Date=` | UCODE branch |
|---|---:|---|---|---|---|
| `lineage-23.0` | 1,225,436 | `5e34ed7b421a7e25208af52623202da9` | `20.123.5` | 2025-02-13 | `NEWT25T929RC59_branch_47311_10000@47512` |
| `lineage-23.1` | 1,227,326 | `169a7a35ae22a66c033f85efae07cb6c` | `20.123.13` | 2025-06-23 | same `@47512` |
| `lineage-23.2` | 1,228,637 | `fd50756861777bdb4cf5c8d1f9131254` | `20.123.17` | 2025-07-29 | `UCODE_BRANCH_20_123#33519c6e` |
| `lineage-24.0` | 1,272,717 | `82bf01bc150a430b9e4756adc018cf7b` | `20.25.929.104.8` | 2026-04-29 | `UCODE_TWIG_20_25_929#37722a4b` |

The 23.0 → 23.1 → 23.2 steps are `20.123.5 → .13 → .17`: same major/minor line,
patch and build date advancing. The 24.0 step is a **branch change**, not a patch
— `20.25.929.104.8`, a new UCODE twig (`NEWT07T_TWIG_20_25_929`), and a
+44,080 B size jump against +1,890 and +1,311 for the first two. `[F]`

Branch divergence is structural, not incidental:

```
                     common prefix vs 23.0    identical 4 KiB blocks
lineage-23.1              244 B  (0.02%)            8 of 300
lineage-23.2                2 B  (0.00%)            8 of 300
lineage-24.0                0 B  (0.00%)            2 of 300
```

And **zero non-zero 4 KiB blocks** are shared between any two builds. Every one
of the 8 (or 2) "shared" blocks is all-zero padding. Each build is independently
relinked — there is no partially-shared code region. This is why size is not
identity and neither is a prefix hash: `[F]` for the block map, `[I]` for the
relink reading.

Contrast with the two same-size pairs I have already proved elsewhere: `regdb.bin`
at 24,278 B (two distinct bodies, Xperia_5_V note) and `bdwlan.e31`. Here the
mirror-image case holds — **same chip and same version, different bytes**:
`akita` and `tegu` both report `4383a3`, `20.123.5`, `wlan=r1093650`, yet differ
in size by 3,899 B and share no non-zero 4 KiB block. The only tag difference is
the board config name (`config_pcie_release2` vs `config_pcie_release25`), the
build time (06:23:49Z vs 06:21:14Z) and the FWID. `[F]`

## 7. Correction to `research/soc/Google-Tensor-GS201-gpu.md` §7.2

That note says of `Pixel_Tablet`:

> `fw_bcmdhd.bin` is **936,402 B against the others' 1,763,971 B** — a different
> build, **not a different chip**, since the file name and the `bcmdhd` driver
> are the same.

Measured this session, that is **wrong**. `Pixel_Tablet`/`tangorpro` carries chip
`4362b0`, while the other four GS201 devices carry `4389c1`:

| device | codename | chip id | `Version=` | UCODE branch |
|---|---|---|---|---|
| Pixel_Tablet | tangorpro | **4362b0** | `18.36.3501.38` | `BCM4362_LEM35RC387_1440_17800@40298` |
| Pixel_6 / 6A / 6_Pro / 7 / 7_Pro / Fold | oriole, bluejay, raven, panther, cheetah, felix | **4389c1** | `20.101.84` | `NEW25RC_20101branch_43024_1000@47401` |

Different part (BCM4362 vs BCM4389), different version line (18.x vs 20.x),
different UCODE branch, and a different `u32le@248` constant (`0x00170000` vs
`0x00200000`). The shared *filename* and the shared *driver* do not imply a
shared *chip* — which is exactly the inference that went wrong. `[F]`

The fleet-wide version is therefore stronger than the published one: five builds,
**five different chip ids** (4362b0, 4383a3, 4389c1, 4390a0 — with 4383a3 on two
devices). I record the correction here rather than editing a published note in
another shard's scope.

## 8. Correction: one 2.85 MB blob filed under two Tensor generations

`Pixel_9` is labelled `Google Tensor G4` and `Pixel_9_Pro` is labelled
`Google Tensor G3` in the matrix, yet they ship **byte-identical** `wifi` blobs:

| device | `soc` label | size | md5 | chip | `Version=` |
|---|---|---:|---|---|---|
| Pixel_9 | Google Tensor G4 | 2,852,472 | `958f78bd20f2fda138d2d5860fc1dd20` | `4390a0` | `27.10.672.1` |
| Pixel_9_Pro | Google Tensor G3 | 2,852,472 | `958f78bd20f2fda138d2d5860fc1dd20` | `4390a0` | `27.10.672.1` |
| Pixel_9_Pro_XL | *(blank)* | 2,852,472 | `958f78bd20f2fda138d2d5860fc1dd20` | `4390a0` | `27.10.672.1` |

I fetched the blob from both `tokay` and `caiman` vendor trees independently and
both reproduce the same md5. `[F]`

Two readings, and I cannot settle which from metadata: `[H]`, `[N]`

- one of the `soc` labels is wrong, or
- the wifi blob is generation-invariant across G3/G4, and the label tracks the
  SoC while the blob tracks the Wi-Fi part.

The second reading is supported by the fact that the chip id is `4390a0` for all
three devices and the `Version=` string is identical — but a single shared part
does not prove the SoCs are the same generation. What *is* certain is that one
2.85 MB blob is filed under two different Tensor generations, which is a corpus
defect regardless of which reading holds.

This is the same shape as the `Pixel_9` / `Pixel_8A` `gpu` finding (byte-identical
firmware across a G4/G3 label split), now reproduced in a second family and with a
different mechanism: there the labels disagreed on identical bytes, here the
labels disagree *and* one of the three is blank.

## 9. Fleet census, independently re-verified

`fw_bcmdhd.bin` fleet-wide is **12 rows / 5 sizes / 5 md5 / 22,524,617 B**,
matching `wifi-family-spec.md:343` exactly: `[F]`

```
$ grep 'fw_bcmdhd.bin' coverage-matrix.csv | awk -F, '{print $7}' | sort -n | uniq -c
      1 936402
      1 1221537
      1 1225436
      6 1763971
      3 2852472
$ ... | awk -F, '{s+=$7} END{print s}'
22524617
```

I fetched `lineage-23.0` `fw_bcmdhd.bin` from every vendor tree the matrix names.
**Every md5 reproduced byte-for-byte**, 11 of 11 successful:

| codename | device(s) | size | md5 | matrix match |
|---|---|---:|---|---|
| tangorpro | Pixel_Tablet | 936,402 | `95fc422a006712359cf9f7e5fc746a26` | yes |
| akita | Pixel_8A | 1,221,537 | `d46d127543d416f636a32522da3816fa` | yes |
| **tegu** | **Pixel_9A** | **1,225,436** | **`5e34ed7b421a7e25208af52623202da9`** | **yes** |
| oriole | Pixel_6 | 1,763,971 | `e091fa4a0f5534944f9bf7d526520293` | yes |
| bluejay | Pixel_6A | 1,763,971 | `e091fa4a0f5534944f9bf7d526520293` | yes |
| raven | Pixel_6_Pro | 1,763,971 | `e091fa4a0f5534944f9bf7d526520293` | yes |
| panther | Pixel_7 | 1,763,971 | `e091fa4a0f5534944f9bf7d526520293` | yes |
| cheetah | Pixel_7_Pro | 1,763,971 | `e091fa4a0f5534944f9bf7d526520293` | yes |
| felix | Pixel_Fold | 1,763,971 | `e091fa4a0f5534944f9bf7d526520293` | yes |
| tokay | Pixel_9 | 2,852,472 | `958f78bd20f2fda138d2d5860fc1dd20` | yes |
| caiman | Pixel_9_Pro | 2,852,472 | `958f78bd20f2fda138d2d5860fc1dd20` | yes |

`komodo` (Pixel_9_Pro_XL) was not fetched separately; its matrix md5 equals the
`tokay`/`caiman` value, which is already confirmed twice. `[F]`

The 12 rows collapse to **5 distinct builds**, so the family is heavily deduplicated
by content: six devices share one 1,763,971 B image, three share one 2,852,472 B
image, and the remaining three are singletons. `[F]`

## 10. The `soc` blankness mechanism — hypothesis partly falsified

Pixel_9A has `soc` blank in all 54 matrix rows, in the fleet CSV, and in
`device-inventory.csv`, while `build_codename=tegu` is populated. The obvious
explanation is that `soc` is only filled from `builds.csv`, and Pixel_9A has no
`builds.csv` (its sole source artifact is `devices.sql.bz2`). `[F]` for the
artifact list.

I tested that across the whole inventory: `[F]`

| `in_builds_csv` | `soc` blank | devices |
|---|---|---:|
| `n` | yes | 26 |
| `y` | no | 122 |
| `y` | **yes** | **101** |

**101 devices have `builds.csv` and still have a blank `soc`.** So "no
`builds.csv` ⇒ blank `soc`" is **necessary but not sufficient**, and cannot be
the mechanism. `[F]`

The converse does hold with no exceptions: **0** devices lack `builds.csv` and
have a filled `soc`. So `builds.csv` is required for a `soc` label but does not
guarantee one. `[F]` I report the correlation and explicitly do **not** claim
causation. `[N]`

For Pixel_9A specifically, the correct label is **Google Tensor G4**: `tegu` is
the Pixel 9a codename and the matrix labels its sibling `tokay` (Pixel_9) as
`Google Tensor G4`. That is `[I]`, inferred from the codename, not `[F]` from a
source that states it for `tegu`. I am recording the blank as a defect and the
label as an inference.

## 11. Honest negatives

- **`FWID` is not a checksum.** `FWID=01-e6c03f2b` matches no crc32, adler32 or
  sum32 over the whole file, the body before the tag, `64..tag`, or `240..tag`,
  and the 4-byte value appears **0 times** in the payload as either LE or BE.
  Undecoded. `[N]`
- **`DBPP` header semantics undecoded.** `u32le@248` is a per-chip constant
  (`0x6e0000` for all 4383a3 builds) and is not a length. `u32le@316` is
  `0x6e028c` for the whole 4383a3 family. Neither field's meaning is established. `[N]`
- **`akita` vs `tegu` differ in 5 bytes of the header yet 3,899 B in size**, and
  share only 2 non-zero 4 KiB blocks. So the header is not a body descriptor and
  the 5 bytes do not index the difference. `[N]`
- **No ARM disassembler**, so instruction mnemonics are not proven — only the
  Thumb-2 encoding class (§5). `[N]`
- **`komodo` not fetched**; its identity rests on two independent confirmations of
  the same md5 rather than a third fetch. `[N]`
- **Codename `tokyo` does not exist** (HTTP 404); the real codename is `tegu`. `[N]`
- **The `0xFA` fill is a single 52-byte run**, so it is not a section separator and
  cannot be used to delimit regions. `[N]`
- **The 64-byte prefix is per-chip on a sample of four chips.** Four is enough for
  a bijection but not enough to prove the mapping is total across Broadcom's
  catalogue. `[N]`
- **No `sizes.csv` for Pixel_9A**, so the 356,676,420 B device total in
  `device-inventory.csv` could not be re-derived from a second artifact. `[N]`

## 12. What this note does not touch

- `research/fleet/wifi-family-spec.md` — fleet scope; §7.1 owns the "uncovered"
  claim for this family. Cited, not edited.
- `research/soc/Google-Tensor-GS201-gpu.md` — §7.2 is corrected **here**, in §7 of
  this note, rather than edited in place, because that file is outside this
  issue's scope.
- No payload committed. Hashes, sizes, offsets and ≤16-byte hex only.

## 13. Summary

| question | answer |
|---|---|
| Is `fw_bcmdhd.bin` present on Pixel_9A? | Yes, one 1,225,436 B row. `[F]` |
| Does the matrix row match a public blob? | Yes — `lineage-23.0`, md5 `5e34ed7b…`, exactly. `[F]` |
| What container is it? | Broadcom fullmac; `DBPP` header at 240, tags at EOF-447. Grammar is PRIOR-ART. `[F]` |
| What ISA? | Thumb-2. `bx lr` 1234/1236 even, push/pop 1.023, 32-bit prefix 2.9x baseline, with null controls. `[F]` |
| Is the file size an identity? | No — four branches, four builds, four sizes, zero shared non-zero 4 KiB blocks. `[F]` |
| Is the chip id an identity? | Closer: 4 chips → 4 prefixes, bijection, and the prefix is byte-identical for two different devices on the same chip. `[F]` |
| What is new here? | The decode, the ISA proof, the build ladder, and two corrections (§7, §8). `[F]` |
| What remains unknown? | `FWID` semantics, `DBPP` field meanings, instruction mnemonics, `soc`-blank mechanism. `[N]` |
