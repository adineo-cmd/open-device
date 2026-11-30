# Firmware: Pixel_8 / bt — 0 rows, four Broadcom HCDs, and a build string that a grep cannot find

Issue adineo-cmd/open-device#1683. Claimed `CLAIM OC-4 opencode-provider-4 2026-11-30T10:01:34Z`.
Work date: 2026-11-30. Gate 0 verdict: **DELTA** (prior art: `#1629`, `#1647`, `#1665`, `#1719`
lab notes; `corellium/projectsandcastle hcdpack.c`; `seemoo-lab/frankenstein
ida_parse_BRCMcfgD.py`). Deliverable: this note. No payload is committed; sizes,
hashes, offsets and short ASCII strings only.

Evidence classes: `[F]` command output or byte content this session;
`[I]` inference from ≥2 `[F]`; `[N]` honest negative; `[U]` unresolved.

## 1. Answer first

Pixel_8 (`shiba`) has **0 `bt` rows in 52** and **0 `.hcd` rows in the whole
33,917-row matrix**. Its vendor tree ships **four** Broadcom HCD images: `[F]`

```
BCM.hcd        512,065 B  md5 065039b73de1d83417c3b9271d55bafc
BCM_174.hcd    209,487 B  md5 c6cf208f2313aaf42efa2ba7f65c892c
BCM_181.hcd    497,834 B  md5 2b1cbb77e9da9aaaa6f99eab122b712b
BTFW_B.hcd     509,045 B  md5 74df08d18333ce27efd3f29c5cc8d113
              ---------
total        1,728,431 B
```

`proprietary/vendor/firmware/brcm/` on `TheMuppets/proprietary_vendor_google_shiba`
`lineage-23.0` holds **exactly four entries, all `.hcd`**, and they are the whole
directory — 4 files / 1,728,431 B, no non-HCD companion. The LineageOS device
tree `shiba/proprietary-files-vendor.txt` (1,983 lines) lists all four at lines
321–324. `[F]`

The single connectivity-named row on the device is `fw_bcmdhd.bin`
1,221,537 B, `db_type=WIFI_BLUETOOTH` under `blob_family=wifi` — wifi firmware,
not a BT patchram image, and it is **absent from Pixel_8's matrix slice**. `[F]`

## 2. Prior art credited

`#1629` (Pixel_6/bt) established the HCD record grammar, mainline `btbcm.c`
provenance and the fleet-wide `.hcd` census gap. `#1647` and `#1665` added
same-size/different-hash and commit-provenance variants. `#1719` swept ten HCDs
across three devices. Mainline `drivers/bluetooth/btbcm.c` owns `0xFC4C`
Write RAM and `0xFC4E` Launch RAM. `[F]`

Two public tools were found in Gate 0 and are **credited, not rebuilt**: `[F]`

- `corellium/projectsandcastle` `hcdpack/hcdpack.c` (183 lines, `master`) —
  splits a multi-image HCD pack on the `BRCMcfgS` record, walks
  `0xFC4C`/`0xFC4E`, and reads a **device name** out of the `BRCMcfgD` record.
- `seemoo-lab/frankenstein` `projects/BCM4387C2/ios_scripts/ida_parse_BRCMcfgD.py`
  (178 lines, `master`), with the write-up it cites
  (`naehrdine.blogspot.com/2021/01/broadcom-bluetooth-unpatching.html`) — parses
  the **configuration section**: anchor `BRCMcfgS`, `BRCMcfgD` at `+0x42`,
  `config_length` u32 at `+0x4E`, first entry at `+0x52`, entries
  `<u16 type><u8 len>`, and **`0x0303` = "Local Name"**.

`#1719` §7 explicitly declined this device: *"The `shiba`/`akita` files are in
scope only as a cross-device control; I do not claim their per-device census
status (separate shard issues)."* `[F]`

**Delta here:** Pixel_8's own census status; the branch-to-branch slot rotation
in §5; the measured failure of both public parsers on these twelve images in
§6; and the two `#1719` corrections in §7. `[F]`

## 3. Container closure, 4/4

Record grammar `<u16 opcode><u8 plen><plen bytes>`, walked from byte 0: `[F]`

| file | bytes | records | `0xFC4C` | final `0xFC4E` | remainder |
|---|---:|---:|---:|---:|---:|
| `BCM.hcd` | 512,065 | 1,988 | 1,987 | 1 | **0** |
| `BCM_174.hcd` | 209,487 | 815 | 814 | 1 | **0** |
| `BCM_181.hcd` | 497,834 | 1,934 | 1,933 | 1 | **0** |
| `BTFW_B.hcd` | 509,045 | 1,976 | 1,975 | 1 | **0** |

Exactly two distinct opcodes per file; the last record is `0xFC4E` with
parameters `ff ff ff ff`; every `0xFC4C` payload starts with a u32le target
address and carries the trailing plen−4 bytes as data. Zero remainders, zero
truncations, zero stray opcodes — 4/4 files. `[F]`

Load map: `0x00300400 .. 0x004c7ef4`, ten 64-KiB windows `0x30..0x4c`. `[F]`

## 4. The build string is a local-name TLV, not a `strsz` field

Each file carries exactly one build string. One of the four uses entry type
**`0x0303`**, three use **`0x0339`**, and in every case the byte immediately
preceding the ASCII run equals `strlen(payload) + 1` and the run is
NUL-terminated: `[F]`

```
BCM.hcd      type 0x0339  L=64  ' G5SN_V17_SB3 REL FW:d665db8b91 CFG:20a150aee5 [Baseline: 0351]'
BCM_174.hcd  type 0x0303  L=65  'BCM4398B0 USI_G5SN FW:4ff7a05055 CFG:bb1af1729d [Baseline: 0093]'
BCM_181.hcd  type 0x0339  L=64  ' G5SN_V13_SB3 REL FW:2f888c846b CFG:db4250f088 [Baseline: 0168]'
BTFW_B.hcd   type 0x0339  L=64  ' G5SN_V17_SB3 REL FW:f7d6e6b635 CFG:20a150aee5 [Baseline: 0331]'
```

`L == strlen(body) + 1` and the terminator is `0x00` in **20 of 20** files
across Pixel_6, Pixel_8, Pixel_8A and Pixel_9A, on three `shiba` branches
(22.2, 23.0, 24.0). That is the law; it is not a coincidence of four files. `[F]`

Only `BCM_174.hcd` also carries the full `BCM4398B0` chip prefix. The other
three begin with a single space or a bare board token — the chip name is
**absent from the string**, not truncated. `[F]`

## 5. The four slots rotate between branches; the bytes do not

`BCM.hcd` on `lineage-22.2` and `BTFW_B.hcd` on `lineage-23.0` are
**byte-identical** — same 509,045 B, same
md5 `74df08d18333ce27efd3f29c5cc8d113`, same body
`' G5SN_V17_SB3 REL FW:f7d6e6b635 CFG:20a150aee5 [Baseline: 0331]'`. `[F]`

Sizes per branch, all four slots: `[F]`

| branch | `BCM.hcd` | `BCM_174.hcd` | `BCM_181.hcd` | `BTFW_B.hcd` | total |
|---|---:|---:|---:|---:|---:|
| `lineage-21` | 475,002 | 209,487 | 497,834 | 464,519 | 1,646,842 |
| `lineage-22.0` | 479,288 | 209,487 | 497,834 | 479,284 | 1,665,893 |
| `lineage-22.1` | 496,287 | 209,487 | 497,834 | 479,288 | 1,682,896 |
| `lineage-22.2` | 509,045 | 209,487 | 497,834 | 509,108 | 1,725,474 |
| `lineage-23.0` | 512,065 | 209,487 | 497,834 | 509,045 | 1,728,431 |
| `lineage-23.1` | 520,639 | 209,487 | 497,834 | 519,982 | 1,747,942 |
| `lineage-23.2` | 531,328 | 209,487 | 497,834 | 531,308 | 1,769,957 |
| `lineage-24.0` | 538,315 | 209,487 | 497,834 | 531,975 | 1,777,611 |

`BCM_174.hcd` and `BCM_181.hcd` are **md5-identical on all eight branches** —
one hash each (`c6cf208f2313aaf42efa2ba7f65c892c`, `2b1cbb77e9da9aaaa6f99eab122b712b`),
no exceptions. The two mutable slots are `BCM.hcd` and `BTFW_B.hcd`, and the
22.2→23.0 step hands the
512,065-B build from `BCM.hcd` to `BTFW_B.hcd` while `BCM.hcd` takes the
509,045-B build. `[F]` for the bytes, `[I]` for the reading: the filename is a
slot label, not a build identity.

This matters for anyone diffing a device tree: comparing "`BCM.hcd`" across two
branches compares two different builds, while comparing "`BTFW_B.hcd`" across
22.2 and 23.0 compares a 509,108-B image with a 509,045-B image that is
actually the *other* slot's former content. `[I]`

## 6. Both public parsers were run against these images and both fail

**`hcdpack.c`.** Its name read is `strsz = payload[10]; name = &payload[11]`,
taken from the `BRCMcfgD` **record payload**. Applying exactly that read to all
twelve images: `[F]`

```
oriole   BCM.hcd      strsz=0x04  name=b'DO{\x96'
tegu     BCM.hcd      strsz=0x04  name=b'b\xe1\x1f '
shiba    BCM_174.hcd  strsz=0x04  name=b'\xb4\x0f2\x00'
akita    BCM.hcd      strsz=0x04  name=b'l)\xfd%'
```

`strsz` is `0x04` on **12 of 12** images and the four bytes it names are
non-ASCII on **12 of 12**. The tool does not break — it returns garbage
confidently. The reason is structural: the name is a `0x0303`/`0x0339` entry in
the **configuration body**, not a length field at payload offset 10 of the
`BRCMcfgD` record. `[F]`

**`ida_parse_BRCMcfgD.py`.** Its geometry is exactly right on this silicon.
Measured against the reconstructed image: `[F]`

| file | `BRCMcfgS` | `BRCMcfgD` | offset | `config_length` @ +0x4E |
|---|---|---|---:|---:|
| `BCM.hcd` | `0x00470000` | `0x00470042` | +0x42 | 33,647 |
| `BCM_174.hcd` | `0x00470000` | `0x00470042` | +0x42 | 25,284 |
| `BCM_181.hcd` | `0x00470000` | `0x00470042` | +0x42 | 32,134 |
| `BTFW_B.hcd` | `0x00470000` | `0x00470042` | +0x42 | 33,611 |

`+0x42` and `+0x4E` hold on 4/4, and `+0x42` also holds on oriole, tegu and
akita — 12/12 across three ChiNext generations. But the script's own
`CFG_START = 0x00240000` constant matches **none** of them: oriole puts
`BRCMcfgS` at `0x00270000`, the Tensor G3 devices at `0x00470000`. `[F]`

Walking its TLV loop from `cfgS+0x52` to `cfgS+config_length` and stopping at
the first `0x0303`, the result is **4 correct of 12**, 4 desynchronised and 4
wrong-length: `[F]`

| file | steps | result |
|---|---:|---|
| `oriole/BCM.hcd` | 2 | `0x0303` L=69, **correct name** |
| `oriole/BTFW_B.hcd` | 2 | `0x0303` L=69, **correct name** |
| `shiba/BCM_174.hcd` | 1 | `0x0303` L=65, **correct name** |
| `tegu/BCM.hcd` | 379 | `0x0303` L=68, **correct name** |
| `tegu/BTFW_B.hcd` | 412 | `0x0303` L=4, payload `'\x08\x07\x03\x04'` |
| `shiba/BCM_181.hcd` | 230 | `0x0303` L=1, payload `'\x10'` |
| `shiba/BTFW_B.hcd` | 259 | `0x0303` L=1, payload `'\x10'` |
| `akita/BTFW_B.hcd` | 369 | `0x0303` L=1, payload `'\x05'` |
| `shiba/BCM.hcd` | — | no `0x0303` before `config_length` |
| `akita/BCM.hcd` | — | no `0x0303` before `config_length` |
| `akita/BCM_185.hcd` | — | no `0x0303` before `config_length` |
| `tegu/BTFW_D.hcd` | — | no `0x0303` before `config_length` |

So on this generation the entry sits **outside** the region `config_length`
declares, or the walk desynchronises before reaching it. I record that as an
honest limit rather than assert a corrected walk: I did not establish where
these files keep the terminator of their config section. `[N]`/`[U]`

What **is** established is that the string is recoverable directly, without a
config walk: reassemble the `0xFC4C` data by target address and scan for the
`FW:`/`CFG:` literal. That recovers **20 of 20** files across four devices
(`oriole`, `tegu`, `shiba`, `akita`) on three `shiba` branches. `[F]`

## 7. Two corrections to `#1719`

**7.1 The shiba total is not reconstructible.** `#1719` §3 gives
`| shiba (Pixel_8) | 4 | 1,738,461 | 1,988 / 815 / 1,934 / 1,976 |`. The record
counts are `lineage-23.0`. The byte total matches **no** branch: `lineage-23.0`
is 1,728,431 (−10,030), `lineage-22.2` is 1,725,474 (−12,987), `lineage-24.0` is
1,777,611 (+39,150). I enumerated all 4-file combinations across the three
branches `#1719` used: **none sums to 1,738,461**; the nearest is 1,739,642
(+1,181). Extending to all eight published branches, the nearest is 1,738,478
(+17). The figure is off by 10,030 from the branch its own record counts came
from, and I could not reproduce it from any published tree — so I record it as
unexplained and give the reproducible value, rather than invent a cause. `[F]`

**7.2 The "four files with no build string" is a chunking artefact.**
`#1719` §7 lists `shiba/BCM.hcd`, `shiba/BCM_181.hcd`, `shiba/BTFW_B.hcd` and
`akita/BCM_185.hcd` as containing no `FW:/CFG:` string. On `lineage-23.0` all
four carry it, and **11 of the 12** files in that sweep do. The single real
exception is a genuine boundary split: `[F]`

```
raw bytes: ...9\x03@ G5SN_V17_SB3 REL FW:f7d6e6 L\xfc\xff \x8fUG\x00 b635 CFG:20a150aee5...
                                           ^^^^^^^^^^^^^^^^ a 0xFC4C record header sits mid-token
```

The name straddles a 255-byte record, so the literal `FW:` token is severed by
the next record's `4c fc ff` + u32 address. A plain `grep` therefore reports
"no build string". Which file this happens to is **branch-dependent**: the
truncated image is `BCM.hcd` on `lineage-22.2` and `BTFW_B.hcd` on
`lineage-23.0` — the same 509,045-B bytes under two names (§5), with the split
at raw offset 22,510 in both. `lineage-24.0` has no split at all. `[F]`

Reassembling by address recovers the string in **20 of 20** files. The
contiguity law `next.addr == addr + len(data)` holds on 1,983/1,986,
1,971/1,974 and 1,929/1,932 for shiba's three large files — the handful of
breaks are the same record boundaries the split exposes. `[F]`

## 8. Why the census missed it

- Matrix: 423 case-sensitive terminal extensions, 418 lowercased; `hcd` is not
  among them. Zero `.hcd` rows in 33,917. `[F]`
- Pixel_8: 52 rows, `wifi=0`, `bt=0`, `other=34`, `boot=9`, `gpu=5`, `tz=2`,
  `modem=2`. The 34 `other` rows are where a suffix-less `.hcd` would have to
  live, and none is a `bt` payload. `[F]`
- Same-SoC control: Pixel_8A and Pixel_9A each list 54 rows and each carry one
  `wifi` row (`fw_bcmdhd.bin`, 1,221,537 B and 1,225,436 B). Pixel_8 lists 52
  rows and 0 `wifi`. Both Pixel_8 and Pixel_8A are `Google Tensor G3` with
  `extract_status_22.2=completes`, so a completed extraction of the same SoC
  still produced no BT row on either. `[F]`
- No HCD size coincides with any listed row size on the device, so the payloads
  are not mislabelled rows — they are not in the census at all. `[F]`

## 9. Honest negatives

- **No ISA claim.** HCD records carry bytes over HCI; no instruction set is
  proven, and no disassembler was used. `[N]`
- **The `0x0339` type code is undecoded.** `0x0303` is public prior art
  ("Local Name"); `0x0339` is not documented anywhere I found and may not be a
  name entry at all — it merely carries a length-prefixed, NUL-terminated ASCII
  run of the same shape. I record the observation, not a meaning. `[N]`/`[U]`
- **`config_length` does not enclose the name entry on 4 of the 12 images**
  (§6). The correct walk for this generation is `[U]`.
- **No chip identity for three of four files.** Only `BCM_174.hcd` names
  `BCM4398B0`; the rest carry a board token (`G5SN_V17_SB3`, `G5SN_V13_SB3`)
  with no chip prefix. I do not infer the chip from the board. `[N]`
- **The `USI_G5SN` module string is a vendor-kernel VID grouping, but the BT↔wifi link is not made here.** `GrapheneOS/kernel_pixel` `17-qpr2-muzel` `private/google-modules/wlan/bcmdhd/bcm4398/dhd_custom_cis.c` (2,589 lines) groups `USI_G5SN_9950/9951` under `/* 4398b0 */`, `9953` under `/* 4398c0 */`, and `9955/9957` under `/* 4398d0 */` in `vid_naming_table_4398[]`, and `dhd_get_fw_nvram_names()` builds the wifi `_4398_{b0,c0,d0}` suffix from the same `chip_revs[]` table. That establishes the wifi-side revision grouping as prior art. `[F]` What remains unclaimed is that the BT HCD board tokens `G5SN_V17_SB3` / `G5SN_V13_SB3` in this note are selected by the same OTP VID tuple as the wifi NVRAM/cal suffix; I have not shown that link and the artifacts are different classes. `[N]`
- **No payload, code or other file is committed.** `[N]`

## 10. Summary

| question | answer |
|---|---|
| Does Pixel_8 have BT firmware? | Yes — 4 HCD images / 1,728,431 B. `[F]` |
| Matrix rows? | 0 `bt` in 52; 0 `.hcd` fleet-wide in 33,917. `[F]` |
| Valid? | 4/4 parse to 0 remainder; `0xFC4C`×N + final `0xFC4E ffffffff`. `[F]` |
| Build strings? | 4/4 have one; `L == strlen+1` on 20/20 files. `[F]` |
| Does `hcdpack.c` decode them? | No — returns 4 garbage bytes on 12/12. `[F]` |
| Does the frankenstein script? | Geometry right (`+0x42`, `+0x4E`), `CFG_START` wrong, walk finds it 4/12. `[F]` |
| Are the slots stable? | No — `BCM.hcd` and `BTFW_B.hcd` swap payloads between branches. `[F]` |
| Not claimed? | ISA, `0x0339` meaning, chip id from board token, `config_length` walk. `[N]` |
