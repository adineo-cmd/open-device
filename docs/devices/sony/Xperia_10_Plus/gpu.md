# sony Xperia_10_Plus (mermaid / pdx201) — `gpu` family (10 rows / 98,096 B, the 9-row a5xx sibling superset plus a device-unique `a512_zap.mdt`)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1919](https://github.com/adineo-cmd/open-device/issues/1919).

Gate −1: extends device work; `Xperia_10/gpu.md` (#1901, nine rows and the
`WIFI_BLUETOOTH` label defect), `Poco_3S/gpu.md` (#1784, six-device a5xx study),
`research/soc/Qualcomm-MSM8998-Snapdragon-835-gpu.md` §3.1 (`.zapfw`/`.fw`
split), `Xperia_10_Plus/bt.md` (#1917, the eight false-positive tags) and
`cdsp.md` (#1918, the `a512_zap.mdt` guard) are cited and reused, not rebuilt.
Gate 0: comment 7261116809 — 5 exact GitHub code-search queries, decision
**PARTIAL**; one zero count, one high-noise query, no public byte-level spec.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. The 10 rows `[F]`

| filename | bytes | md5 | `db_type` | devices with this md5 |
|---|---:|---|---|---:|
| `a508_zap.mdt` | 6,684 | `2831adca2b97086d64d8a45af2e11de3` | `ELF64` | 5 |
| `a512_zap.mdt` | 6,684 | `851eac4307ae0188637c3507b7824677` | `ELF64` | **1** |
| `a530_gpmu.fw2` | 8,052 | `2e9ddbd0569cd468e4f510ba78161f5f` | `WIFI_BLUETOOTH` | 5 |
| `a530_pfp.fw` | 16,820 | `b501ac92d5448494a4834edce5b6e5fc` | `WIFI_BLUETOOTH` | 5 |
| `a530_pm4.fw` | 19,652 | `68d56e5b64604195d68ae26108e37da8` | `WIFI_BLUETOOTH` | **6** |
| `a530v1_pfp.fw` | 11,388 | `509665e3c3c13194c6a9780085f8ba37` | `WIFI_BLUETOOTH` | 5 |
| `a530v1_pm4.fw` | 15,424 | `5e04bd3c82303a1f09554548ffa8f827` | `WIFI_BLUETOOTH` | 5 |
| `a530v2_seq.fw2` | 2,604 | `105095e441b51baf624fe4caf4a6314c` | `WIFI_BLUETOOTH` | 5 |
| `a530v3_gpmu.fw2` | 8,184 | `169b8c19d944b88d5ad9df114e111f5c` | `WIFI_BLUETOOTH` | 5 |
| `a530v3_seq.fw2` | 2,604 | `d0de184692249ff12eebc90c4560a8ac` | `WIFI_BLUETOOTH` | 5 |

Rows / bytes / distinct md5: **10 / 98,096 / 10** — no duplicate rows, one path
`sony/mermaid/vendor/firmware` `[F]`. The byte total verifies as
6,684 + 6,684 + 8,052 + 16,820 + 19,652 + 11,388 + 15,424 + 2,604 + 8,184 +
2,604 = **98,096** `[F]`. These 10 rows are 34.5 % of the device's 29 rows and
0.2702 % of its 36,307,096-B slice `[F]`. All are `P3`, `interface_documented=n`,
with blank subfamily/`isa`/`sha` `[F]`.

**Eight** rows carry the false `WIFI_BLUETOOTH` tag (all `a530*` microcode)
`[F]`; the two `.mdt` shader headers are tagged `ELF64` `[F]`. This is the same
filename-shape defect recorded in #1901/#1784 and the source of the eight
false-positive `bt` tags in #1917 `[S, via prior]`/`[I]`.

## 2. The sibling superset `[F]`/`[S, via prior]`

`Xperia_10/gpu.md` (#1901) documented a 9-row family on `Xperia_10` — the eight
`a530*` microcode files plus `a508_zap.mdt` `[S, via prior]`. This device is
the exact 10-row superset: **9 of 10 rows are byte-identical** to `Xperia_10`,
with `a512_zap.mdt` the sole addition `[F]`. The sharing extends to `Xperia_XA2`,
`Xperia_XA2_Plus` and `Xperia_XA2_Ultra`: all nine shared rows have the same
md5s on all five a5xx Xperias `[F]`. `a530_pm4.fw` alone also appears on
`Poco_3S` (six devices total) `[F]`, matching #1784's "PM4 is fleet-constant"
finding `[S, via prior]`. `a512_zap.mdt` is corpus-unique to this device `[F]`.

This is a sharp contrast with this device's `adsp` (#1915), `bt` (#1917) and
`cdsp` (#1918) absences: the same SDM636 device carries a fully shared a5xx
GPU microcode set while the DSP/RF families are empty `[I]`. #1901 made the
same observation for `Xperia_10` `[S, via prior]`.

## 3. Vendor-manifest capture bound `[S, external]`/`[I]`

`AndroidBlobs/vendor_sony_mermaid` `mermaid-vendor.mk` @ tag
`mermaid-user-9-P-GANGES-CAF-190723-0604-1-dev-keys` (248,644 B, 1,947 lines)
lists `[S, external]`:

- all **8** `a530*` microcode files, exactly the eight corpus rows;
- a **5-file** `a508_zap` split image (`.b00`/`.b01`/`.b02`/`.elf`/`.mdt`);
- a **5-file** `a512_zap` split image with the same five suffixes.

The corpus captures the eight microcode files plus **only the `.mdt` headers**
of the two ZAP images — 2 of 10 split-image files `[S, external]`/`[I]`. This is
the same header-only capture shape as `ipa_fws.mdt` (#1911) and the `other` TAs
(#1912). By contrast `lineageos-on-pdx201/proprietary_vendor_sony_pdx201`
`pdx201-vendor.mk` @ `lineage-21` (177,072 B) lists **0** of these 10 stems
`[S, external]` — a sparser vendor drop for the same device, so the two
manifests are complementary rather than contradictory `[I]`.

## 4. Local payload check and honest negatives `[F]`/`[N]`/`[U]`

- **0/10** rows have byte-identical local payloads in `data-fetch/`; no
  mermaid/pdx201 tree is local `[F]`.
- No ZAP header parse, microcode ELF/section read, signature check, ISA
  measurement or disassembly was performed `[N]`/`[U]`. The `.zapfw`/`.fw`
  split is credited from prior work, not re-derived `[S, via prior]`.
- `soc=Qualcomm SDM636 Snapdragon 636` (`soc_source=builds.csv`) `[F]` is not
  used to infer GPU model or clock capability `[U]`.
- No bytes were fetched or committed.

## 5. Status

`gpu` on Xperia_10_Plus is **present as 10 rows / 98,096 B / 10 md5**: an
a5xx microcode set shared byte-for-byte with four Xperia siblings (plus
`Poco_3S` for one file) and two ZAP headers, one of which (`a512_zap.mdt`) is
device-unique. The vendor manifest confirms a 2/5 header-only capture of two
ZAP split images. No header or hardware claims are made.
