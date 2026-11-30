# Firmware: Pixel_7_Pro / bt — 0 rows, three HCDs, and a build-provenance string where the others have a baseline

Issue adineo-cmd/open-device#1665. Claimed `CLAIM OC-4 opencode-provider-4 2026-11-30T09:50:00Z`
(the posted timestamp was a transcription error; the actual comment time was
`2026-11-30T09:31:46Z`, corrected in a follow-up comment on the issue).
Work date: 2026-11-30. Gate 0 verdict: **DELTA** (prior art: pushed #1629, #1719, #1647).
Deliverable: this note. No payload is committed; sizes, hashes and short ASCII strings only.

Evidence classes: `[F]` command output or byte content this session; `[I]` inference; `[N]` honest negative.

## 1. Answer first

Pixel_7_Pro (`cheetah`) has **0 `bt` rows in 45** matrix rows and ships three
Broadcom HCD images: `[F]`

```
BCM.hcd     478,867 B  md5 d279cb649a11d940abed6f1f6ca6440b
BTFW_B.hcd  478,748 B  md5 2bea771ae1461a7e5758815f2e0463d6
BTFW_D.hcd  479,292 B  md5 439bf03f2f4b54baab982be103c8c982
total     1,436,907 B
```

All three parse to zero remainder; all three name a board family not seen in
the Pixel_6/Pixel_9 HCDs examined so far. `[F]`

## 2. Prior art credited

`#1629` (Pixel_6/bt) established the HCD grammar, mainline `btbcm.c`
provenance and the fleet-wide `.hcd` census gap; `#1719` and `#1647` added
cross-device and same-size/different-hash comparisons. Mainline `btbcm.c` and
`gahingwoo/woa-rk3576` `hcd.h` own the container grammar. `[F]`

**Delta here:** cheetah's three payloads, the new `GG_C10` board family, and
a fourth build-string grammar (`[User:… Commit:…]`) not present in the ten HCDs
of the earlier notes. `[F]`

## 3. Container closure

| | records | `0xFC4C` | final `0xFC4E ffffffff` | remainder |
|---|---:|---:|---:|---:|
| `BCM.hcd` | 3,062 | 3,061 | 1 | 0 |
| `BTFW_B.hcd` | 3,061 | 3,060 | 1 | 0 |
| `BTFW_D.hcd` | 3,064 | 3,063 | 1 | 0 |

Exactly two distinct opcodes in each file. `[F]`

## 4. Three build strings, two grammars

```
BCM.hcd     BCM4389C1 ES1PX_GG_C10 FW:1c340ab760 CFG:dc5f4d77d4 [Baseline: 0395]
BTFW_B.hcd  BCM4389C1 ES1PX_GG_C10 FW:0d0524ef51 CFG:dc5f4d77d4 [Baseline: 0394]
BTFW_D.hcd  BCM4389C1 ES1PX_GG_C10 FW:13371e33ae CFG:2f0b15d133 [User:dl944407 Commit:7201d156 2025/01/03 20:59:18 PDT]
```

The `BCM`/`BTFW_B` pair shares the CFG token and uses `[Baseline:]` like every
other HCD in the earlier notes. `BTFW_D` uses a completely different trailer:
a user name, a commit hash and a **timestamp with a timezone abbreviation
(PDT)**. `[F]`

The board family `GG_C10` is distinct from oriole's `GG_06`, raven's `GG_R4`,
tegu's `TG4`, akita's `AK3_COB_ePA` and shiba's `USI_G5SN`. All six carry the
same chip prefix `BCM4389C1` or `BCM4383A3`/`BCM4398B0` — the suffix is a
**board/config selector**, not a chip selector. `[F]` for the strings, `[I]`
for the reading.

## 5. The three files are three builds, not overlays

| pair | raw differing bytes | % | common addresses | identical payloads |
|---|---:|---:|---:|---:|
| `BCM` vs `BTFW_B` | 385,422 / 478,867 | 80.49% | 1,359 | 644 |
| `BCM` vs `BTFW_D` | 468,172 / 478,867 | 97.77% | 1,365 | 551 |

Contrast with #1647, where an inter-device config overlay changed **56 bytes
(0.0118%)**. Here the same-device `BCM`/`BTFW_B` pair differs in 80% of raw
bytes and the `BTFW_D` variant in 98% — these are different firmware builds,
not board tweaks. `[F]`/`[I]`

## 6. Census gap

- Matrix: 45 rows (`other 28, boot 9, gpu 5, tz 1, modem 1, wifi 1`), **`bt=0`**. `[F]`
- `hcd` absent from the 422 terminal extensions; 0 `.hcd` rows fleet-wide. `[F]`
- The one `wifi` row is `fw_bcmdhd.bin`, not an HCD. `[F]`

## 7. Honest negatives

- **No ISA claim** — HCD records are HCI commands, not an instruction stream. `[N]`
- **The `2025/01/03` timestamp is text in a build string**, not evidence about
  when Pixel_7_Pro shipped. `[N]`
- **No public source was found decoding the `[User:… Commit:…]` trailer**; I
  record it verbatim and do not interpret the fields. `[N]`
- **No payload, code or other file is committed.**

## 8. Summary

| question | answer |
|---|---|
| Does Pixel_7_Pro have BT firmware? | Yes — 3 HCDs / 1,436,907 B. `[F]` |
| Matrix rows? | 0 `bt` in 45; 0 `.hcd` fleet-wide. `[F]` |
| Valid? | 3/3 parse to 0 remainder, exactly 2 opcodes. `[F]` |
| Board family? | `ES1PX_GG_C10`, new in this sweep. `[F]` |
| String grammar? | Two: `[Baseline:]` ×2, `[User:…Commit:…timestamp]` ×1. `[F]` |
| Same build? | No — 80.49% / 97.77% raw byte differences. `[F]` |
| Not claimed? | ISA, timestamp provenance, trailer semantics. `[N]` |
