# sony Xperia_5_III (pdx214) — `other` family (22 rows / 1,077,069 B / 21 md5: ten audio amps, two SoC-shared vision/KBC rows, a device-unique touch image and nine TA/fingerprint/IPA headers)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1966](https://github.com/adineo-cmd/open-device/issues/1966).

Gate −1: extends device work; `Xperia_5_II/other.md` (#1957, cs35l41/touch/TA
census), `Xperia_10_V/other.md` (#1930), `Xperia_1_V/other.md` (#1943),
`research/fleet/other-audio.md`, `research/fleet/other-touch.md` and
`Xperia_5_III/adsp.md` (#1960, this device's 43-row identity) are cited and
reused, not rebuilt. Gate 0: comment 7279083398 — 5 exact GitHub code-search
queries, **PARTIAL**: 31 / 2 / 9 / 10 / 6 hits; public device/vendor trees,
kernel DTS/defconfigs and unrelated pages only, no payload decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; four public pdx214 files; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. The 22 rows `[F]`

| filename | bytes | md5 (prefix) | `db_type` | devices with this md5 |
|---|---:|---|---|---:|
| `L-cs35l41-dsp1-spk-cali.bin` | 1,460 | `64eab30f` | `AUDIOAMP` | **1** |
| `L-cs35l41-dsp1-spk-prot.bin` | 5,332 | `c24a02fa` | `AUDIOAMP` | **1** |
| `R-cs35l41-dsp1-spk-cali.bin` | 1,460 | `60fa589e` | `AUDIOAMP` | **1** |
| `R-cs35l41-dsp1-spk-prot.bin` | 5,328 | `4cc1b7c5` | `AUDIOAMP` | **1** |
| `cs40l20.bin` | 1,352 | `193b1709` | `AUDIOAMP` | **1** |
| `cs40l25a_a2h.bin` | 472 | `fbcfd658` | `AUDIOAMP` | **1** |
| `cs40l25a_a2h1.bin` | 472 | `06daef20` | `AUDIOAMP` | **1** |
| `cs40l25a_a2h2.bin` | 472 | **`fbcfd658`** | `AUDIOAMP` | **1** |
| `cs40l25a_a2h3.bin` | 472 | `741748f0` | `AUDIOAMP` | **1** |
| `cs40l25a_cal.bin` | 168 | `86f9f02d` | `AUDIOAMP` | **1** |
| `egista.mdt` | 7,108 | `8300c17c` | `ELF64` | **1** |
| `evass-lt.mdt` | 8,068 | `1a5a853c` | `ELF64` | 13 |
| `evass.mdt` | 8,068 | `a041b661` | `ELF64` | **1** |
| `touch_module_id_0x27.img` | 187,472 | `3b4f2242` | `TOUCHSCREEN5` | **1** |
| `tzsecuredata.mdt` | 7,312 | `84022027` | `ELF64` | **1** |
| `tzsuntory.mdt` | 7,312 | `d48f7b8e` | `ELF64` | **1** |
| `tztpm.mdt` | 7,312 | `40500bd2` | `ELF64` | **1** |
| `unified_ksqs.bin` | 796,357 | `dae8b801` | `FIRMWARE6` | 25 |
| `vpu20_1v.mdt` | 8,068 | `8211804e` | `ELF64` | **1** |
| `vpu20_2v.mdt` | 8,068 | `0656d581` | `ELF64` | **1** |
| `vpu20_4v.mdt` | 8,068 | `42757e75` | `ELF64` | **1** |
| `yupik_ipa_fws.mdt` | 6,868 | `be95ae3d` | `ELF64` | **1** |

Rows / bytes / distinct md5: **22 / 1,077,069 / 21** (0.7823 % of the device's
137,685,863-B slice) `[F]`. All rows sit at `sony/pdx214/vendor/firmware` in
the corpus `[F]`. The duplicate pair `cs40l25a_a2h.bin` / `_a2h2.bin` is
**byte-identical** (472 B, `fbcfd658…`) — one duplicated payload inflated into
two rows `[F]`/`[I]`. Fleet shapes: `unified_ksqs.bin` has 50 rows / 50 devices
/ 5 md5 and five distinct sizes; `evass-lt.mdt` 16/16/4 with sizes 5,404 and
8,068 B; touch `0x27` is 1/1/1 `[F]`. `ELF64`, `AUDIOAMP`, `TOUCHSCREEN5` and
`FIRMWARE6` are corpus columns, not header reads `[I]`/`[N]`.

## 2. Four device comparisons: family-selective sharing `[F]`/`[I]`

| device | shared filenames | md5-identical | nature of overlap |
|---|---:|---:|---|
| `Xperia_10_V` (pdx235) | 2 | **1** | `unified_ksqs.bin` identical; `evass.mdt` differs |
| `Xperia_1_V` (pdx234) | 8 | **0** | cs40l20/cs40l25a, evass, unified_ksqs all differ |
| `Xperia_5_II` (pdx206) | 8 | **0** | four cs35l41, egista and three TAs all differ |

The `unified_ksqs.bin` md5 `dae8b801…` (796,357 B) is shared with 25 devices,
including `Xperia_10_V` (#1930) `[F]`; #1930 documented the other side of this
KBC payload `[S, via prior]`. `evass-lt.mdt`'s `1a5a853c…` is shared with 13
devices, while the plain `evass.mdt` is device-unique `[F]` — two vision
headers with different fleet reach in the same device `[I]`. The cs40l25a and
cs35l41 amplifier rows, fingerprint header, TAs and touch image are all
device-unique builds here `[F]`, in contrast with the 5/11 identical rows
between pdx206/pdx215 (#1957) `[S, via prior]`. This continues the
family-selective sharing law: platform-fleet payloads cross devices while
calibration, touch and TA rows stay per-build `[I]`.

## 3. Four public pdx214 drops: near-complete capture with two exceptions `[S, external]`/`[I]`

| token @ HEAD | BYZYB `.mk` (243,436 B, 2,486 lines) | faust93 `extract.log` (134,329 B, 2,894 lines) | TheMuppets `.mk` (116,851 B, 838 lines) | sonyxperiadev `device.mk` (4,345 B, 93 lines) |
|---|---:|---:|---:|---:|
| `cs35l41` / `cs40l20` / `cs40l25a` | 8 / 1 / 7 | 8 / 1 / 7 | 8 / 1 / 7 | 0 |
| `touch_module_id_0x27.img` | 1 | 1 | 1 | 1 |
| `egista` (`.b00`–`.b07` + `.mdt`) | 9 | 9 | 9 | 0 |
| `evass` | 44 | 44 | 44 | 0 |
| `vpu20` | 67 | 67 | 67 | 0 |
| `yupik` | 23 (acdb) | 23 (acdb) | 7 (split chain) | 0 |
| `unified_ksqs.bin` | 1 | 1 | **0** | 0 |
| `tzsecuredata` / `tzsuntory` / `tztpm` | 9 each | 9 each | **0** | 0 |

The three fuller drops name essentially all 22 corpus rows plus their `.wmfw`,
`.elf` and `.bNN` companions; the short Sony `device.mk` names only the touch
image `[S, external]`. `yupik` is a split-image chain in TheMuppets (`.b00`–
`.b04`, `.elf`, `.mdt`) but 23 audio-calibration `.acdb` lines in the other
two — a name collision between the IPA header and an audio sound-card prefix
`[I]`. `unified_ksqs.bin` sits at `vendor/gpu/kbc/` in the manifests, not
`vendor/firmware/` as the corpus path has it `[F]`/`[S, external]` — a filing
difference, not a byte claim `[I]`. No manifest gives sizes or md5s, so
manifest-file byte identity is `[U]`.

## 4. Honest negatives `[F]`/`[N]`/`[U]`

- **0/22** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- No `.mdt` header split/ELF magic, amplifier calibration container, touch
  image container, VPU/vision container, KBC archive, signature or ISA claim
  `[N]`/`[U]`.
- `soc=Qualcomm SM8350 Snapdragon 888` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer audio/touch/vision hardware
  `[U]`.
- No TA role assigned beyond filename taxonomy; no role for the duplicated
  `cs40l25a` payload `[U]`.

## 5. Status

`other` on Xperia_5_III is **present as 22 rows / 1,077,069 B / 21 md5**: ten
audio amps (including one duplicated 472-B payload), two fleet-shared
vision/KBC rows, a device-unique touch `0x27`, and nine fingerprint/TZ/IPA
headers. Only `unified_ksqs.bin` is byte-identical to `Xperia_10_V`; every
shared filename with `Xperia_1_V`/`Xperia_5_II` differs. Three public drops
capture nearly all rows and one captures only the touch image. Deliverable is
the filing-level census; byte-level, container and hardware claims remain `[U]`.
