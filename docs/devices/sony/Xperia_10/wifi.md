# sony Xperia_10 — `wifi` family (13 rows / 218,272 B: 11 CPP camera rows + 2 board-data files)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1905](https://github.com/adineo-cmd/open-device/issues/1905).

Gate −1: extends device work; `research/laptop/wifi-cpp-firmware-family.md`
(family-identity correction, 16 KiB window, 12/12 md5 verification),
`implementations/wifi-cpp-fleet/cpp-version-matrix-analysis.md`,
`research/fleet/wifi-family-spec.md`, `research/fleet/wifi-wpss.md`,
`research/fleet/bdwlan-format.md`, `Xperia_10/bt.md` (#1899),
`Redmi_Note_8/wifi.md` (#1896, the 12-row CPP twin) and
`Redmi_4A/wifi.md` (#1860) are cited and reused, not rebuilt. Gate 0: comment
7257299298 — 5 exact GitHub code-search queries, decision **PARTIAL**; no zero
counts, two public vendor-manifest fetches `[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. The 13 rows are two disjoint components `[F]`/`[I]`

The family totals **13 rows / 218,272 B / 13 md5**, **0.6070 %** of the device's
35,956,348 B slice `[F]`. It splits cleanly by `db_type`, subfamily, filename and
path:

| component | rows | bytes | `db_type` | subfamily | path |
|---|---:|---:|---|---|---|
| `cpp_firmware_v1_*` camera microcode | 11 | 179,968 | `WIFI_GPS_BLUETOOTH` | blank | `sony/kirin/vendor/firmware` |
| `bdwlan.bin` + `bdwlanb1.bin` board data | 2 | 38,304 | `WIFI` | `wpss` | `sony/kirin/vendor/etc/wifi` |

The two components share no filename, md5, path, `db_type` or subfamily; the
family label `wifi` is a corpus bucket, not a claim about either one's function
`[F]`/`[I]`.

## 2. The 11 CPP rows `[F]`/`[S, via prior]`

| file | bytes | md5 |
|---|---:|---|
| `cpp_firmware_v1_1_1.fw` | 16,128 | `4d145d5a13a3956bf33aec94a8e7fe62` |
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

Total verifies as **10 × 16,384 + 16,128 = 179,968 B** `[F]` (Rule 1: this
corrects the earlier 185,920 B figure in this file). All 11 are
`db_type=WIFI_GPS_BLUETOOTH`, `priority=P3`, `interface_documented=n`, blank
`blob_subfamily`, `isa_identified` and `sha256_if_listed` `[F]`.

`research/laptop/wifi-cpp-firmware-family.md` established that these are
**Qualcomm MSM Camera Post-Processing microcode**, loaded by `msm_cpp.c` through
`cpp_load_fw()` as little-endian 32-bit words in a 16 KiB window, with no header
parsed and the version carried in a `u16` `[S, via prior]`. `v1_1_1` at 16,128 B
is a genuine 256-B-short capture with no shared epilogue; `v1_12_1` (16,384 B,
md5 `a59e732f…`) is absent on this device but present on four Xiaomi devices
(`Mi_A3`, `Poco_3S`, `Redmi_4A`, `Redmi_Note_8`) `[F]`. So this device holds the
9-device ladder minus its rarest rung `[F]`/`[S, via prior]`.

All 11 md5s are byte-identical on **9 devices**: this one, `Xperia_10_Plus`,
`Xperia_XA2`, `Xperia_XA2_Plus`, `Xperia_XA2_Ultra`, `Mi_A3`, `Poco_3S`,
`Redmi_4A`, `Redmi_Note_8` `[F]`. That makes this device's 11 rows an **exact
`(filename, md5)` twin** of the 11-row CPP set in each of the four Sony siblings,
and an 11-of-12 subset of `Redmi_Note_8`/`Redmi_4A` (#1896/#1860) `[F]`/`[I]`.
It is a platform-level camera payload set, not a Sony-specific one `[I]`.

## 3. The two board-data files `[F]`/`[S, via prior]`

| file | bytes | md5 | devices with this md5 |
|---|---:|---|---:|
| `bdwlan.bin` | 19,152 | `3e1dc5609b0f7bcdd1e193fbce07a180` | **1** (this device) |
| `bdwlanb1.bin` | 19,152 | `a4e3c7ee1310d3005bd1a6a015102ec0` | **1** (this device) |

Both are `db_type=WIFI`, `blob_subfamily=wpss`, at
`sony/kirin/vendor/etc/wifi` `[F]`. The filename `bdwlan.bin` recurs on 44
devices but its md5 here is unique; `bdwlanb1.bin` also recurs by filename on
`Xperia_10_Plus`, but the md5s differ (`a4e3c7ee…` here vs `43e9d58f…` there)
`[F]` (Rule 1: this corrects the earlier "2 devices with this md5" cell and the
"recurs on only two devices" phrasing — the two devices share the filename,
not the bytes). So the board data is **device-instance-specific**, the
opposite sharing behaviour from the 11 CPP rows `[I]`.

`research/fleet/wifi-wpss.md` established that `wpss` is a directory prefix, not
a format: only 1.4 % of that subfamily's rows are `wpss.*` PIL images and 98.5 %
are `bdwlan*` board data; `research/fleet/bdwlan-format.md` resolved the 19,152-B
WCN3990 body as a flat TLV chain `{u16 LE tag, u16 LE len, payload}` `[S, via
prior]`. Neither structure claim is re-derived here — no payload was read `[N]`,
and the 19,152-B size alone does **not** prove the TLV grammar applies to these
two files `[U]`.

## 4. Complementary vendor manifests `[S, external]`/`[I]`

Two public vendor blob lists were fetched for `kirin`:

- `AndroidBlobs/vendor_sony_kirin` `kirin-vendor.mk` @
  `kirin-user-9-P-GANGES-CAF-190726-0522-1-dev-keys` (243,269 B, 1,938 lines):
  lists exactly the **11** `cpp_firmware_v1_*` names present here (all but
  `v1_12_1`) and **zero** `bdwlan`/`wpss` lines `[S, external]`;
- `TheMuppets/proprietary_vendor_sony` `kirin/kirin-vendor.mk` @ `lineage-19.1`
  (50,002 B, 385 lines): lists the two `bdwlan` files at exactly the corpus
  paths and **zero** `cpp_firmware` lines `[S, external]`.

The two manifests are complementary captures of the same device's `wifi` bucket,
not contradictory ones `[I]`. Together they list all 13 rows here, and no source
lists `v1_12_1` on `kirin` `[S, external]`. The prior-art claim that `cpp_firmware`
is in the camera HAL vendor tree rather than the device tree is consistent with
the first manifest `[S, via prior]`/`[I]`.

## 5. Local payload check and honest negatives `[N]`/`[U]`

- **0/13** rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- No TLV walk, header parse, checksum, ISA or signature was performed on any of
  the 13 payloads `[N]`/`[U]`; the structural claims are credited from prior art
  only `[S, via prior]`.
- The inventory `soc` cell is blank `[F]`; no Wi-Fi silicon, generation or
  on-device hardware claim is made `[U]`/`[N]`.
- No bytes were fetched or committed.

## 6. Status

`wifi` on Xperia_10 is **present as 13 rows / 218,272 B / 13 md5**, but the
family label hides two unrelated components: 11 byte-identical MSM CPP camera
microcode files shared across nine devices, and two device-unique `wpss`
board-data files. Two public vendor manifests capture complementary halves of
the set. No byte-level claim is made.
