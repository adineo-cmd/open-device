# xiaomi Redmi_4A — `wifi` family (12 rows / 196,352 B, actually MSM CPP camera microcode)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1860](https://github.com/adineo-cmd/open-device/issues/1860).

Gate −1: extends the device-stub pattern; `research/laptop/wifi-cpp-firmware-family.md`
(family-identity correction and 12/12 md5 verification),
`implementations/wifi-cpp-fleet/cpp-version-matrix-analysis.md` (consumer source
and version rule), `sharing-clusters.csv` and #1854 (`bt.md`) are cited and
reused, not rebuilt. Gate 0: comment 7253595661, decision **PARTIAL** — 5 exact
GitHub code-search queries; only this repo's own prior work classifies them.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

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

Total **196,352 B** = 11 × 16,384 + 16,128 `[F]`. All 12 are
`db_type=WIFI_GPS_BLUETOOTH`, blank `blob_subfamily`, at
`xiaomi/Mi8917/vendor/firmware` `[F]`. This is the device's entire `wifi`
family, and all 12 md5/byte pairs match the fleet's 12 verified identities
`[F, via prior research]`.

## 2. The family-label correction `[F, via prior research]`

`research/laptop/wifi-cpp-firmware-family.md` established that these files are
**Qualcomm MSM Camera Post-Processing (CPP) microcode**, not WiFi firmware:

- the kernel consumer `drivers/media/platform/msm/camera_v2/pproc/cpp/msm_cpp.c`
  (GPL-2.0-only) loads them through `cpp_load_fw()` `[S, via prior]`;
- the userspace producer is a camera HAL module (`pproc-new/cpp/cpp_hardware.c`)
  `[S, via prior]`;
- `linux-firmware` `WHENCE` has **zero** `cpp_firmware` hits `[M, via prior]`;
- the `brcmfmac` naming collision is coincidental `[S, via prior]`.

The corpus label `wifi` (and `db_type=WIFI_GPS_BLUETOOTH`) is therefore a
**matrix labelling error**, recorded not corrected here (the CSV is outside
this work's write scope) `[I]`. The linked #1854 (`bt.md`) notes that this
device's BT absence is explained by these combined-tag rows `[F, via prior]`.

## 3. Fleet placement and container `[F, via prior research]`

- 11 of the 12 identities appear on **9 devices** (`Mi8917; Mi8937; discovery;
  ginkgo; kirin; laurel_sprout; mermaid; pioneer; voyager`); `v1_12_1` appears
  on only **4** (`Mi8917; Mi8937; ginkgo; laurel_sprout`) `[F, via prior]`.
- All 12 md5s were re-computed from independently fetched payloads (ginkgo,
  lineage-22.2) and matched the matrix **12/12** `[M, via prior]`.
- `cpp_load_fw()` parses **no header**: it streams `fw->size / 4` little-endian
  32-bit words at `MSM_CPP_START_ADDRESS = 0x0`, with no magic, checksum or
  length field `[S, via prior]`. These are placed images in a 16 KiB window,
  not self-describing containers `[I]`.
- `v1_1_1` at 16,128 B is 256 B short and lacks the shared epilogue; it is a
  genuine DB/fetch match, not a truncated copy `[M, via prior]`.
- The version is not ASCII text: it is a little-endian `u16` (`0x1000 | BCD
  minor`) beneath a fixed `MSM_CPP_MSG_ID_TRAILER` record; the apparent `v1.1`
  string is a shared epilogue literal in 11/12 files `[M, via prior]`.

No bytes were read in this issue `[N]`; all structural facts above are credited
from the two cited studies `[I]`.

## 4. Local payload absence and honest negatives `[N]`/`[U]`

- 0/12 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- The label correction is inherited, not re-derived here `[I]`; the CSV's
  `wifi` family and `WIFI_GPS_BLUETOOTH` tag are followed as recorded `[I]`.
- No new ISA, container, endianness or signature claim is made `[U]`.

## 5. Status

`wifi` on Redmi_4A is **present as 12 rows / 196,352 B**, all twelve verified
MSM CPP camera-microcode identities filed under `wifi` by a documented matrix
mislabel. The family correction and 16 KiB window findings are credited from
prior research; an honest 0/12 local-payload negative applies. No bytes were
fetched or committed.
