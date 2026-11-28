# OnePlus_8 — `cdsp` family (12 rows, 13-phdr PIL stem)

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#1504](https://github.com/adineo-cmd/open-device/issues/1504).

Gate −1: extends the device-stub pattern; `research/fleet/other-misc.md`,
`research/fleet/wifi-wpss.md` and the `implementations/tz-fleet-pil/` probe
from #1508 are reused, not rebuilt. Gate 0: comment 7245639162, decision
**PARTIAL** — 6 exact GitHub code-search queries. `qcom,qcs404-cdsp-pil.yaml`
is credited prior art for the PIL load mechanism; device firmware maps and
wiki pages are manifests, not structural analyses.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` plus local
payloads under `data-fetch/second-device/instantnoodle/modem-fat-lfn/`.
Stdlib Python 3 with `python3 -I`. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Census `[F]`

| property | value |
|---|---|
| rows | 12 |
| distinct filenames / md5 | 12 / 12 |
| total bytes | 4,137,481 |
| `db_type=COMPUTE` | 11 |
| `db_type=UNKNOWN` | 1 (`cdspr.jsn`) |

Rows: `cdsp.mdt` (7,660 B), `cdsp.b00` (468), `b01` (7,192), `b02` (235,420),
`b03` (105,980), `b04` (1,076), `b05` (2,803,308), `b06` (83,426), `b08`
(830,592), `b09` (2,800), `b11` (59,156), and `cdspr.jsn` (403) `[F]`.

**All 12 rows have byte-identical local payloads** (md5 + size matched),
12/12, 0 unmatched `[F]`.

## 2. ELF and ISA proof `[F]`

`cdsp.mdt` is little-endian ELF32, `ET_EXEC` (`e_type=2`), `e_machine=164` — the gABI's
`EM_QDSP6` (Qualcomm DSP6 / Hexagon) `[F]`. `e_phoff=52`, `e_phentsize=32`,
`e_phnum=13`, `e_shoff=0` `[F]`. `cdsp.b00` (468 B) begins with ELF magic and
is the exact prefix of `cdsp.mdt`, matching `ph0.p_filesz` `[F]`.

## 3. Segment gaps explained `[F]`

The 13 program headers split as follows:

| phdr indexes | `p_filesz` | segment files |
|---|---|---|
| 0 | 468 | `b00` (header) |
| 1 | 7,192 | `b01` (hash, flags `0x0220000`) |
| 2–6, 8–9, 11 | nonzero | `b02`–`b06`, `b08`, `b09`, `b11` |
| 7, 10, 12 | **0** (`p_memsz` 155,648 / 974,848 / 1,822,720) | none |

The missing `b07`, `b10` and `b12` files are therefore **not** a dump gap: the
corresponding phdrs are BSS-only (`p_filesz=0`, `p_type=PT_LOAD`) and have no
bytes to ship `[F]`. This reproduces the family-level law already documented
in `qualcomm-adsp-mdt-hash-attestation.md` on a CDSP stem.

## 4. SHA-384 slots `[F]`

The SHA-384 digest table begins at `0x27c` in `cdsp.mdt` (located by the
`b00` digest) and has 13 slots of 48 bytes. Verified:

- slot 0 hashes `b00`; slots 2–6, 8–9, 11 hash their same-index `bNN` files
  (10 matches) `[F]`;
- slot 1 (the hash segment) is all-zero `[F]`;
- slots 7, 10 and 12 are all-zero exactly where `p_filesz=0` `[F]`.

No digest mismatch exists. This is the 1:1 slot↔phdr rule, now confirmed on
a QDSP6 CDSP stem in addition to the 12 ARM/AArch64 TZ stems from #1508.

## 5. `cdspr.jsn` `[F]`

The lone non-PIL row is a 403-byte UTF-8 JSON service-registry manifest:
`sr_version` 1.1.1, `sr_domain` `{soc: msm, domain: cdsp, subdomain:
root_pd, qmi_instance_id: 76}`, and one `sr_service` provider `tms` /
`servreg` `[F]`. It declares a QMI service, not a firmware container.

## 6. Honest negatives `[U]`

- The 11 `COMPUTE` `db_type` tags are database classifications; the ELF/ISA
  facts above are from parsed headers `[I]`/`[F]`.
- Signature validity and key material are `[U]`; no verification attempted.
- Hash-header word semantics outside the digest table are `[U]`.
- No proprietary bytes are committed; the #1508 probe was used read-only.

## 7. Status

`cdsp` on OnePlus_8 is **present**: one QDSP6 PIL stem with 13 phdrs and 10
shipped segments, all SHA-384 slots accounted for, plus one service-registry
JSON manifest. The three missing `bNN` files are explained by zero-filesz
phdrs — an honest structural result, not a coverage gap.
