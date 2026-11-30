# sony Xperia_1_II (pdx215) — `adsp` family: verified absent from the census (0 rows), but a public device tree lists all six `bm2n` files

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1933](https://github.com/adineo-cmd/open-device/issues/1933).

Gate −1: extends device work; `Xperia_10/adsp.md` (#1897, the `kirin`-era Sony
zero and its `.mdt` guards), `Xperia_10_IV/adsp.md` (#1906, the six-file
`bm2n` fleet and its container facts), `Xperia_10_V/adsp.md` (#1924, the same
fleet on pdx235), `Xperia_1_II/tz.md` (#1940, this device's 26-row identity and
the `Xperia_5_II` sibling control) and `research/laptop/qualcomm-adsp-bm2n-fleet.md`,
`-container-header.md`, `-variant-matrix.md` are cited and reused, not rebuilt.
Gate 0: comment 7271408825 — 5 exact GitHub code-search queries, **PARTIAL**:
1 / 0 / 2 / 18 / 0 hits, public device/vendor manifests and mainline DTS only;
no format decoder, but one public manifest lists the six `bm2n` files.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; public `proprietary-files.txt` and `pdx215-vendor.mk`;
`python3 -I` stdlib only. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`,
`[S, via prior]`, `[S, external]`. No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`adsp` is **absent** from this device's census slice: **0 rows out of 26** `[F]`.
The 26 rows total **226,929,812 B** and partition as `other` 12 · `gpu` 7 ·
`boot` 4 · `wifi` 1 · `modem` 1 · `tz` 1 `[F]`. No filename contains `adsp`,
`bm2n` or `misound`, and no `adsp.mdt`/`adsp.bNN`/`adspr.jsn` row exists `[F]`.
The `db_type` set (`AUDIO`, `AUDIOAMP`, `AVB`, `BOOT`, `DTB`, `ELF64`, `GPU`,
`TOUCHSCREEN5`, `WIFI_BLUETOOTH`) contains no DSP-region label `[F]`.

Four rows contain the substring `dsp`, and all four are **speaker amplifier
firmware**, not DSP payloads `[F]`/`[I]`:

| filename | bytes | `blob_family` | `db_type` |
|---|---:|---|---|
| `L-cs35l41-dsp1-spk-cali.bin` | 1,544 | `other` | `AUDIOAMP` |
| `L-cs35l41-dsp1-spk-prot.bin` | 5,204 | `other` | `AUDIOAMP` |
| `R-cs35l41-dsp1-spk-cali.bin` | 1,552 | `other` | `AUDIOAMP` |
| `R-cs35l41-dsp1-spk-prot.bin` | 5,208 | `other` | `AUDIOAMP` |

Total 13,508 B `[F]`. They are Cirrus Logic CS35L41 left/right speaker
calibration/protection images at `sony/pdx215/vendor/firmware`; `dsp1` is a
device index in the filename, not a DSP-region payload `[I]`. The same four
names are the device's `other`-family split against its `Xperia_5_II` sibling
(#1940) `[S, via prior]`.

## 2. This is an extraction gap, not a hardware or platform absence `[S, external]`/`[I]`

`XperiaLabs/device_sony_pdx215-clo` `proprietary-files.txt` @ HEAD (116,112 B,
2,867 lines) lists **six** ADSP-region payload entries `[S, external]`:

```
vendor/lib/rfsa/adsp/bm2n06.bin
vendor/lib/rfsa/adsp/bm2n08.bin
vendor/lib/rfsa/adsp/bm2n12.bin
vendor/lib/rfsa/adsp/bm2n13.bin
vendor/lib/rfsa/adsp/bm2n14.bin
vendor/lib/rfsa/adsp/bm2n15.bin
```

— the exact six-file `bm2n06/08/12/13/14/15` set documented as the SM6375/
SM8350 Sony platform fleet (#1906, #1924) `[F]`/`[S, via prior]`. The same file
lists **41** `vendor/lib/rfsa/adsp/` entries in total (aptX codecs,
`libadsp_*_skel.so`, `libVpp*QnnHtp.so`, `libapps_mem_heap.so`), and **48**
`adsp`-matching lines including userspace `adsprpcd`, the RPC service `.rc`
files and `adsp_avs_config.acdb` `[S, external]`.

So the device does ship an ADSP payload set in its public vendor drop, while
the corpus captures none of it `[F]`/`[S, external]`. The verdict is therefore
**structural extraction absence**, not evidence that the device lacks an audio
DSP `[I]`/`[U]`. This is a sharper statement than `Xperia_10`'s census-absence
note (#1897), where no Sony ADSP-bearing manifest was available at all `[S, via
prior]`.

The contrast manifest is not universal: `TheMuppets/proprietary_vendor_sony_pdx215`
`pdx215-vendor.mk` @ HEAD (117,311 B, 841 lines) has **0** `bm2n` and **0**
`rfsa/adsp` lines `[S, external]`. So two public manifests for the same codename
disagree on ADSP content — the device-tree file lists it, the vendor `.mk` does
not — and the corpus matches neither `[F]`/`[I]`.

## 3. Sibling and fleet placement `[F]`/`[S, via prior]`

`Xperia_1_II` has the same **26 rows** as its `Xperia_5_II` (pdx206) sibling,
and both carry **0** `adsp` rows `[F]`. Across Sony, only five devices carry
`adsp` rows: `Xperia_10_IV` (6), `Xperia_10_V` (6), `Xperia_1_V`, `Xperia_5_III`
and `Xperia_5_V` `[F]`. This device is a further Sony instance of the zero,
joining `Xperia_10` (#1897) and `Xperia_10_Plus` (#1915) `[S, via prior]`; it
differs from those two in that a public manifest does list the six-file ADSP
set for its codename `[S, external]`.

Fleet-wide the six `bm2n` md5s each recur on **25–26 devices** and are
platform-common, not device-specific `[S, via prior]`. `container-header.md`
measured the container on 48/48 files: little-endian load base at `0x00`/`0x1c`,
7-hex-char build id at `0x0c`, magic `0xfa0000fa` at `0x14`, segment count at
`0x20`, `(u32 addr, u32 flags)` table at `0x24` and a self-describing terminator
`[M, via prior]`. None of it can be applied here: **no row exists** `[N]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/26** local md5 matches; no `data-fetch/` directory is present in this
  workspace now `[F]`/`[N]`. No bytes were fetched.
- The public manifest gives filenames only — no size, md5 or byte identity for
  those six files, so no identity claim with the fleet set is made `[U]`.
- The two public `pdx215` manifests disagree (6 `bm2n` entries vs 0), and this
  issue does not adjudicate which is current `[U]`.
- `soc` is blank for this `pdx215` row in `device-inventory.csv`, and the model
  also has a second `pdx203` row labelled SM8250 `[F]`; #1934 and `tz.md`
  (#1940) flag the resolved codename as contested by payload-backed prior art
  `[S, via prior]`. No silicon claim is made here `[U]`.
- No container parse, signature check, ISA measurement or disassembly `[N]`/`[U]`.

## 5. Status

`adsp` on Xperia_1_II is **absent from the 26-row census slice (0 rows)**, with
four `cs35l41`-`dsp1` speaker-amplifier rows as documented substring guards.
A public device tree nevertheless lists the six-file `bm2n` ADSP fleet for this
codename, while a second public vendor manifest lists none — so the honest
verdict is an **extraction gap**, not a hardware-absence claim. Deliverable is
the device-level census verdict plus the manifest contrast.
