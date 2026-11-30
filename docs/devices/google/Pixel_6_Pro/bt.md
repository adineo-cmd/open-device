# Firmware: Pixel_6_Pro / bt — same two HCDs as Pixel_6, 56 bytes apart

Issue adineo-cmd/open-device#1647. Claimed `CLAIM OC-4 opencode-provider-4 2026-11-30T09:21:00Z`.
Work date: 2026-11-30. Gate 0 verdict: **DELTA** (prior art: #1629 `docs/devices/google/Pixel_6/bt.md`, pushed `0ecf1a6`).
Deliverable: this note. No payload is committed; sizes, hashes and short ASCII strings only.

Evidence classes: `[F]` command output or byte content this session;
`[I]` inference from ≥2 `[F]`; `[N]` honest negative.

## 1. Answer first

Pixel_6_Pro (`raven`) has **0 `bt` rows in 38** matrix rows and ships two
Broadcom HCD images: `[F]`

```
BCM.hcd     474,858 B  md5 4a56dc2daa828d2c6c6dfe083d60816c
BTFW_B.hcd  474,047 B  md5 71023b84decebe0251a323ea4c6faf7e
total       948,905 B
```

Both sizes are **exactly** Pixel_6/'oriole's sizes; both md5s are different.
The two HCDs differ from their oriole twins by **exactly 56 bytes each** —
0.0118% of the file — all within the embedded configuration block. `[F]`

## 2. Prior art credited

`#1629` established the HCD record grammar, mainline `btbcm.c` provenance,
the `BRCMcfgS`/`BRCMcfgD` config block and the fleet-wide `.hcd` census gap.
Mainline `btbcm.c` and `gahingwoo/woa-rk3576` `hcd.h` are prior art for the
container. `[F]`

**Delta here:** raven's md5s, its 56-byte delta against oriole, and the
discovery that the firmware *execution* tokens are identical while only the
board/config tokens change. `[F]`

## 3. Both files are valid HCDs

| | `BCM.hcd` | `BTFW_B.hcd` |
|---|---:|---:|
| bytes | 474,858 | 474,047 |
| records | 3,039 | 3,034 |
| `0xFC4C` Write RAM | 3,038 | 3,033 |
| final `0xFC4E` `ffffffff` | 1 | 1 |
| remainder | **0** | **0** |
| distinct opcodes | 2 | 2 |

Identical shape to oriole's pair — same record counts, same address map,
same address windows `0x1a..0x2c`. `[F]`

Build strings: `[F]`

```
raven/BCM.hcd    EBCM4389C1 ES1PX_GG_R4 FW:a13e154d3f CFG:6874aff84e [Baseline: 0395]
raven/BTFW_B.hcd EBCM4389C1 ES1PX_GG_R4 FW:e5ff7af2dd CFG:6874aff84e [Baseline: 0391]
oriole/BCM.hcd   EBCM4389C1 ES1PX_GG_06 FW:a13e154d3f CFG:e0eb07b9ce [Baseline: 0395]
oriole/BTFW_B.hcd EBCM4389C1 ES1PX_GG_06 FW:e5ff7af2dd CFG:e0eb07b9ce [Baseline: 0391]
```

The `FW:` and `[Baseline:]` tokens are **pairwise identical** between the two
devices; only the board suffix (`GG_R4` vs `GG_06`) and `CFG:` token differ.
That is a per-device config overlay on a shared firmware build. `[F]` for the
strings, `[I]` for the reading.

## 4. The 56-byte diff, resolved to three Write-RAM addresses

Raw byte comparison file-by-file: `[F]`

| pair | bytes | differing | % | ranges | common addresses | identical payloads |
|---|---:|---:|---:|---:|---:|---:|
| `BCM.hcd` oriole vs raven | 474,858 | **56** | 0.0118% | 11 | 3,039 | 3,036 |
| `BTFW_B.hcd` oriole vs raven | 474,047 | **56** | 0.0118% | 11 | 3,034 | 3,031 |

Exactly **three** Write-RAM addresses carry different payloads in each pair:
`0x270042` (the `BRCMcfgD` header/config region), `0x27624e` and `0x2771fe`
(all three inside the `0x27xxxx` configuration window). Every other
address/payload pair is byte-identical. `[F]`

Inside the `BRCMcfgD` string at `0x270042`, the differing bytes are the board
suffix and CFG token (`GG_06`→`GG_R4`, `e0eb07b9ce`→`6874aff84e`) plus a
4-byte config-header field. `[F]`

At `0x27624e` and `0x2771fe`, the differing bytes are packed configuration
tables — no `FW:` token, no code-sized region, no new opcode. `[F]`

So the two devices ship **the same patchram program** with a **different
configuration block**; the md5 difference is entirely explained by 56 bytes
of config data. `[F]` for the location, `[I]` for the interpretation.

This is a sharp contrast with #1629's oriole pair (`BCM` vs `BTFW_B`, same
device), where 30.97% of the reconstructed address image differed and the
`FW:`/`Baseline` tokens changed. Device overlay changes are small; build
changes are large. `[F]`/`[I]`

## 5. Why the census missed it

- Matrix: `hcd` is not one of the 422 terminal extensions. `[F]`
- Pixel_6_Pro: 38 rows (`other 26, boot 8, modem 2, tz 1, wifi 1`), **`bt=0`**. `[F]`
- The `wifi` row is `fw_bcmdhd.bin` 1,763,971 B; unrelated to either HCD. `[F]`
- 0 `.hcd` rows fleet-wide. `[F]`

## 6. Honest negatives

- **No ISA claim** — HCD records are HCI commands carrying bytes; no
  instruction set is established. `[N]`
- **`0x27624e`/`0x2771fe` table semantics are unknown.** I locate the bytes
  but do not decode the tables. `[N]`
- **The 56-byte count is on raw files**, which here equals the address/payload
  diff because both files use the same record boundaries and addresses.
  `[F]`
- **No payload, code or other file is committed.**

## 7. Summary

| question | answer |
|---|---|
| Does Pixel_6_Pro have BT firmware? | Yes — 2 HCDs / 948,905 B. `[F]` |
| Matrix rows? | 0 `bt` in 38; 0 `.hcd` fleet-wide. `[F]` |
| Valid? | 2/2 parse to 0 remainder. `[F]` |
| Same as Pixel_6? | Same sizes and FW tokens; 56/474,858 B differ, all config. `[F]` |
| What changes? | Board suffix, CFG token, two config tables. `[F]` |
| Not claimed? | ISA, table semantics. `[N]` |
