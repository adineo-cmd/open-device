# sony Xperia_1_II (pdx215-labelled rows) — `other` family (12 rows / 235,964 B / 12 md5: four device-unique speaker amps, three device-unique headers/touch, and five sibling-shared rows)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1939](https://github.com/adineo-cmd/open-device/issues/1939).

Gate −1: extends device work; `Xperia_1_II/tz.md` (#1940, the six-TA set and
the `Xperia_5_II` control), `research/laptop/qualcomm-adreno-a650-fleet.md`
§4.1 (payload-backed proof that `touch_module_id_0x83.img` is pdx203 content),
`research/fleet/other-audio.md`, `research/fleet/other-touch.md`,
`Xperia_10_IV/other.md` (#1912) and `Xperia_10_V/other.md` (#1930) are cited and
reused, not rebuilt. Gate 0: comment 7272461764 — 5 exact GitHub code-search
queries, **PARTIAL**: 0 / 0 / 18 / 3 / 0 hits; public device/vendor trees,
a mainline DTS and a build-prop archive only, no payload decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; two public pdx215 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`,
`[M, via prior]`. No payload bytes were read or committed.

## 1. The 12 rows `[F]`

| filename | bytes | md5 | `db_type` | devices with this md5 |
|---|---:|---|---|---:|
| `L-cs35l41-dsp1-spk-cali.bin` | 1,544 | `9ce61887…` | `AUDIOAMP` | **1** (this device) |
| `L-cs35l41-dsp1-spk-prot.bin` | 5,204 | `7319f4f9…` | `AUDIOAMP` | **1** |
| `R-cs35l41-dsp1-spk-cali.bin` | 1,552 | `d75dfde4…` | `AUDIOAMP` | **1** |
| `R-cs35l41-dsp1-spk-prot.bin` | 5,208 | `1aa3139a…` | `AUDIOAMP` | **1** |
| `egista.mdt` | 7,516 | `7a24c206…` | `ELF64` | **1** |
| `ipa_uc.mdt` | 7,116 | `2c6cb199…` | `ELF64` | **2** (+ `Xperia_5_II`) |
| `touch_module_id_0x83.img` | 169,224 | `279ca2f1…` | `TOUCHSCREEN5` | **1** |
| `tzsecuredata.mdt` | 7,720 | `01dbc207…` | `ELF64` | **1** |
| `tzsuntory.mdt` | 7,720 | `5264b018…` | `ELF64` | **2** (+ `Xperia_5_II`) |
| `tztpm.mdt` | 7,720 | `e4a2c859…` | `ELF64` | **2** (+ `Xperia_5_II`) |
| `tzwidevine.mdt` | 7,720 | `3cd98798…` | `ELF64` | **2** (+ `Xperia_5_II`) |
| `tzwvcpybuf.mdt` | 7,720 | `52d75f5c…` | `ELF64` | **2** (+ `Xperia_5_II`) |

Rows / bytes / distinct md5: **12 / 235,964 / 12** `[F]`; all at
`sony/pdx215/vendor/firmware` `[F]`. The slice is 0.1040 % of the device's
226,929,812-B total `[F]`. `db_type` values are corpus columns, not header
reads `[I]`/`[N]`.

Three sharing tiers coexist `[F]`/`[I]`:

- **Device-unique (7/12):** four `L/R-cs35l41-dsp1-spk-*` speaker
  calibration/protection blobs (13,508 B total, `AUDIOAMP`), `egista.mdt`
  (7,516 B) and `touch_module_id_0x83.img` (169,224 B) `[F]`.
- **Sibling-shared (5/12):** `ipa_uc.mdt` and the four TAs `tzsuntory`,
  `tztpm`, `tzwidevine`, `tzwvcpybuf` — all byte-identical only to
  `Xperia_5_II` (pdx206) `[F]`; #1940 already recorded these five as part of
  the pair's 15/26 identical rows `[S, via prior]`.
- **The rare TA split:** `tzsecuredata.mdt` is device-unique here while the
  sibling has `0f8fdcf2…`, both 7,720 B `[F]`/`[S, via prior]`. #1940 found
  this TA on only three devices fleet-wide and explicitly left the cause of
  the split unresolved `[S, via prior]`/`[U]`.

The four speaker blobs' **filenames** are fleet-common (3 / 3 / 20 / 20 rows
per name) but their md5s are device-unique `[F]` — #1933 already treated their
`dsp1` token as a speaker index, not an ADSP payload `[F, via prior]`.

## 2. Two pdx203 fingerprints inside a pdx215-labelled family `[M, via prior]`/`[F]`/`[S, external]`

`research/laptop/qualcomm-adreno-a650-fleet.md` §4.1 used payload bytes to
identify `touch_module_id_0x83.img` (169,224 B, `279ca2f1…`) as **pdx203 / SM8250
Xperia 1 II** content: the pdx203 vendor tree carries a byte-identical copy,
while the genuine pdx215 (Xperia 1 III, SM8350) ships `touch_module_id_0x28.img`
instead `[M, via prior]`. Both public pdx215 manifests checked here list
**exactly** `touch_module_id_0x28.img` and **no** `0x83` image `[S, external]` —
independent manifest corroboration of the mislabel, without fetching any bytes
`[I]`. `Xperia_1_II/gpu.md` (#1937) made the same finding for `a650_gmu.bin`
`[F, via prior]`.

The same file supplies `egista.mdt`'s split-image chain: both manifests list
`egista.b00`–`.b03` plus `.mdt` (9 files each) while the corpus captured only
the `.mdt` header `[S, external]`/`[I]`. Neither manifest lists `ipa_uc` at all
(0 lines), so that sibling-shared header is corpus-only `[S, external]`/`[I]`.

## 3. TA split-image capture is uneven across the two manifests `[S, external]`/`[I]`

| stem | XperiaLabs `proprietary-files.txt` (116,112 B) | TheMuppets `pdx215-vendor.mk` (117,311 B) | corpus |
|---|---:|---:|---|
| `cs35l41` | 8 (`4 × .bin` + `4 × .wmfw`) | 8 (same) | 4 `.bin` only |
| `egista` | 9 (`.b00`–`.b03` + `.mdt` + others) | 9 | 1 `.mdt` |
| `ipa_uc` | 0 | 0 | 1 `.mdt` |
| `touch_module_id_*` | 1 (`0x28.img`) | 1 (`0x28.img`) | 1 (`0x83.img`) |
| `tzsecuredata` | 9 split files | **0** | 1 `.mdt` |
| `tzsuntory` | 9 split files | **0** | 1 `.mdt` |
| `tztpm` | 9 split files | **0** | 1 `.mdt` |
| `tzwidevine` | 1 (`.mbn`) | 1 (`.mbn`) | 1 `.mdt` |
| `tzwvcpybuf` | 1 (`.mbn`) | 1 (`.mbn`) | 1 `.mdt` |

The device-tree manifest is the richer TA source (27 `tzsecuredata`/`tzsuntory`/
`tztpm` split lines), while the vendor `.mk` lists none of those three and
shows them as `.mbn` for `tzwidevine`/`tzwvcpybuf` `[S, external]`. The corpus
captures one header per stem in every case, so these are header-only slices of
larger images `[I]`. This unevenness mirrors the ADSP/CDSP manifest contrast in
#1933/#1936; I do not adjudicate which manifest is current `[U]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/12** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched; the pdx203 fingerprint is inherited as `[M, via
  prior]` and not re-measured here `[N]`.
- No ELF/MDT header decode, hash-segment read, image container parse,
  signature check, ISA measurement or disassembly `[N]`/`[U]`. `ELF64` on the
  seven `.mdt` rows and `TOUCHSCREEN5` on the touch image are corpus columns
  `[I]`.
- No TA role is assigned to the `tz*` stems; #1940 left that `[OPEN]` and this
  issue does not advance it `[U]`. The speaker-amplifier reading of
  `cs35l41-dsp1` comes from #1933 `[F, via prior]`.
- `device-inventory.csv` lists `Xperia_1_II` twice (`pdx203` SM8250, `pdx215`
  blank `soc`) `[F]`; the pdx215 label is contested by #1934/#1937 and no
  hardware claim is made `[U]`.

## 5. Status

`other` on Xperia_1_II is **present as 12 rows / 235,964 B / 12 md5**: seven
device-unique rows (four speaker amps, one fingerprint header, one touch
image, one rare TA) and five rows shared only with the `Xperia_5_II` sibling.
Two pdx203 fingerprints (`touch_module_id_0x83.img`, and `a650_gmu.bin` from
#1937) sit under pdx215 paths; both public pdx215 manifests instead list the
pdx203-discriminating `0x28` touch image and the a660 GPU set. Deliverable is
the device-level census plus manifest bounds; byte-level and hardware claims
remain `[U]`.
