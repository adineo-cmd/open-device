# Firmware: Xperia_5_V / wifi — 1 row, one 24,278-byte regulatory container

Issue adineo-cmd/open-device#1977. Claimed `CLAIM OC-4 opencode-provider-4 2026-11-29T07:59:14Z`.
Work date: 2026-11-29 (all web, GitHub and artifact fetches that day).
Gate -1 verdict: **DELTA**. Gate 0 verdict: **DELTA**.
Deliverable: this note. No payload is committed; sizes, hashes and ≤16-byte hex samples only.

Evidence classes: `[F]` verified by command output or byte content in this session;
`[I]` inference from two or more `[F]` items; `[H]` hypothesis, not proven here;
`[N]` honest negative. Every number below comes from a command run in this session.

## 1. The row

`upstream-contribution/blob-database/coverage-matrix.csv:26789`:

```
Xperia_5_V,sony,Qualcomm SM6375 Snapdragon 695,wifi,,regdb.bin,24278,
3a7d9c0fb0d9a4cf7cc610f976990c7f,,,n,P3,sony/pdx237/vendor/etc/wifi,WIFI_BLUETOOTH
```

One row, `blob_family=wifi`, no subfamily, `isa_identified` empty,
`interface_documented=n`, `db_type=WIFI_BLUETOOTH`. `[F]`

Device totals from the same matrix (re-derived, not copied): 69 rows for
`Xperia_5_V` — `adsp` 45, `other` 14, `boot` 5, `gpu` 4, `wifi` 1.
All 69 rows have `interface_documented=n` and an empty `isa_identified`. `[F]`

Identity:

- `upstream-contribution/blob-database/device-inventory.csv:175` —
  `sony,Xperia_5_V,pdx237,Qualcomm SM6375 Snapdragon 695,...,69,470583279,...`.
- `site/data/device-types.csv:229` — `Xperia_5_V,phone,mobile,` (type phone,
  build variant mobile). `[F]`

## 2. Prior art and the delta (RULE 0)

Queries and date are recorded verbatim in the issue's `SEARCH OC-4` comment
(`7252844582`) and Gate 0 comment (`7252870116`). Summary of what exists:

- Mainline Linux names the consumer: `drivers/net/wireless/ath/ath11k/hw.h`
  `#define ATH11K_REGDB_FILE_NAME "regdb.bin"`; `ath11k/core.c` fetches it via
  `ath11k_core_fetch_board_data_api_1()`; `ath11k/qmi.h`
  `ATH11K_QMI_BDF_TYPE_REGDB = 4`. `[F]`
- `qca/qca-swiss-army-knife` `ath11k-bdencoder` documents the sibling
  `board-2.bin` TLV container (regdbs are carried *inside* board-2.bin on
  some parts — Kernel Bugzilla 216832). It does not parse a standalone
  `regdb.bin` body. `[F]`
- `linux-firmware` `WHENCE` ships `ath11k/WCN6855/hw2.0/regdb.bin` and links
  `WCN6855/hw2.1/regdb.bin` to it. `[F]`
- This repo: `research/fleet/gpu-bdwlan.md` §6 decodes a **19,348 B** larry
  `regdb.bin` as a 14-byte-stride table with a `0xA028` marker;
  `research/fleet/wifi-family-spec.md:347` counts 92 `regdb` rows /
  2,090,606 B fleet-wide; `research/fleet/bm2n-isa-bt.md` §3 relates that
  table to bdwlan tag 19. `[F]`

None of that is a per-device Xperia_5_V wifi note, and none binds this
24,278 B / md5 `3a7d9c0f…` identity to its bytes. The delta is the census +
container decode + identity proof below.

## 3. Identity proof

`TheMuppets/proprietary_vendor_sony_pdx237` at branch `lineage-22.2`
(HEAD `ef6706b36357f017eafd303a001776441e9fc392`),
`proprietary/vendor/etc/wifi/regdb.bin`: `[F]`

| property | value |
|---|---|
| size | 24,278 B |
| md5 | `3a7d9c0fb0d9a4cf7cc610f976990c7f` |
| sha256 | `c1f5813558941e3ba51b003dd7e0240e7066dcc360b61db134444b2fd5adcaef` |
| git blob SHA-1 | `14ee02cc39d575e18e4ab32b587ed22fef8018e1` |

The md5 is byte-identical to the matrix row, so the DB row and the published
blob are the same object. `[F]`

**Cross-device twin.** `TheMuppets/proprietary_vendor_sony_pdx234`
(Xperia_1_V, same SM6375 SoC) at `lineage-22.2` ships a `regdb.bin` that is
**byte-identical** — `cmp -s` clean, same 24,278 B and same md5. `[F]`
`research/laptop/sharing-clusters.csv:2153` independently records this as a
2-device cluster: `3a7d9c0f…,regdb.bin,wifi,24278,2,pdx234;pdx237`. `[F]`

## 4. Container layout (measured)

Structure, verified by a stdlib `python3 -I` walk: `[F]`

```
offset 0     4 B     header: u32le 0x000493f6
offset 4     3,328 B 208 fixed 16-byte country records (4 + 208*16 = 3332)
offset 3332  20,946 B sparse tail, 16-byte-stride records in 10 runs
```

**Header.** `u32le@0 = 0x000493f6` (low `u16` `0x93f6`, high `u16` `0x0004`). The
high half `0x0004` is the only part that is not obviously data. `[F]`

**Country record, 16 bytes, 208 of them, contiguous from offset 4:**

| offset | content | measured |
|---|---|---|
| +0 | `u16le` | 32 distinct values, 1..137, `96` on 119 records |
| +2 | `u8` | 4 values: `0`×173, `2`×33, `1`×1, `11`×1 |
| +3 | ISO 3166-1 alpha-2, byte 1 | 26 distinct letters |
| +4 | ISO 3166-1 alpha-2, byte 2 | 26 distinct letters |
| +5 | `0x00` | constant, 208/208 |
| +6 | same code repeated, byte 1 | equals +3 on 208/208 |
| +7 | same code repeated, byte 2 | equals +4 on 208/208 |
| +8 | `u16le 0x1400` | constant, 208/208 |
| +10 | `u16le` | 5 values: `3`×150, `771`×35, `2`×17, `0`×3, `1`×3 |
| +12 | `u16le` | 2 values: `0`×204, `32`×4 |
| +14 | `u16le` | 208 distinct, 0..4,100 |

The two-letter code is duplicated at +3 and +6 with a NUL between, exactly as
`gpu-bdwlan.md` §6 describes for the 19,348 B variant. `[F]`

Codes: 208 records, **208 distinct** — no duplicate country. The first six are
`AF, AX, AL, DZ, AS, AD` and the last three are `JP, XA, XC`. `XA` and `XC` are
not ISO 3166-1 user-assigned codes in the usual sense, so the table carries at
least two non-country sentinels. The order is *not* sorted ASCII
(`sorted(codes) != codes`), so it follows the vendor's own table order rather
than alphabetical order. `[F]`

Present: `US GB JP CN DE IN KR TW BR AU CA FR RU SG HK` — all 15 checked are
present. `[F]`

**Tail.** From 3332 to EOF the region is 20,946 B and contains 290 records of
16 bytes each in 10 runs, separated by all-zero gaps: `[F]`

| run | bytes | records |
|---|---|---|
| 1 | 7,028–7,700 | 42 |
| 2 | 8,228–8,388 | 10 |
| 3 | 8,596–10,004 | 88 |
| 4 | 11,476–11,988 | 32 |
| 5 | 15,076–15,268 | 12 |
| 6 | 15,812–16,788 | 61 |
| 7 | 19,012–19,396 | 24 |
| 8 | 21,412–21,620 | 13 |
| 9 | 22,596–22,708 | 7 |
| 10 | 23,188–23,204 | 1 |

Only 4,640 of the 20,946 tail bytes are inside a record; the rest is zero
padding. The 16-byte stride is exact in every run (`len % 16 == 0`, 10/10). `[F]`

## 5. Two content variants at one size

The vendor tree ships **two different bodies of exactly 24,278 B** for this
filename, and which one you get depends on the branch: `[F]`

| branch | size | md5 |
|---|---|---|
| lineage-21, 22.0, 22.1, **22.2**, 23.0, 23.1 | 24,278 | `3a7d9c0fb0d9a4cf7cc610f976990c7f` |
| lineage-23.2, 24.0 | 24,278 | `2871e350fa91f7cfb7fce743af3448e9` |

The matrix row pins the first variant. Diffing the two: **22 bytes differ**, in
11 ranges, and the header word moves `0x000493f6` → `0x00049e68` (+2,674). The
first differing range is the header itself `[0,1]`; the rest are scattered in
the tail (`3330–3342`, `7446–7449`, `7688–7689`, `16570–16578`). `[F]`

So size is **not** a content identity for this family: two builds share
24,278 B and differ. This is the same lesson the repo already records for
`dtb.img` (7 rows, one size, 7 md5s) but has not recorded for `regdb.bin`. `[F]`

## 6. Census gap — the matrix files 1 of 5 files in this directory

`TheMuppets/proprietary_vendor_sony_pdx237@lineage-22.2` `proprietary/vendor/etc/wifi/`
contains **five** files, but the coverage matrix records only `regdb.bin`: `[F]`

| file | bytes | md5 | in matrix as `wifi`? |
|---|---|---|---|
| `regdb.bin` | 24,278 | `3a7d9c0f…` | **yes** |
| `bdwlan.e17` | 88,760 | `2109fb57165de464a2c2d960b297ee7e` | no |
| `bdwlan.e30` | 88,760 | `2109fb57165de464a2c2d960b297ee7e` | no |
| `bdwlan.e31` | 88,760 | `16a027d9d4a6fc11c34bbe68da96c612` | no |
| `wifi_txpower.conf` | 928 | `7750a1e1cdbab08581d3e29357835261` | no |

`grep` over the matrix for `sony/pdx237/vendor/etc/wifi` returns exactly one
row. `bdwlan.e17` appears 30 times fleet-wide but never for this device, and
`wifi_txpower.conf` appears **0** times in the whole matrix. `[F]`

Two consequences, both honest: `[I]`

1. The `wifi` family count for Xperia_5_V is a **floor**, not a total. The
   device ships four more wireless-relevant files the DB does not file here.
2. `bdwlan.e17` and `bdwlan.e30` are the same 88,760 B body under two names
   (`2109fb57…`), and `bdwlan.e31` is a different body at the same size —
   the same size-is-not-identity pattern as §5.

`wifi_txpower.conf` (928 B, text) is a configuration file, not firmware; it is
listed for completeness, not as a blob.

## 7. Interface facts

What is established: the file is consumed by mainline `ath11k` as a
board-data/regdb payload (`ATH11K_QMI_BDF_TYPE_REGDB = 4`), fetched by name
`regdb.bin` and handed to the firmware via the QMI board-data path. `[F]`

What the container says about itself: it is a self-contained country→rules
table (208 entries) plus a 290-record tail, with no pointer table and no
length field that closes on the file size — `u32@0` is `0x493f6` (300,022)
against a 24,278-byte file, so it is not a length. `[F]`

## 8. Honest negatives

1. **The header word is unexplained.** `u32le@0 = 0x000493f6` matches none of
   `crc16-ccitt(d)`, `crc16-ccitt(d[4:])`, `crc32` low/high, `adler32`
   low/high, `sum(u16)`, or byte-swapped forms of those, on either variant.
   No public source describes it. `[N]`
2. **No ISA is established**, and none is claimed. `isa_identified` is empty
   on the matrix row and on all 69 Xperia_5_V rows. The file is a data table,
   not a code image, so an ISA may not apply at all — but that is not proven
   here. `[N]`
3. **The `+14` field is not decoded.** It is 208 distinct values in 0..4,100,
   not monotonic (167 of 207 pairs increase), not a multiple of 4 on 93 of 208
   records, and not a simple cumulative count. Its relation to the tail runs is
   unproven. `[N]`
4. **The `+0` and `+10`/`+12` fields are not decoded.** `+0` takes 32 values
   with `96` dominant (119/208); `+10` takes `3` (150), `771` (35), `2` (17),
   `0`/`1` (3 each); `+12` is `0` except 4 records carrying `32`. Their meaning
   (channel sets, power limits, DFS flags) is a guess and is not asserted. `[N]`
5. **No public same-identity artifact.** A 24,278 B `regdb.bin` is reported for
   WCN6750 `Nothing_Spacewar` in `kvalo/ath11k-firmware`, but the file is not
   fetchable at the paths tried (404 on three hosts) and no md5 is published,
   so the "same 24,278 B" match is **size-only and unverified**. `[N]`
6. **No OTA ↔ vendor byte identity.** The vendor tree is the published
   LineageOS extraction; nothing here proves it equals any Sony
   `pdx237` firmware package payload. `[N]`
7. **The two-variant split is dated only by branch.** No commit message or
   vendor package version was read to explain the lineage-23.2 change. `[N]`

## 9. Rule 1 findings (recorded, outside this issue's file wall)

- `upstream-contribution/blob-database/coverage-matrix.csv` files **1 of 5**
  files in `sony/pdx237/vendor/etc/wifi` under `wifi`; `wifi_txpower.conf` has
  **0** rows fleet-wide. Shared DB file, not edited here. `[F]`
- `research/fleet/gpu-bdwlan.md` §6 and `research/fleet/wifi-family-spec.md`
  describe only the **19,348 B / 14-byte-stride / `0xA028`** variant. This
  device's **24,278 B / 16-byte-stride / `0x1400`** variant is a different
  generation of the same container and is not described there. Fleet doc, not
  edited here. `[F]`
- `research/laptop/sharing-clusters.csv:2153` already records the 2-device
  cluster correctly; no correction needed. `[F]`

## 10. Reproduction

```sh
curl -sSL -o regdb.bin \
  https://raw.githubusercontent.com/TheMuppets/proprietary_vendor_sony_pdx237/lineage-22.2/proprietary/vendor/etc/wifi/regdb.bin
md5sum regdb.bin        # 3a7d9c0fb0d9a4cf7cc610f976990c7f
python3 -I - <<'PY'
import pathlib,struct
d=pathlib.Path('regdb.bin').read_bytes()
print(len(d),hex(struct.unpack_from('<I',d,0)[0]))
for k in range(208):
    r=4+16*k
    print(d[r+3:r+5].decode(),struct.unpack_from('<H',d,r)[0],
          struct.unpack_from('<H',d,r+10)[0],struct.unpack_from('<H',d,r+14)[0])
PY
```

Clean-room: all artifacts are facts derived from a public vendor tree and
public GPL source; no proprietary payload committed; stdlib-only
`python3 -I`; every number verified by command output. `[F]`
