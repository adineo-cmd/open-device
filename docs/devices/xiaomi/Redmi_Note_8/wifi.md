# xiaomi Redmi_Note_8 — `wifi` family (12 rows / 196,352 B, MSM CPP camera microcode)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1896](https://github.com/adineo-cmd/open-device/issues/1896).

Gate −1: extends device work; `research/laptop/wifi-cpp-firmware-family.md`
(family-identity correction, 12/12 md5 verification, 16 KiB window),
`implementations/wifi-cpp-fleet/cpp-version-matrix-analysis.md` (kernel consumer
and the `u16` version rule), `docs/devices/xiaomi/Redmi_4A/wifi.md` (#1860, the
identical 12-row set) and `Redmi_Note_8/bt.md` (#1890, the connectivity-tag
substitute) are cited and reused, not rebuilt. Gate 0: comment 7255838155 — 5
exact GitHub code-search queries, decision **PARTIAL**; two zero counts, the
remainder vendor makefiles and this repo's own CPP work.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. The 12 rows `[F]`

| file | bytes | md5 |
|---|---:|---|
| `cpp_firmware_v1_1_1.fw` | **16,128** | `4d145d5a13a3956bf33aec94a8e7fe62` |
| `cpp_firmware_v1_1_6.fw` | 16,384 | `738a83a673dd45fa5852b5cc9519ee94` |
| `cpp_firmware_v1_2_0.fw` | 16,384 | `3f078c3d1658679a762f7d77c99517cd` |
| `cpp_firmware_v1_4_0.fw` | 16,384 | `b6f54efc4675040f7b7e99398905646e` |
| `cpp_firmware_v1_5_0.fw` | 16,384 | `e51087ba19409150103faafaff849627` |
| `cpp_firmware_v1_5_1.fw` | 16,384 | `ed1f2071b61447924f50fe8670cd51be` |
| `cpp_firmware_v1_5_2.fw` | 16,384 | `02e4044179d7dfc069aa9a42db690642` |
| `cpp_firmware_v1_6_0.fw` | 16,384 | `de85a5f8196ec73cffc61382b3e0d5f6` |
| `cpp_firmware_v1_8_0.fw` | 16,384 | `04423a29e78bb01d9be62256a65354a6` |
| `cpp_firmware_v1_10_0.fw` | 16,384 | `8d08bfdf92db5b1df58af9b6adf61eae` |
| `cpp_firmware_v1_12_0.fw` | 16,384 | `ef031a3f24f877242621ba695d8dcbd2` |
| `cpp_firmware_v1_12_1.fw` | 16,384 | `a59e732fcbf71cb5fcc6c54fef0124d6` |

Rows / bytes / distinct md5: **12 / 196,352 / 12** — no duplicate rows, one path
`xiaomi/ginkgo/vendor/firmware` `[F]`. Total verifies as **11 × 16,384 + 16,128
= 196,352 B** `[F]`. All 12 are `db_type=WIFI_GPS_BLUETOOTH` with blank
`blob_subfamily`, `isa_identified`, `sha256_if_listed`, `interface_documented=n`
and `priority=P3` `[F]`. The family is **0.1368 %** of the device's
143,544,144 B slice `[F]`.

## 2. Exact-twin relation to `Redmi_4A` `[F]`

The `(filename, size, md5)` multiset is an **exact twin** of `Redmi_4A`'s
`wifi` family (#1860): 12/12 filenames shared, 12/12 md5s equal, **zero** names
or hashes on either side without a partner `[F]`. Only `db_path` differs
(`xiaomi/ginkgo/...` here vs `xiaomi/Mi8917/...` there) `[F]`. Under the twin
rule this licenses transferring the structural findings of #1860 rather than
re-deriving them `[I]`.

## 3. Fleet placement and the label correction, credited `[S, via prior]`/`[I]`

- 11 of the 12 identities appear on **9 devices**; `v1_12_1` appears on only
  **4** — `Mi_A3 (laurel_sprout)`, `Poco_3S (Mi8937)`, `Redmi_4A (Mi8917)`,
  `Redmi_Note_8 (ginkgo)` `[F]`, matching the split recorded in #1860
  `[S, via prior]`.
- `research/laptop/wifi-cpp-firmware-family.md` established that
  `cpp_firmware_v1_*` is **Qualcomm MSM Camera Post-Processing microcode**, not
  Wi-Fi: the kernel consumer `msm_cpp.c` loads it through `cpp_load_fw()`, the
  producer is a camera HAL module, and `linux-firmware` `WHENCE` has zero
  `cpp_firmware` hits `[S, via prior]`. The corpus's `wifi` family and
  `WIFI_GPS_BLUETOOTH` tag are a **matrix labelling error**, followed as
  recorded and not corrected here (the CSV is outside this work's write scope)
  `[I]`.
- `cpp_load_fw()` parses **no header**: it streams `size / 4` little-endian
  32-bit words at `MSM_CPP_START_ADDRESS = 0x0`, with no magic, checksum or
  length field `[S, via prior]`. These are placed images in a 16 KiB window;
  `v1_1_1` at 16,128 B is 256 B short and lacks the shared epilogue, a genuine
  capture rather than a truncation `[M, via prior]`. The version is a
  little-endian `u16` (`0x1000 | BCD(minor)`), not ASCII text `[M, via prior]`.
- `bt.md` (#1890) already recorded that this device's Bluetooth firmware is
  captured through these combined-tag rows `[F, via prior]`.

No byte-level verification of this device's 12 payloads was performed in this
issue `[N]`; the 12/12 identity match is credited from the two cited studies
`[S, via prior]` and from the corpus columns `[F]`.

## 4. Local payload absence and honest negatives `[N]`/`[U]`

- 0/12 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- No new ISA, container, endianness or signature claim is made `[U]`; the
  inventory `soc` cell is blank `[F]`, so no silicon argument is available `[U]`.
- No claim is made about on-device camera or Wi-Fi hardware presence `[N]`.
- No bytes were fetched or committed.

## 5. Status

`wifi` on Redmi_Note_8 is **present as 12 rows / 196,352 B**, an exact
`(filename, size, md5)` twin of `Redmi_4A`'s set and a member of the 9-device
(11 names) / 4-device (`v1_12_1`) CPP fleet. The rows are MSM camera
post-processing microcode filed under `wifi` by a documented matrix mislabel;
structure is credited from prior research, with an honest 0/12 local-payload
negative.
