# Firmware: Pixel_6 / bt — "verify absence" is false: two Broadcom HCD patchram images, 0 corpus rows

Issue adineo-cmd/open-device#1629. Claimed `CLAIM OC-4 opencode-provider-4 2026-11-30T08:34:00Z`.
Work date: 2026-11-30. Gate 0 verdict: **DELTA**.
Deliverable: this note. No payload is committed; sizes, md5s and short ASCII samples only.

Evidence classes: `[F]` verified by command output or byte content this session;
`[I]` inference from ≥2 `[F]`; `[H]` hypothesis; `[N]` honest negative.

## 1. Answer first

Pixel_6 (`oriole`) ships **two** Bluetooth firmware images in
`vendor/firmware/brcm/`: `BCM.hcd` **474,858 B** md5 `1adea733193377687352e3818502486b`
and `BTFW_B.hcd` **474,047 B** md5 `d0cea4a23dfb287868f562be73ee5e75`. `[F]`

The 33,917-row coverage matrix has **zero `.hcd` rows fleet-wide** and **zero
`blob_family=bt` rows** for Pixel_6. `[F]`

So "verify absence" resolves as it did in #1689/#1743: absent from the census,
present on the device.

Pixel_6 inventory: `google,Pixel_6,oriole,Google Tensor GS101,builds.csv,,
y,37,321519223,y,completes,,y,38,y,37,321519223,y,P2,…`. `[F]`

The one connectivity row that might be mistaken for BT is the wifi image
`fw_bcmdhd.bin`, 1,763,971 B, `db_type=WIFI_BLUETOOTH` — that is Broadcom
**wifi** firmware whose HCI transport happens to serve BT too, not a BT
patchram image. `[F]`

## 2. Prior art — credited, not re-derived

- Mainline `drivers/bluetooth/btbcm.c` `btbcm_patchram()` (line 213) walks an
  HCD as `<u16 opcode><u8 plen><params>` records and sends each as an HCI
  command. Its loop is the parser used here. `[F]`
- `gahingwoo/woa-rk3576` `drivers/bluetooth/bcm4345bt/hcd.h` (commit
  `04442c2d`) names `0xFC4C = Write RAM` and `0xFC4E = Launch RAM` and ships a
  validating walker. `[F]`
- GitHub code search `BTFW_B.hcd` -> **242** hits (TheMuppets
  `oriole-vendor.mk`, pmaports `firmware-google-oriole/APKBUILD`, LineageOS
  manifests, `derekross/omamobile` BLUETOOTH-PLAN.md). `hcd 0xfc4c launch ram`
  -> **172** hits. The HCD container itself is public prior art. `[F]`
- In-repo: `research/qualcomm/docs/bt-firmware-census.md` documents Qualcomm
  FP6 `.tlv`/`.mbn` BT firmware — a different vendor and container. No
  in-repo note parses a Broadcom HCD; `git log -S "BTFW_B.hcd"` -> none. `[F]`

**Delta claimed:** Pixel_6's two real payloads, their exact record closure,
the embedded NVRAM map, and the fleet census gap. `[F]`

## 3. Both files parse completely under mainline's grammar

| | `BCM.hcd` | `BTFW_B.hcd` |
|---|---:|---:|
| bytes | 474,858 | 474,047 |
| records | 3,039 | 3,034 |
| `0xFC4C` Write RAM | 3,038 | 3,033 |
| `0xFC4E` Launch RAM | 1 (last) | 1 (last) |
| other opcodes | 0 | 0 |
| consumed | 474,858 | 474,047 |
| remainder | **0** | **0** |
| distinct opcodes | 2 | 2 |

The final record is `opcode=0xFC4E, plen=4, params=ff ff ff ff` — Launch RAM
with the standard "execute from start of uploaded image" parameter. `[F]`

Write-RAM parameter bodies are `<u32 little-endian address><bytes>`. Both
files distribute their data over the same ten 64-KiB address windows:
`0x1a`, `0x1b`, `0x1c`, `0x20`, `0x21`, `0x22`, `0x23`, `0x24`, `0x27`, `0x2c`.
Byte totals per window differ slightly between the two builds; full address
range is `0x001a0400..0x002c7f80`. `[F]`

Byte accounting: `BCM.hcd` writes 465,737 parameter bytes = 12,152 address
words + **453,585** payload bytes. `BTFW_B.hcd`: 464,941 = 12,132 + **452,809**.
`[F]`

## 4. The embedded configuration block — new decode

Only 1,060 of 3,037 consecutive Write-RAM pairs in `BCM.hcd` (1,059 of 3,032
in `BTFW_B.hcd`) are address-contiguous; the stream is a patch map, not a
monolithic blob. But the `0x27xxxx` window is a single contiguous
configuration image: `[F]`

- First record at `0x270000` starts `42 52 43 4d 63 66 67 53 00 00 00 00`
  = **`BRCMcfgS\0\0\0\0`**, with `u32le@12 = 50` (0x32).
- Second record at `0x270042` starts `BRCMcfgD\0\0\0\0`, `u32le@12 = 36,322` (0x8de2).
- Reassembled in address order, the `0x27` window is **36,404 bytes** —
  exactly `16 + 50 + 16 + 36,322`. `[F]`

`cfgS` (50 B, md5 `73ab4805ddf13b900e8f4bfa3562ec84`) is byte-identical in
both files. Its body starts `01 01 04 42 ea 00 00 00 03 06 93 76 00 00 …`. `[F]`

The `cfgD` body (36,322 B) begins with a length-tagged TLV stream. Walking
`<u8 tag><u8 len><value>` consumes **36,238 of 36,322 bytes** into 2,235 tags
(`BCM.hcd`) / 2,195 tags (`BTFW_B.hcd`), leaving an 84-byte tail. `[F]`

Inside `cfgD`, a version string is embedded verbatim: `[F]`

```
BCM.hcd    EBCM4389C1 ES1PX_GG_06  FW:a13e154d3f CFG:e0eb07b9ce [Baseline: 0395]
BTFW_B.hcd EBCM4389C1 ES1PX_GG_06  FW:e5ff7af2dd CFG:e0eb07b9ce [Baseline: 0391]
```

The chip string `4389C1` matches the independently known chip id of the
Pixel_6-family `fw_bcmdhd.bin` (matrix row under `wifi`, 1,763,971 B). The
`CFG` token is identical in both builds; `FW` and `Baseline` differ. So this
is a **dual-build config for one part**, with a stable configuration tag and
two firmware revisions. `[F]` for the strings, `[I]` for the reading.

`cfgD` body md5s: `9625fd465451d95cc104372c24f21017` (`BCM.hcd`) and
`991282d9d503046b88ff447f7f45dfc2` (`BTFW_B.hcd`). `[F]`

**The first 84 bytes of the two HCDs are byte-identical** — both start
`4c fc 08 e8 23 2c 00 99 92 02 00 4c fc 46 00 00` — which is the
`Write RAM @0x2c23e8` record carrying the launch address constant
`0x00029299`. `[F]`

## 5. What differs between the two builds

The two files are **not** a copy with a version string changed: `[F]`

- 3,038 vs 3,033 Write-RAM records; only **189** leading addresses coincide.
- Reconstructing each file's address space over `0x1a0000..0x2cffff` (1,245,184
  bytes) gives image md5s `256e116fede55f06e411bc32e3bac0c6` (`BCM.hcd`) and
  `3f03a51ed509059882daef5e18a68754` (`BTFW_B.hcd`).
- **385,768 of 1,245,184 addresses (30.97%)** differ, clustered into 9,567
  contiguous ranges; the largest single range is 1,719 bytes at `0x2736b2`.
- 45,280 payload bytes at coincident addresses were compared directly;
  **14,147 (31.2%)** differ.

Both ship the same chip config token, the same `cfgS` and the same 84-byte
launch prefix, but the patch bodies are materially different builds. `[F]`

## 6. Why the census missed it

The matrix uses **422** distinct terminal extensions. `hcd` is **not one of
them**. `[F]`

TheMuppets lineage-23.0 `oriole` tree has **899** files under
`proprietary/vendor/firmware/`, of which **2** are `.hcd`. Neither appears in
any matrix row; all 37 Pixel_6 rows come from the same vendor tree family. `[F]`

`oriole-vendor.mk` in that repo lists both explicitly: `[F]`

```
795: vendor/google/oriole/proprietary/vendor/firmware/brcm/BCM.hcd
796: vendor/google/oriole/proprietary/vendor/firmware/brcm/BTFW_B.hcd
```

So the manifests, the payload repo and mainline's driver all agree the files
are real firmware; the census's filename/extension vocabulary is the only
place they are absent. `[F]` for the sources, `[I]` for the causal reading.

## 7. Honest negatives

- **No ISA claim.** Broadcom HCD records are HCI commands carrying bytes;
  nothing here proves what instruction set the-controller-side patch executes.
  The `EBCM4389C1` string names a part, not an architecture. `[N]`
- **The `cfgD` TLV walk is not normative.** A `<tag,len>` walk consuming
  36,238/36,322 bytes is a consistent reading, but no public specification of
  `BRCMcfgD` was located; the 84-byte tail is not decoded. `[N]`
- **The 30.97% difference figure is over a reconstructed address image** with
  unwritten gaps counted as equal zeros; it is a comparison of the shipped
  patch map, not of two complete contiguous firmware ELFs. `[N]`
- **Other Google devices probably carry the same files** (the 242-hit search
  includes raven/cheetah manifests), but I do not claim a fleet count here —
  only Pixel_6 is inspected. `[N]`
- **No payload, no code and no other file is committed.**

## 8. Summary

| question | answer |
|---|---|
| Does Pixel_6 have BT firmware? | Yes — two HCD images, 474,858 + 474,047 B. `[F]` |
| Are they in the matrix? | No — 0 `.hcd` rows fleet-wide. `[F]` |
| Are they valid firmware? | Yes — both parse to 0 remainder; last record is `0xFC4E` Launch RAM. `[F]` |
| What is embedded? | `BRCMcfgS` (50 B, identical) + `BRCMcfgD` (36,322 B) + `EBCM4389C1` version strings. `[F]` |
| Are the two builds the same? | No — 30.97% of the reconstructed address image differs. `[F]` |
| Why the gap? | `hcd` is absent from the matrix's 422 extensions. `[F]`/causality `[I]` |
| What is not claimed? | ISA, TLV normativity, fleet-wide count. `[N]` |
