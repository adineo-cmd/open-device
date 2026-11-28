# OnePlus_8 — `boot` family (10 rows, 5 payloads verified, 5 negatives)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1502](https://github.com/adineo-cmd/open-device/issues/1502).

Gate −1: extends the device-stub pattern; the Xperia_5_II `boot` work and the
OnePlus_8 `tz` work (#1508) are cited for the ELF parsing method, not rebuilt.
Gate 0: comment 7245916553, decision **PARTIAL** — 5 exact GitHub code-search
queries returned flashing wikis, BoardConfig.mk files and device trees; no
source parses this device's 10-row `boot` census.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/`. Stdlib Python 3 with
`python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| filename | size (B) | md5 prefix | `db_type` | local? |
|---|---:|---|---|---|
| `abl.img` | 225,280 | `1b95f8541322…` | UEFIBOOT | **no** |
| `xbl.img` | 3,985,408 | `58529e4db29e…` | UEFIBOOT | yes |
| `aop.img` | 204,800 | `068b0587d549…` | UNKNOWN | yes |
| `boot.img` | 100,663,296 | `09b68a0fa002…` | BOOT | **no** |
| `recovery.img` | 100,663,296 | `d6de6a70ff9e…` | BOOT | **no** |
| `qupfw.img` | 57,344 | `d00ad25025d2…` | ELF64 | yes |
| `xbl_config.img` | 94,208 | `f251c2e344c0…` | ELF64 | yes |
| `xbl_cfg.elf` | 65,724 | `81ec14a130f0…` | ELF64 | yes (FAT-resident) |
| `dtbo.img` | 25,165,824 | `c410519a0771…` | DTB | **no** |
| `vbmeta.img` | 8,192 | `ec2811a9bb8f…` | AVB | **no** |

10 rows / 10 filenames / 10 md5 / 231,133,372 B. 5 rows have byte-identical
local payloads (5/10); the other 5 have no local payload `[F]`/`[N]`.

## 2. Parsed ELF identities `[F]`

| file | class | `e_type` | `e_machine` | `e_shoff` |
|---|---|---:|---:|---:|
| `xbl.img` | ELF64 | 2 (`ET_EXEC`) | 183 (`EM_AARCH64`) | 0 |
| `aop.img` | ELF32 | 2 | 40 (`EM_ARM`) | 0 |
| `qupfw.img` | ELF32 | 2 | 164 (`EM_QDSP6`) | 0 |
| `xbl_config.img` | **ELF64** | 2 | **40 (`EM_ARM`)** | 0 |
| `xbl_cfg.elf` | ELF32 | 2 | 40 (`EM_ARM`) | 0 |

`qupfw.img` carries `db_type=ELF64` but is actually ELF32/QDSP6 — another
instance of the false `ELF64` tag seen on `a650_zap.mdt` (#1505) and
`ipa_fws.mdt` (#1506) `[F]`/`[I]`. `xbl_config.img` is a genuine ELF64 file
but reports `e_machine=40` (ARM), an unusual 64-bit/32-bit-ISA combination
reported as measured, not explained `[F]`/`[U]`. `xbl_cfg.elf` is FAT-resident
under `modem-fat-lfn/` (long name `image_sdx55m_xbl_cfg.elf`, 8.3 short name
`PCAFUI~2_X5LAEE~2_Q5WDG7~2.ELF`) despite its `modem/image` db_path `[F]`.

## 3. Honest negatives `[N]` / `[U]`

The 5 rows with no local payload are `abl.img`, `boot.img`, `recovery.img`,
`dtbo.img` and `vbmeta.img` (231,020,288 B combined) `[F]`. No container,
hash or signature claim is made for them; their sizes are database values, not
measured bytes `[I]`/`[U]`.

## 4. Status

The `boot` family on OnePlus_8 is **present in the corpus** (10 rows) with
5/10 byte-identical local payloads. The substantive results are the parsed
ELF identities (including two more false `ELF64` tags and the ELF64/`EM_ARM`
oddity) and the clean separation of five honest negatives. Deep decoding and
signature verification remain `[U]`.
