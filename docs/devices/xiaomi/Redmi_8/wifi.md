# xiaomi Redmi_8 — `wifi` family: verified absent (0 rows), boot-only slice

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1869](https://github.com/adineo-cmd/open-device/issues/1869).

Gate −1: extends the device-stub pattern; #1861–#1868 (the boot-only 10-row
doubled slice), `research/laptop/wifi-cpp-firmware-family.md` (MSM CPP family
correction), `implementations/wifi-cpp-fleet/cpp-version-matrix-analysis.md` and
#1860 (Redmi_4A's 12-row `wifi` cpp set) are cited and reused, not rebuilt.
Gate 0: comment 7254040538, decision **PARTIAL** — 5 exact GitHub code-search
queries; one useful public vendor manifest found and read.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, external]` for public source text.

## 1. Verdict `[F]`/`[N]`

`wifi` is **absent** from this device's census slice: **0 rows out of 10**
`[F]`. The entire slice is `boot` 10 (five filenames doubled at
`xiaomi/Mi439/radio`: `boot.img`, `dtbo.img`, `recovery.img`,
`unsparse_super_empty.img`, `vbmeta.img`) `[F]`. A filename scan found **0**
matches for `wifi`, `wlan`, `cpp_firmware`, `brcm`, `qca` or `firmware_` `[F]`;
no `db_type=WIFI_GPS_BLUETOOTH` row and no connectivity substitute of any kind
appear in the slice `[F]`.

## 2. Public-source corroboration, not a census row `[S, external]`

A public vendor manifest, `blazey66/device_xiaomi_mi439`
`proprietary-files-qc-vndr.txt`, lists **12** paths at `vendor/firmware`:
`cpp_firmware_v1_1_1.fw`, `v1_1_6`, `v1_2_0`, `v1_4_0`, `v1_5_0`, `v1_5_1`,
`v1_5_2`, `v1_6_0`, `v1_8_0`, `v1_10_0`, `v1_12_0`, `v1_12_1` `[S, external]`.
This is the same 12-file MSM CPP camera-microcode set that prior research
identified as mis-filed under `wifi` on Redmi_4A (#1860) `[F, via prior]`.
It corroborates that the family exists on this codename **in public vendor
manifests**, but it is not a corpus row: no bytes, md5 or size were fetched for
this device here `[N]`/`[I]`. Any future capture would need to be verified
independently `[U]`.

## 3. Local payload absence and honest negatives `[N]`/`[U]`

- 0/10 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- 0/10 is a **census fact**; no claim is made about on-device WiFi hardware,
  extract depth or the reason for the sparse slice `[N]`/`[I]`. The inventory
  `soc` cell is blank `[F]`, so no silicon argument is available `[U]`.
- No container, ELF, ISA or signature claim is made for any row `[U]`.

## 4. Status

`wifi` on Redmi_8 is **verifiably absent** from the corpus: 0/10 rows in a
boot-only slice with no connectivity substitute. A public Mi439 vendor manifest
lists the 12 `cpp_firmware` paths, corroborating the family's presence on the
codename but adding no captured bytes. Deliverable is the census-absence
verdict; no bytes were fetched or committed.
