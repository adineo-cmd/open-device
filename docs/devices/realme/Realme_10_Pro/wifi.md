# Realme_10_Pro — WiFi firmware family (106 rows)

**Issue:** #1833 · **Slot:** OC-4 · **Date:** 2026-11-28
**Source:** `upstream-contribution/blob-database/coverage-matrix.csv`, all rows
with `device == "Realme_10_Pro"`. Every number below is re-derived from that
committed table with `python3 -I` and stdlib Python (§7), and from one fresh
`linux-firmware` `WHENCE` fetch (§6). No proprietary payload was opened or
committed.

**Evidence classes:** `[F]` fact (measured on bytes or on a committed table,
with the command in §7) · `[I]` inference · `[H]` hypothesis · `[N]` honest
negative (probed, not found).

**Status:** PRESENT but **not 106 WiFi firmware files**. The issue's 106 rows are
all `blob_family=wifi`; only **78** are Qualcomm `bdwlan` board data, **26** are
Ilitek touch-controller firmware misfiled under `wifi`, one is a 405 B PDR
registry and one is a regulatory-domain file. No WiFi *firmware image* is
present for this device in the committed corpus — the real WLAN/MDSP image is
`amss20.bin` (276,852,253 B) under `blob_family=modem`, which is outside this
issue's family wall `[F]`/`[N]`.

---

## 1. The 106 rows, decomposed `[F]`

| component | rows | bytes | distinct md5 | evidence |
|---|---:|---:|---:|---|
| `bdwlan*` board data | 78 | 2,053,584 | 74 | Qualcomm board-data bodies, all 26,328 B |
| `FW_NF_ILI7807S_*` | 26 | 9,793,346 | 12 | **Ilitek touch** firmware, not WiFi (§3) |
| `wlanpdr.jsn` | 1 | 405 | 1 | PDR service registry, same md5 fleet-wide |
| `regdb.bin` | 1 | 19,348 | 1 | regulatory-domain file, 92 corpus rows |
| **total** | **106** | **11,866,683** | **88** | exact partition, no unclassified rows |

`blob_subfamily=wpss` contains **79** rows — 78 `bdwlan*` plus `wlanpdr.jsn` —
and is a strict subset of the 106 `wifi` rows. The remaining 27 are the 26
`FW_NF_ILI7807S_*` rows and `regdb.bin`, which carry an empty `blob_subfamily`.
So "106 WiFi rows" and "79 `wpss` rows" are both correct counts of different
sets, not a disagreement `[F]`.

All 106 rows have `interface_documented=n`, `isa_identified` empty and
`priority=P3` `[F]`. `db_type` is `WIFI_BLUETOOTH` on 103 rows, `WIFI` on 2 and
`UNKNOWN` on 1 (the `wlanpdr.jsn`) `[F]`. Those labels are corpus metadata, not
an interface or ISA determination (§5).

## 2. The 78 `bdwlan` rows — board-id grammar `[F]`

| form | rows | board ids | bytes |
|---|---:|---|---:|
| `bdwlan.%03x` (three hex) | 17 | `0x102,104–109,10b,10c,10e,10f,111,201–205` | 26,328 each |
| `bdwlan.b%02x` (two hex) | 58 | `04,07,09,0a,0b,0d,0e,0f,14,15,30–3a,3c–3f,41,42,44–4a,4b–4f,52,53,55,57–59,5a–5d,5f,61,63–66,68,70,71` (all hex) | 26,328 each |
| `bdwlanu.b65` | 1 | `0x65` under the `u` infix | 26,328 |
| `bdwlan.bin` | 2 | wildcard (`0xFF`) | 26,328 each |

Every one of the 78 bodies is **exactly 26,328 B** — the fleet's invariant
board-data size (§10). The three forms are all explained by already-documented
family rules, credited not rebuilt:

- The three-hex form is the `wlfwd` `%03x` convention. All 17 ids are exactly
  `"%03x" % id`, verified by round-trip `[F]`.
- The two-hex `b` form is `cnss2`'s `bdwlan.b%02x` arm; the `u` prefix is a
  separate infix family also covered in `research/fleet/wifi-wpss.md` §3.1.
- `bdwlan.bin` is the `0xFF` wildcard.

`bdwlan.bin` appears **twice** on this device, with **two different md5s**
(`7d8a9189fe25…` and `1e023e0b61f0…`, both 26,328 B) `[F]`. It is one of the
**four** same-name, different-content conflicts in `wifi-wpss.md` §7 — *not*
one of the eight identical-md5 repeats. An earlier draft of this document
reversed that, calling it an exact duplicate; the fleet table already lists it
under the conflicts. What the second copy is (a different partition build, or
an ingest collision) is not recoverable from the committed columns `[N]`.

**Gaps are not missing firmware.** Within the two-hex ids `0x00–0x71`, 56 values
are absent. A board-id list is sparse by construction: the matrix records only
boards a given product actually ships. Reporting the gaps as absent firmware
would be a census gap, not a structural finding `[I]`/`[N]`.

**Dedup:** 78 rows → **74 distinct md5**, four bodies each appearing twice
(`9a11dcb00a689f…`, `dab79be38dffc6…`, `08b2597dd344e0…`, `e3bcb1fabd14f8…`).
Four excess rows, all exact repeats `[F]`.

## 3. The 26 `FW_NF_ILI7807S_*` rows are touch firmware `[F]`

| basename | rows | sizes | distinct md5 |
|---|---:|---|---:|
| `FW_NF_ILI7807S_DSJM.img` | 4 | 358,969 / 391,773 | 3 |
| `FW_NF_ILI7807S_DSJM_FAE.img` | 4 | 358,761 / 391,565 | 3 |
| `FW_NF_ILI7807S_HUAXING.img` | 4 | 392,133 | 1 |
| `FW_NF_ILI7807S_HUAXING_FAE.img` | 4 | 391,925 | 1 |
| `FW_NF_ILI7807S_JDI.img` | 1 | 392,133 | 1 |
| `FW_NF_ILI7807S_JDI_FAE.img` | 1 | 391,925 | 1 |
| `FW_NF_ILI7807S_TIANMA.img` | 4 | 358,969 | 1 |
| `FW_NF_ILI7807S_TIANMA_FAE.img` | 4 | 358,761 | 1 |
| **total** | **26** | — | **12** |

26 rows but only 12 distinct contents: **14** rows are exact duplicates of an
existing `(filename, md5)` pair `[F]`.

These are **not WiFi**. Three independent lines of evidence:

1. The names encode a panel vendor (`DSJM`, `HUAXING`, `JDI`, `TIANMA`) and a
   `FW_NF` prefix. `JDI` is Japan Display Inc.; `TIANMA` is Tianma Microelectronics.
2. `research/fleet/other-touch.md` §"controller → mainline driver" identifies
   **Ilitek ILI7807S** with mainline `drivers/input/touchscreen/ilitek_ts_i2c.c`;
   its §hexdump shows `NF_ILI7807S_TIAN` at offset `0x20` and a relative path
   `tp/20121/FW_NF_ILI7807S_TIANMA.img` at `[0x14:0xd0)` — `tp/` is touch-panel.
3. The mainline source itself was re-fetched on 2026-11-28: `ilitek_ts_i2c.c`
   (15,548 B) opens with "ILITEK Touch IC driver", defines
   `ILITEK_TP_CMD_GET_FW_VER 0x40`, and its `of_match_table` lists
   `ilitek,ili21xx`/`ili23xx`/`ili25xx` compatible strings. The Novatek driver
   `novatek-nvt-ts.c` (9,061 B) covers `NT11205` and `NT36672A`, **not** ILI7807S
   `[F]`.

**Rule 1 finding — a stale claim in prior lab work.** `research/fleet/wifi-family-spec.md`
lines 345, 353 and 516–517 calls `FW_NF_ILI7807S_*` "Novatek **display** firmware"
and "Novatek display driver IC". That conflicts with `other-touch.md`, with the
`ILI` prefix (Ilitek, not Novatek's `NT`), and with the re-fetched mainline
sources. It is **not edited here**: that file is outside this issue's file wall
(#836 owns it). Recorded for the lead, with the exact lines and the corrected
reading `[F]`.

Whether this Ilitek firmware ships on the device's touch panel is not verifiable
from a committed table; the classification above is from naming, path strings in
`other-touch.md`, and the controller identity, not from a payload opened in this
session `[I]`.

## 4. `wlanpdr.jsn` and `regdb.bin` `[F]`

- `wlanpdr.jsn`: 405 B, md5 `1a4a6904fc55234e68b68ebf4ddefe87`, `db_type=UNKNOWN`.
  This is the same md5 and size as the fleet-wide PDR service registry in
  `research/fleet/wifi-wpss.md` §1 — a JSON manifest, not firmware.
- `regdb.bin`: 19,348 B, md5 `f94fc7f186e638826b56f8710d53cfc3`,
  `db_type=WIFI_BLUETOOTH`. There are **92** `regdb.bin` rows across **61**
  devices in the corpus, all under `blob_family=wifi` with an empty
  `blob_subfamily`. `linux-firmware` declares `ath11k/WCN6855/hw2.0/regdb.bin`
  in `WHENCE`, so the filename is upstream, but the device's copy is not tied to
  that build by any committed column `[N]`.

## 5. Interface and ISA — honest negatives `[N]`

- `interface_documented=n` on **106/106** rows. No interface is documented in
  the corpus for this device's WiFi family.
- `isa_identified` is empty on **106/106** rows. No ISA was identified. The
  `db_type=WIFI_BLUETOOTH` label does **not** specify an instruction set.
- The real WLAN firmware image (`amss20.bin`, 276,852,253 B) is filed under
  `blob_family=modem`, not `wifi`; its ISA is outside this issue's family wall.
  No payload of any kind was opened in this session, so no byte-level ISA claim
  is made.
- No upstream `board-2.bin` body was compared to a `bdwlan` body on this device.
  The upstream containers are available but the device payloads are not
  committed, so body identity is **not established** `[N]` (same honest negative
  as `wifi-wpss.md` §5).

## 6. Structural absence in `linux-firmware` `[F]`/`[N]`

`WHENCE` was re-fetched on 2026-11-28 from
`https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/plain/WHENCE`
with a size guard; the accepted copy is **542,574 B / 11,958 lines**, matching
the larger of the two sizes recorded in prior lab notes
(`research/fleet/modem-modem-config.md` §'DELTA under-reported by 286 B / 4 lines').

Case-insensitive match counts in that file:

| query | hits |
|---|---:|
| `ILI7807S` | 0 |
| `bdwlan` | 0 |
| `bdwlan.102` | 0 |
| `Realme` | 0 |
| `wlanpdr` | 0 |
| `regdb.bin` | 2 |
| `wpss` | 5 |

The two `regdb.bin` lines are `File: ath11k/WCN6855/hw2.0/regdb.bin` (line 4178)
and a `hw2.1` symlink (line 4188). No `Realme` path, no `bdwlan` board data, no
ILI7807S touch firmware and no `wlanpdr` appear. This is **structural absence
from the upstream tree**, not merely a missing row: `linux-firmware` does not
ship this device's payloads. The corpus rows are the only committed evidence
for them `[F]`/`[N]`.

## 7. Reproduction

All commands are stdlib-only under `python3 -I`. `M` is
`upstream-contribution/blob-database/coverage-matrix.csv`.

```sh
python3 -I -c "
import csv,re
from collections import Counter
M='upstream-contribution/blob-database/coverage-matrix.csv'
R=[r for r in csv.DictReader(open(M)) if r['device']=='Realme_10_Pro']
w=[r for r in R if r['blob_family']=='wifi']
g={'bdwlan':[],'FW_NF':[],'wlanpdr':[],'regdb':[]}
for r in w:
    f=r['filename']
    if f.startswith('bdwlan'): g['bdwlan'].append(r)
    elif f.startswith('FW_NF_ILI7807S'): g['FW_NF'].append(r)
    elif f=='wlanpdr.jsn': g['wlanpdr'].append(r)
    elif f=='regdb.bin': g['regdb'].append(r)
for k,v in g.items():
    print(k,len(v),sum(int(r['size_bytes']) for r in v),len({r['md5_db'] for r in v}))
print('total',len(w),sum(int(r['size_bytes']) for r in w))
print('wpss',sum(1 for r in R if r['blob_subfamily']=='wpss'))
print('db_type',dict(Counter(r['db_type'] for r in w)))
"
```

Output: `bdwlan 78 2053584 74`; `FW_NF 26 9793346 12`; `wlanpdr 1 405 1`;
`regdb 1 19348 1`; `total 106 11866683`; `wpss 79`;
`db_type {'WIFI_BLUETOOTH':103,'WIFI':2,'UNKNOWN':1}`.

```sh
python3 -I -c "
import csv,re
M='upstream-contribution/blob-database/coverage-matrix.csv'
R=[r for r in csv.DictReader(open(M)) if r['device']=='Realme_10_Pro']
w=[r for r in R if r['blob_family']=='wifi']
num=sorted(r['filename'] for r in w if re.fullmatch(r'bdwlan\.[0-9][0-9a-f]{2}',r['filename']))
b=sorted(r['filename'] for r in w if re.fullmatch(r'bdwlan\.b[0-9a-f]{2}',r['filename']))
print('3hex',len(num),[int(x.split('.')[1],16) for x in num])
print('2hex',len(b),[int(re.fullmatch(r'bdwlan\.b([0-9a-f]{2})',x).group(1),16) for x in b])
print('sizes',sorted({int(r['size_bytes']) for r in w if r['filename'].startswith('bdwlan')}))
"
```

Output: `3hex 17` with the 17 ids of §2; `2hex 58` with the 58 ids of §2;
`sizes [26328]`.

```sh
for q in ILI7807S bdwlan Realme wlanpdr regdb.bin wpss; do
  printf '%-12s %s\n' "$q" "$(grep -ci "$q" WHENCE)"
done
```

Run on the fetched `WHENCE`: `0, 0, 0, 0, 2, 5` respectively.

## 8. Relationship to prior art

- `research/fleet/wifi-wpss.md` supplies the family census, the `b<NN> ≡ phdr
  NN` law, the `bdwlan.b`→`e` ELF-wrapper law, and the `cnss2`/`wlfwd` board-id
  forms. Its §1 and §7 already name this device (PDR registry; duplicated
  `bdwlan.bin`). This document **cites** those findings and adds only the
  per-device decomposition and the touch-firmware misclassification.
- `research/fleet/wifi-family-spec.md` supplies the container grammar and tag
  table. Its ILI7807S attribution is corrected in §3, not overwritten.
- `research/fleet/other-touch.md` supplies the ILI7807S controller identification
  and `tp/` path evidence.
- `cnss2/qmi.c` is a **vendor** driver, not mainline (see `wifi-wpss.md` §4);
  the `%03x` rule is attributed to `wlfwd` as documented there, not re-derived.

## 9. Open items `[N]`

1. Which board id the device's firmware loader actually requests, and whether
   the 17 three-hex bodies are selected by a vendor-specific filename builder,
   cannot be determined from the matrix. `[N]`
2. Whether the 26 Ilitek files are the firmware actually loaded by this product
   (versus stale captured files) is not probed; no payload was opened. `[N]`
3. `regdb.bin`'s country bitmap and the source build of the device copy are
   unknown. `[N]`
4. `isa_identified` is empty on all 106 rows; this document does not guess an
   ISA from a filename. `[N]`

## 10. One-line result

The 106 `wifi` rows on Realme_10_Pro are **78 board-data bodies (all 26,328 B),
26 Ilitek touch firmware rows misfiled under `wifi`, one PDR manifest and one
regdb file**; no WiFi firmware image or ISA is evidenced in this family, and
`linux-firmware` structurally ships none of the device-specific files `[F]`.
