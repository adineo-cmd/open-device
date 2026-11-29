# sony Xperia_10 — `gpu` family (9 rows / 91,412 B, a530 microcode + one a508 shader ZAP)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1901](https://github.com/adineo-cmd/open-device/issues/1901).

Gate −1: extends device work; `docs/devices/xiaomi/Poco_3S/gpu.md` (#1784, the
6-device a5xx study, the `WIFI_BLUETOOTH`-on-`a530*` label defect, the
chip-scoped-`zap` vs family-scoped-microcode rule, and the a5xx
one-size-one-md5 property), `research/soc/Qualcomm-MSM8998-Snapdragon-835-gpu.md`
§3.1 (`a5xx_catalog.c` `.zapfw`/`.fw` split), `research/laptop/sharing-clusters.csv`,
`Xperia_10/boot.md` (#1898) and `bt.md` (#1899) are cited and reused, not
rebuilt. Gate 0: comment 7256795122 — 5 exact GitHub code-search queries,
decision **PARTIAL**; two zero counts, plus a vendor-manifest fetch `[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. The 9 rows `[F]`

| filename | bytes | md5 | `db_type` | devices sharing this md5 |
|---|---:|---|---|---:|
| `a508_zap.mdt` | 6,684 | `2831adca2b97086d64d8a45af2e11de3` | `ELF64` | 5 |
| `a530_gpmu.fw2` | 8,052 | `2e9ddbd0569cd468e4f510ba78161f5f` | `WIFI_BLUETOOTH` | 5 |
| `a530_pfp.fw` | 16,820 | `b501ac92d5448494a4834edce5b6e5fc` | `WIFI_BLUETOOTH` | 5 |
| `a530_pm4.fw` | 19,652 | `68d56e5b64604195d68ae26108e37da8` | `WIFI_BLUETOOTH` | **6** |
| `a530v1_pfp.fw` | 11,388 | `509665e3c3c13194c6a9780085f8ba37` | `WIFI_BLUETOOTH` | 5 |
| `a530v1_pm4.fw` | 15,424 | `5e04bd3c82303a1f09554548ffa8f827` | `WIFI_BLUETOOTH` | 5 |
| `a530v2_seq.fw2` | 2,604 | `105095e441b51baf624fe4caf4a6314c` | `WIFI_BLUETOOTH` | 5 |
| `a530v3_gpmu.fw2` | 8,184 | `169b8c19d944b88d5ad9df114e111f5c` | `WIFI_BLUETOOTH` | 5 |
| `a530v3_seq.fw2` | 2,604 | `d0de184692249ff12eebc90c4560a8ac` | `WIFI_BLUETOOTH` | 5 |

Rows / bytes / distinct md5: **9 / 91,412 / 9** — no duplicate rows, one path
`sony/kirin/vendor/firmware` `[F]`. The 9 rows are **0.2542 %** of the device's
35,956,348 B slice and 9 of its 28 rows `[F]`. All are `priority=P3`,
`interface_documented=n`, with blank `blob_subfamily`, `isa_identified` and
`sha256_if_listed` `[F]`.

## 2. The `db_type` defect, restated for this device `[F]`/`[S, via prior]`

**Eight of the nine rows are tagged `WIFI_BLUETOOTH`** although all eight are
Adreno a5xx microcode (`a530_*`, `a530v1_*`, `a530v2_seq`, `a530v3_*`) `[F]`.
`Poco_3S/gpu.md` (#1784) established that all **42** fleet `gpu` rows tagged
`WIFI_BLUETOOTH` are `a530*` files on exactly the six a5xx devices, that
`db_type` here tracks the filename shape (`.fw`/`.fw2` → wireless bucket,
`.mdt` → `ELF64`) rather than the function, and that the matrix carries no
`db_type` provenance column `[S, via prior]`/`[I]`. This device contributes 8 of
those 42 rows; the remaining shader row (`a508_zap.mdt`) is correctly `ELF64`
`[F]`.

## 3. Sibling sharing: 9/9 identical to four Xperias, 1/3 to `Poco_3S` `[F]`

Verified against the five other a5xx devices `[F]`:

| sibling | its `gpu` files | exact `(filename, md5)` matches with this device |
|---|---:|---:|
| `Xperia_10_Plus` | 10 | **9** (it adds `a512_zap.mdt`) |
| `Xperia_XA2` | 9 | **9** |
| `Xperia_XA2_Plus` | 9 | **9** |
| `Xperia_XA2_Ultra` | 9 | **9** |
| `Poco_3S` | 3 | **1** (`a530_pm4.fw`) |

No shared filename carries a different md5 between this device and any of the
four Xperias — the multiset is an exact subset of a 10-file superset `[F]`. With
`Poco_3S`, the single divergence is `a530_pfp.fw`: `b501ac92`/16,820 B here versus
`87ff2b00`/17,108 B there `[F]`, matching #1784's "PFP is the discriminator, PM4
is fleet-constant" finding `[S, via prior]`. `a530_pm4.fw` is byte-identical on
all six a5xx devices `[F]`.

Within this device the sharing splits by family: the GPU microcode is shared with
four siblings, while its `boot.img` md5 is corpus-unique (#1898) and its
`tzhdcp.mdt` is shared with the same five Sony devices (#1904) `[F, via prior]` —
three families, three sharing behaviours, one device set `[I]`.

## 4. Vendor manifest: the corpus is a strict subset `[S, external]`

`AndroidBlobs/vendor_sony_kirin` `kirin-vendor.mk` @
`kirin-user-9-P-GANGES-CAF-190726-0522-1-dev-keys` (243,269 B, 1,938 lines) lists
**70** `vendor/sony/kirin/proprietary/vendor/firmware/` entries, including all
nine rows here `[S, external]`. Two deltas follow:

- it ships **`a508_zap.b00`, `.b01`, `.b02` and `.elf`** alongside
  `a508_zap.mdt` — so the corpus's lone `.mdt` is a **partial capture** of a
  5-file split set, closing the open question #1784 left for a5xx ("genuinely
  single-file, or companions not extracted") in favour of the latter `[S, external]`/`[I]`;
- it also ships a full **`a512_zap`** set (`.b00`–`.b02`, `.elf`, `.mdt`) that this
  device's corpus slice does not contain at all — that file is present on
  `Xperia_10_Plus` only `[F]`/`[S, external]`.

The manifest also carries `a225`/`a300`/`a330`/`a420`/`a540`/`leia` GPU entries and
a `bu64747gwz.coeff`/`.prog` pair that the corpus does not attribute to this
device `[S, external]`. None of this changes the row count here; it bounds how
much of the vendor set the census reached `[I]`.

## 5. Local payload check and honest negatives `[N]`/`[U]`

- **0/9** rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- No ISA is claimed: `isa_identified` is blank on 9/9 and `db_type=ELF64` is the
  corpus's own column, not a header read here `[N]`/`[U]`. The Adreno microcode
  container and the `.zapfw` binding are credited from `a5xx_catalog.c` prior art,
  not re-derived `[S, via prior]`.
- No claim is made about which chip `a508` denotes, or about on-device GPU
  presence `[U]`; the inventory `soc` cell is blank `[F]`.
- No bytes were fetched or committed.

## 6. Status

`gpu` on Xperia_10 is **present as 9 rows / 91,412 B / 9 md5**: eight Adreno a5xx
microcode files (all mislabelled `WIFI_BLUETOOTH`) and one `a508_zap.mdt` shader
ZAP, identical to four Xperia siblings and partially to `Poco_3S`. A public
vendor manifest shows the corpus holds a strict subset of the vendor set,
including only 1 of the 5 `a508_zap` files. No byte claims were made.
