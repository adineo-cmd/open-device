# Firmware: Pixel_9A / bt — 0 rows, three HCD images, and one build string from another device

Issue adineo-cmd/open-device#1719. Claimed `CLAIM OC-4 opencode-provider-4 2026-11-30T09:02:00Z`.
Work date: 2026-11-30. Gate 0 verdict: **DELTA** (prior art: #1629 `docs/devices/google/Pixel_6/bt.md`, pushed `0ecf1a6`).
Deliverable: this note. No payload is committed; sizes, hashes and short ASCII strings only.

Evidence classes: `[F]` command output or byte content this session;
`[I]` inference from ≥2 `[F]`; `[N]` honest negative.

## 1. Answer first

Pixel_9A (`tegu`) has **0 `bt` rows in 54** and **0 `.hcd` rows in the whole
33,917-row matrix**. Its vendor tree ships **three** Broadcom HCD images: `[F]`

```
BCM.hcd     526,405 B  md5 421945d01fda7dbba00fcdb77e405dc9
BTFW_B.hcd  524,452 B  md5 8b2007cca6b0f1dcd863ff042e50d616
BTFW_D.hcd  451,225 B  md5 4c967574f9616731e5205ef555f484cf
                     ---------
total     1,502,082 B
```

The one connectivity row is `fw_bcmdhd.bin` 1,225,436 B,
`db_type=WIFI_BLUETOOTH` under `blob_family=wifi` — wifi firmware, not a BT
patchram image. Inventory: `google,Pixel_9A,tegu,soc=(blank),…,54 rows,
356,676,420 B,P3`. `[F]`

## 2. Prior art credited

`#1629` (`docs/devices/google/Pixel_6/bt.md`) established the HCD record
grammar, mainline `btbcm.c` provenance, the `BRCMcfgS`/`BRCMcfgD` embedded
config block, and the fleet-wide `.hcd` census gap. Mainline
`drivers/bluetooth/btbcm.c:213` and `gahingwoo/woa-rk3576` `hcd.h`
(`0xFC4C` Write RAM / `0xFC4E` Launch RAM) are public prior art. `[F]`

**Delta here:** tegu's three-image set, the 10-file cross-device HCD sweep,
the per-file build strings, and the cross-device config-label reuse in §5. `[F]`

## 3. All ten HCDs across three devices parse identically

TheMuppets lineage-23.0 `proprietary/vendor/firmware/brcm/`: `[F]`

| device | files | bytes | records | opcodes |
|---|---|---:|---:|---|
| `oriole` (Pixel_6) | 2 | 948,905 | 3,039 / 3,034 | `FC4C`+last `FC4E` |
| `tegu` (Pixel_9A) | 3 | 1,502,082 | 2,044 / 2,037 / 1,752 | same |
| `shiba` (Pixel_8) | 4 | 1,738,461 | 1,988 / 815 / 1,934 / 1,976 | same |
| `akita` (Pixel_8A) | 3 | 1,522,108 | 1,791 / 2,327 / 1,790 | same |

**Ten of ten** files consume their entire length under `<u16 opcode><u8 plen>
<params>` with exactly two distinct opcodes: N−1 `0xFC4C` Write RAM records
and one final `0xFC4E` Launch RAM with parameters `ff ff ff ff`. Zero
remainders, zero truncations, zero stray opcodes. `[F]`

The addresses are 32-bit little-endian and cluster by device generation:
`oriole` uses 64-KiB windows `0x1a..0x2c`, while `tegu`/`shiba`/`akita` use
`0x30..0x4c`. No `BRCMcfgS` block exists at `0x27` in the newer three — the
config structure changed between generations. `[F]`

## 4. Every HCD carries exactly one build string

```
tegu/BCM.hcd     BCM4383A3 REL M25 TG4          FW:1b993ad4b5 CFG:0c4fb8ce44 [Baseline: 0284]
tegu/BTFW_B.hcd  BCM4383A3 REL M25 TG4          FW:9c72d69878 CFG:0c4fb8ce44 [Baseline: 0270]
tegu/BTFW_D.hcd  BCM4383A3 REL M24 AK3_COB_ePA FW:64ea17afbe CFG:dafdc5d050 [Baseline: 0225]
shiba/BCM_174.hcd BCM4398B0 USI_G5SN            FW:4ff7a05055 CFG:bb1af1729d [Baseline: 0093]
akita/BCM.hcd    BCM4383A3 REL M24 AK3_COB_ePA FW:53d4b8c38e CFG:06e0e6630d [Baseline: …]
akita/BTFW_B.hcd BCM4383A3 REL M24 AK3_COB_ePA FW:0d0f5bb1e8 CFG:06e0e6630d [Baseline: …]
```

The six other files carry no matching string. `[F]`

The build string is a **config label**, not a device identity: tegu's two
main images say `REL M25 TG4`, its third says `REL M24 AK3_COB_ePA` — an
**akita/Pixel_8A build label sitting inside Pixel_9A's firmware**. `[F]`

## 5. The cross-device label is not a copied file

`tegu/BTFW_D.hcd` and `akita/BTFW_B.hcd` share the label prefix
`BCM4383A3 REL M24 AK3_COB_ePA`, but: `[F]`

- Their `FW:` tokens differ (`64ea17afbe` vs `0d0f5bb1e8`), and so do their
  `CFG:` tokens (`dafdc5d050` vs `06e0e6630d`).
- They have 1,752 vs 1,790 records and 451,225 vs 461,071 bytes.
- Address-keyed comparison: 1,752 addresses in common, only **30** with
  identical payloads; full-image md5s `040fb2a9fb43d6ecf16259097224f228`
  vs `3a8636ca997937d3f84111f8dce64707`.

So the shared string identifies a **build branch**, not a payload. Sharing a
branch label across two devices does not mean the firmware bytes were copied
between them. `[F]` for the bytes, `[I]` for the reading.

## 6. Why the census missed it

- Matrix: 422 distinct terminal extensions; `hcd` is not one of them. `[F]`
- Pixel_9A: 54 rows, `wifi=1`, `bt=0`; `sha256_if_listed` blank on all 54. `[F]`
- The `fw_bcmdhd.bin` row is the only wifi/BT-named row, and its size
  (1,225,436 B) is unrelated to any HCD size (526,405 / 524,452 / 451,225).
  `[F]`

## 7. Honest negatives

- **No ISA claim.** HCD records carry bytes over HCI; no instruction set is
  proven. `[N]`
- **Only six of ten HCDs have a decoded build string.** The other four
  (`tegu/BCM_174`? no — `shiba/BCM.hcd`, `shiba/BCM_181.hcd`,
  `shiba/BTFW_B.hcd`, `akita/BCM_185.hcd`) contain no `FW:/CFG:` string; I
  record that and do not invent one. `[N]`
- **The `shiba`/`akita` files are in scope only as a cross-device control**;
  I do not claim their per-device census status (separate shard issues). `[N]`
- **`extract_status_22.2` is blank for Pixel_9A**, so the absence cannot be
  attributed to a completed extraction, unlike #1629's Pixel_6. `[N]`
- **No payload, code or other file is committed.**

## 8. Summary

| question | answer |
|---|---|
| Does Pixel_9A have BT firmware? | Yes — 3 HCD images / 1,502,082 B. `[F]` |
| Matrix rows? | 0 `bt` in 54; 0 `.hcd` fleet-wide. `[F]` |
| Valid? | 3/3 parse to 0 remainder; `FC4C`×N + final `FC4E ffffffff`. `[F]` |
| Build labels? | `REL M25 TG4` ×2, `REL M24 AK3_COB_ePA` ×1. `[F]` |
| Cross-device label reuse? | Yes in `BTFW_D`, but bytes are distinct (30/1,752 addresses equal). `[F]` |
| Not claimed? | ISA, missing build strings, extraction causality. `[N]` |
