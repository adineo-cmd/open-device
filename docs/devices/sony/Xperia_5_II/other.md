# sony Xperia_5_II (pdx206) — `other` family (12 rows / 254,088 B / 12 md5: four device-unique `cs35l41` speaker amps, a device-unique touch `0x94`, a fingerprint header and six TZ-named rows)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1957](https://github.com/adineo-cmd/open-device/issues/1957).

Gate −1: extends device work; `Xperia_1_II/other.md` (#1939, the same 12-row
slice with touch `0x83`), `Xperia_1_II/tz.md` (#1940, five-TA sibling identity),
`research/fleet/other-audio.md`, `research/fleet/other-touch.md`,
`Xperia_10_V/other.md` (#1930) and `Xperia_5_II/adsp.md` (#1951, this device's
26-row identity) are cited and reused, not rebuilt. Gate 0: comment 7277231317
— 5 exact GitHub code-search queries, **PARTIAL**: 12 / 31 / 56 / 11 / 12 hits;
public device/vendor trees, kernel DTS/defconfigs and linux-firmware lists
only, no payload decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; three public pdx206 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 12 rows `[F]`

| filename | bytes | md5 (prefix) | `db_type` | devices with this md5 |
|---|---:|---|---|---:|
| `L-cs35l41-dsp1-spk-cali.bin` | 1,536 | `b672f08e` | `AUDIOAMP` | **1** |
| `L-cs35l41-dsp1-spk-prot.bin` | 5,160 | `f46d36b4` | `AUDIOAMP` | **1** |
| `R-cs35l41-dsp1-spk-cali.bin` | 1,544 | `d8fe2686` | `AUDIOAMP` | **1** |
| `R-cs35l41-dsp1-spk-prot.bin` | 5,160 | `a26c5a85` | `AUDIOAMP` | **1** |
| `egista.mdt` | 7,516 | `597bc581` | `ELF64` | **1** |
| `ipa_uc.mdt` | 7,116 | `2c6cb199` | `ELF64` | 2 |
| `touch_module_id_0x94.img` | 187,456 | `3677b3f6` | `TOUCHSCREEN5` | **1** |
| `tzsecuredata.mdt` | 7,720 | `0f8fdcf2` | `ELF64` | **1** |
| `tzsuntory.mdt` | 7,720 | `5264b018` | `ELF64` | 2 |
| `tztpm.mdt` | 7,720 | `e4a2c859` | `ELF64` | 2 |
| `tzwidevine.mdt` | 7,720 | `3cd98798` | `ELF64` | 2 |
| `tzwvcpybuf.mdt` | 7,720 | `52d75f5c` | `ELF64` | 2 |

Rows / bytes / distinct md5: **12 / 254,088 / 12** (0.1120 % of the device's
226,947,936-B slice) `[F]`. All twelve sit at `sony/pdx206/vendor/firmware` `[F]`.
Seven rows have device-unique md5s (four `cs35l41`, `egista`, `touch 0x94`,
`tzsecuredata`); five are shared only with the pdx215-labelled sibling
(`ipa_uc` and four TAs) `[F]`. Fleet-wide: `egista.mdt` has 3 rows / 3 devices /
3 md5, `tzsecuredata.mdt` 3/3/3, `touch_module_id_0x94.img` **1/1/1**, and
`cs35l41` `cali` names span 61 rows / 29 devices / 55 md5 `[F]`. The corpus
md5 prefixes give no byte-level information beyond identity `[I]`.

## 2. Sibling identity against pdx215-labelled `Xperia_1_II` `[F]`/`[S, via prior]`

`Xperia_1_II/other.md` (#1939) established this comparison from the other
side; I recomputed it independently `[F]`:

- **11/12 filenames** shared; only `touch_module_id_0x94.img` (187,456 B,
  `3677b3f6…`) vs `touch_module_id_0x83.img` (169,224 B, `279ca2f1…`) differs
  `[F]`.
- **5/11 shared filenames** are byte-identical: `ipa_uc.mdt` and the TAs
  `tzsuntory`, `tztpm`, `tzwidevine`, `tzwvcpybuf` `[F]`.
- **6 shared filenames differ**: four `cs35l41` rows, `egista.mdt` and
  `tzsecuredata.mdt` `[F]`. All four `cs35l41` rows also differ in size (by
  8 / 44 / 8 / 48 B), so the six differing md5s are not just filename/bytes
  collisions `[F]`/`[I]`.

#1940 established five TAs byte-identical and only `tzsecuredata` split across
the same 26-row pair `[S, via prior]`; the present `other` slice adds the
`ipa_uc` header to the conserved set and documents the deeper speaker/touch
split `[F]`/`[I]`. #1939 also noted that the `0x83` image is pdx203 content
under a pdx215 path `[M, via prior]`; the `0x94` name here matches the pdx206
manifests `[S, external]` and no payload-backed claim is made about it `[U]`.

## 3. Three public manifests show complementary TA capture `[S, external]`/`[I]`

| token @ HEAD | XperiaLabs `proprietary-files.txt` (31,306 B, 700 lines) | TheMuppets `pdx206-vendor.mk` (99,768 B, 689 lines) | `danhancach/vendor_sony_pdx206` `pdx206-vendor.mk` (314,307 B, 2,285 lines) |
|---|---:|---:|---:|
| `cs35l41` (4 `.bin` + `.wmfw`) | 6 | 6 | 6 |
| `touch_module_id_0x94.img` | 1 | 1 | 1 |
| `egista` | 9 (`.b00`–`.b07` + `.mdt`) | 9 | 9 |
| `ipa_uc` | 0 | 0 | 4 (`.b00`–`.b02` + `.mdt`) |
| `tzsecuredata` | 9 | 9 | 9 |
| `tzsuntory`/`tztpm`/`tzwidevine`/`tzwvcpybuf` | 0 | 0 | 9 each |

All three manifests name the speaker amps, touch image and `egista` chain;
only the third-party `.mk` names `ipa_uc` and the other four TA chains, while
the two short manifests name only `tzsecuredata` `[S, external]`. The two
complementary manifests jointly document all six TA rows `[I]`; no drop alone
does `[F]`. Corpus captures one `.mdt` header per TA/fingerprint stem, not the
`.bNN` segments `[F]`/`[I]`; manifest sizes/md5s are absent, so byte identity
is `[U]`. This complements #1939's pdx215 manifest split `[S, via prior]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/12** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- No `.mdt` header split/ELF magic, audio-amp calibration container, touch
  image container, signature or ISA claim is made `[N]`/`[U]`. `ELF64`,
  `AUDIOAMP` and `TOUCHSCREEN5` are corpus columns `[I]`.
- `soc=Qualcomm SM8250 Snapdragon 865` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer audio/touch hardware `[U]`.
- No TA role assigned beyond the filename taxonomy `[U]`.

## 5. Status

`other` on Xperia_5_II is **present as 12 rows / 254,088 B / 12 md5**: four
device-unique speaker amps, a device-unique 187,456-B touch image `0x94`, a
fingerprint header and six TZ-named rows (five shared with the pdx215-labelled
sibling, `tzsecuredata` split). Eleven of twelve filenames match that sibling,
but only five byte-identical triples; three public pdx206 manifests provide
complementary split-image coverage. Deliverable is the filing-level census;
byte-level, container and hardware claims remain `[U]`.
