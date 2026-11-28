# OnePlus_8 — `gpu` family (3 rows, all payloads verified)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1505](https://github.com/adineo-cmd/open-device/issues/1505).

Gate −1: extends the device-stub pattern; fleet GPU docs written earlier in
this session are cited, not rebuilt. Gate 0: comment 7245787231, decision
**PARTIAL** — 5 exact GitHub code-search queries returned device wikis, GPU
notes and KGSL defconfigs; no source parses these three files.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/tree-vendor/firmware/`.
Stdlib Python 3 with `python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]` / `[I]`

| filename | size (B) | md5 prefix | `db_type` | parsed header |
|---|---:|---|---|---|
| `a650_zap.mdt` | 6,860 | `7c8bf961fcfc…` | ELF64 | ELF32 LE `ET_EXEC`, `e_machine=164` (`EM_QDSP6`) |
| `a650_gmu.bin` | 41,548 | `a2b9504e3d1c…` | AUDIO | non-ELF |
| `a650_sqe.fw` | 31,632 | `353e247b2c4e…` | AUDIO | non-ELF |

3 rows / 3 filenames / 3 md5 / 80,040 B, all at
`oneplus/instantnoodle/vendor/firmware`. All 3 rows match byte-identical local
payloads under `tree-vendor/firmware/` (3/3 md5 + size, 0 unmatched) `[F]`.

**Rule 1 / tag correction** `[I]`: the `ELF64` database tag on `a650_zap.mdt`
is wrong — parsed bytes show `EI_CLASS=1` (ELF32), `e_type=2` (`ET_EXEC`),
`e_machine=164` (gABI `EM_QDSP6`, Qualcomm DSP6), `e_shoff=0` `[F]`. The two
`AUDIO` tags on GPU microcode files are database-bucketing artifacts; the
filenames and vendor/firmware path mark them as GPU (Adreno 650) `[I]`.

## 2. Hex samples `[F]`

First 16 bytes (facts only, ≤16 B):

- `a650_gmu.bin`: `00000000000000000100000000020000`
- `a650_sqe.fw`: `0000000093d06d01631e000101000288`

No format decoder is claimed for these two files; structure is `[U]`.

## 3. Relation to PIL families `[N]`

Despite the `.mdt` suffix, only one file is present: no `a650_zap.bNN`
segments appear in this family or in the 33,917-row corpus `[F]`. The ELF32
header (`e_phnum`, zero `e_shoff`) is consistent with a PIL metadata prefix,
but without segments no slot↔phdr law can be verified here `[N]`/`[U]`.
This is unlike the 12 fully segmented TZ stems in #1508 or the CDSP stem in
#1504 `[I]`.

## 4. Honest negatives `[U]`

- No signature, hash-table or microcode decode is asserted; all such details
  are `[U]`.
- `db_type` values are database tags, not parsed facts `[I]`.
- Absence of `a650_zap.bNN` rows is proven in the corpus, but whether a
  complete unindexed ZAP PIL exists is `[U]`.

## 5. Status

The `gpu` family on OnePlus_8 is **present**: 3 payloads, all locally verified.
The substantive results are the corrected ELF class/ISA of `a650_zap.mdt`
(contradicting its `ELF64` tag) and the hex samples for the two non-ELF GPU
microcode files. Deep decoding remains `[U]`.
