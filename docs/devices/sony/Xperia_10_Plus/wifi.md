# sony Xperia_10_Plus (mermaid / pdx201) — `wifi` family (13 rows / 218,272 B, the Xperia_10 shape with shared CPP rows and different board data)

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1923](https://github.com/adineo-cmd/open-device/issues/1923).

Gate −1: extends device work; `Xperia_10/wifi.md` (#1905, the same 13-row
shape), `research/laptop/wifi-cpp-firmware-family.md`,
`implementations/wifi-cpp-fleet/cpp-version-matrix-analysis.md` (`v1_12_1`
MATCH class), `research/fleet/wifi-family-spec.md`, `Xperia_10_Plus/bt.md`
(#1917, the 11 CPP tag false positives) and `Xperia_10_Plus/adsp.md` (#1915)
are cited and reused, not rebuilt. Gate 0: comment 7261670810 — 5 exact
GitHub code-search queries, decision **PARTIAL**; one zero count and three
public vendor-manifest fetches `[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. The 13 rows `[F]`

| group | rows | bytes | `db_type` | `db_path` |
|---|---:|---:|---|---|
| `cpp_firmware_v1_*` camera microcode | 11 | 179,968 | `WIFI_GPS_BLUETOOTH` | `sony/mermaid/vendor/firmware` |
| `bdwlan.bin` + `bdwlanb1.bin` board data | 2 | 38,304 | `WIFI` (subfamily `wpss`) | `sony/mermaid/vendor/etc/wifi` |

Rows / bytes / distinct md5: **13 / 218,272 / 13** `[F]`. The total verifies as
179,968 + 38,304 = **218,272** `[F]`. These rows are 44.8 % of the device's 29
rows and 0.6012 % of its 36,307,096-B slice `[F]`.

The 11 CPP versions are `v1_1_1` (16,128 B), `v1_1_6`, `v1_2_0`, `v1_4_0`,
`v1_5_0`, `v1_5_1`, `v1_5_2`, `v1_6_0`, `v1_8_0`, `v1_10_0`, `v1_12_0`
(each 16,384 B) `[F]`. All 11 carry the false `WIFI_GPS_BLUETOOTH` tag — the
camera-firmware tag defect documented in #1905 and the source of this device's
11 false-positive `bt` rows in #1917 `[F]`/`[S, via prior]`/`[I]`.

The two 19,152-B board files are both **device-unique** by md5:
`bdwlan.bin` `8d8b52a0c3c73d177c986d1a5d7fbdd5` and
`bdwlanb1.bin` `43e9d58f88cb4a489b18fe85204c1e29` `[F]`. This is the common
19,152-B `bdwlan*` size documented in `wifi-family-spec.md` `[S, via prior]`.

## 2. Exact sibling shape, different board bytes `[F]`/`[S, via prior]`

`Xperia_10/wifi.md` (#1905) documented an identical 13-row shape on the kirin
sibling: the same 11 CPP versions and the same two 19,152-B board filenames
`[S, via prior]`. Verified here `[F]`:

- **11/11 CPP md5s are byte-identical** to `Xperia_10` — each is a nine-device
  payload shared with `Mi_A3`, `Poco_3S`, `Redmi_4A`, `Redmi_Note_8` and the
  four other a5xx Xperias (`Xperia_10`, `XA2`, `XA2_Plus`, `XA2_Ultra`) `[F]`.
  This is the 9-device CPP cohort documented in #1905 `[S, via prior]`.
- **0/2 board md5s match**: `Xperia_10` has `3e1dc560…` / `a4e3c7ee…`, while
  this device has `8d8b52a0…` / `43e9d58f…` `[F]`. Both board md5s are
  corpus-unique and the two devices share only the filenames and sizes, not the
  bytes `[I]`. Rule 1: the earlier `Xperia_10/wifi.md` (#1905) cell claiming
  `bdwlanb1.bin` was byte-shared with this device, and its 185,920 B CPP subtotal,
  are corrected in place in that file as part of this issue.

So the sibling pair shares the a5xx camera firmware set exactly but carries
distinct per-device board calibration `[I]` — the same family-granularity
pattern seen in GPU (#1919, fully shared) and boot (#1907/#1898, never shared).

## 3. Complementary vendor manifests `[S, external]`/`[I]`

Three public vendor manifests were fetched `[S, external]`:

| repo | ref | bytes | `cpp_firmware` | `bdwlan` | `regdb` |
|---|---|---:|---:|---:|---:|
| `AndroidBlobs/vendor_sony_mermaid` | 9-P-GANGES-CAF tag | 248,644 | **11** (all corpus versions) | 0 | 0 |
| `TheMuppets/proprietary_vendor_sony_mermaid` | `lineage-24.0` | 30,161 | 0 | **2** (both corpus files) | 0 |
| `lineageos-on-pdx201/proprietary_vendor_sony_pdx201` | `lineage-21` | 177,072 | 1 (`v1_12_1` — the corpus's absent version) | 1 (`bdwlan.bin`) | 1 (`regdb.bin`) |

The first two manifests are complementary and jointly document all **13**
corpus rows `[S, external]`/`[I]`. The third lists `cpp_firmware_v1_12_1.fw`,
the one version absent from both corpus slices; `wifi-cpp-firmware-family.md`
classifies that version as MATCH (md5 `a59e732f…`, 16,384 B, 4 devices)
`[S, via prior]`. It also lists `regdb.bin`, which this device's corpus slice
does **not** contain (unlike `Xperia_10_V`/`Xperia_10_IV`, #1905/#1914) `[F]`/`[I]`.
So the corpus `wifi` family is not a truncated single manifest but a union of
different capture vintages `[I]`. No contradictory claim is made.

## 4. Local payload check and honest negatives `[F]`/`[N]`/`[U]`

- **0/13** rows have byte-identical local payloads in `data-fetch/`; no
  mermaid/pdx201 tree is local `[F]`.
- No CPP camera-firmware parse, `bdwlan` container/IE-tag decode, signature
  check or ISA measurement was performed `[N]`/`[U]`; the CPP family analysis
  and `bdwlan-format.md` are credited from prior work, not re-derived
  `[S, via prior]`.
- `soc=Qualcomm SDM636 Snapdragon 636` (`soc_source=builds.csv`) `[F]` is not
  used to infer camera or Wi-Fi hardware capability `[U]`.
- No bytes were fetched or committed.

## 5. Status

`wifi` on Xperia_10_Plus is **present as 13 rows / 218,272 B / 13 md5**, the
same shape as `Xperia_10` but with all 11 nine-device CPP rows shared and both
board-data files distinct. Three complementary public vendor manifests cover
all 13 corpus rows plus the absent `v1_12_1` version. Deliverable is the
filing-level census; all container, role and hardware claims remain `[U]`.
