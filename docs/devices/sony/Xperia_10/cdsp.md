# sony Xperia_10 — `cdsp` family: verified absent (0 rows), absent across all 12 Sony devices

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1900](https://github.com/adineo-cmd/open-device/issues/1900).

Gate −1: extends device work; `docs/devices/sony/Xperia_10/boot.md` (#1898),
`adsp.md` (#1897, the six `.mdt` guards), `bt.md` (#1899, tag false positives),
`Redmi_Note_8/cdsp.md` (#1891), `Redmi_Note_7_Pro/cdsp.md` (#1882),
`research/cdsp-fleet/census.md` and `research/fleet/other-gpu-compute.md` (the
`db_type=COMPUTE` label is carried only by `cdsp` rows) are cited and reused, not
rebuilt. Gate 0: comment 7256434884 — 5 exact GitHub code-search queries,
decision **PARTIAL**; two zero counts, the rest defconfig/vendor noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 28** `[F]`.
The 28 rows total **35,956,348 B** and partition as `wifi` 13 · `gpu` 9 ·
`other` 4 · `boot` 1 · `tz` 1 `[F]`. No `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or
`cdspr.jsn` row exists, and no filename contains `cdsp` `[F]`.

The device's `db_type` set is `BOOT` 1 · `WIFI_BLUETOOTH` 8 · `WIFI_GPS_BLUETOOTH`
11 · `ELF64` 6 · `WIFI` 2 — **no `COMPUTE` row**, which is the label the corpus
uses exclusively for `cdsp` payloads (880 of 940 fleet `cdsp` rows)
`[F]`/`[S, via prior]`.

Six `*.mdt` rows could be misread as CDSP by extension or `db_type` search; all
belong to other families `[F]`/`[I]`:

- `a508_zap.mdt` (6,684 B, `gpu`) — Adreno shader ZAP;
- `tzhdcp.mdt` (7,208 B, `tz`) — HDCP Trusted Application;
- `tzwvcpybuf.mdt`, `tzwidevine.mdt`, `tzsuntory.mdt`, `tztpm.mdt` (7,208 B each,
  `other`) — the four equal-size TAs of `tz.md` (#1904) `[F, via prior]`.

## 2. A device-family absence, not a single-device gap `[F]`

This is the strongest form of the negative available in the corpus: **all 12 Sony
devices have exactly 0 `cdsp` rows** `[F]` — `Xperia_10`, `Xperia_10_IV`,
`Xperia_10_Plus`, `Xperia_10_V`, `Xperia_1_II`, `Xperia_1_V`, `Xperia_5_II`,
`Xperia_5_III`, `Xperia_5_V`, `Xperia_XA2`, `Xperia_XA2_Plus`,
`Xperia_XA2_Ultra` `[F]`. Fleet-wide `cdsp` covers **940 rows on 63 devices**
(`COMPUTE` 880 / `UNKNOWN` 60) in the current matrix `[F]`; `research/cdsp-fleet/census.md`
counts 950 instances on 64 devices from its own older CSV snapshot
`[S, via prior]`. The two counts differ by one device and ten rows between
snapshots, but both agree the Sony cohort contributes **nothing** `[F]`/`[S, via prior]`,
so the zero is a vendor-wide extraction/coverage pattern rather than a property of
this 28-row slice `[I]`.

The device's `adsp` count is also 0 (#1897) while five Sony siblings carry
`bm2n` ADSP rows `[F, via prior]`; the `cdsp` zero is the stricter case because
**no** Sony device in the corpus reaches it `[F]`.

## 3. Vendor-manifest negative `[S, external]`

The public vendor blob manifest `TheMuppets/proprietary_vendor_sony`
`kirin/kirin-vendor.mk` @ `lineage-19.1` (50,002 B, 385 lines) lists **zero**
CDSP firmware files `[S, external]`. Its only `cdsp`-matching entries are
userspace libraries — `vendor/lib/libcdsprpc.so` (the CDSP RPC client) and
`vendor/lib/libmmcamera_imglib_faceproc_adspstub.so` (a camera ADSP stub)
`[S, external]`. Its nine `vendor/etc/firmware/` entries are all
`tzsuntory.b00`–`b07` plus `tzsuntory.mdt`, i.e. one Trusted Application split
image, not a DSP payload `[S, external]`. So the corpus absence is **corroborated
by the vendor list**, not merely an extractor artefact of this slice `[I]`.

`research/cdsp-fleet/census.md` documents the canonical 23-file CDSP grammar
across 64 devices `[S, via prior]`; none of it appears on any Sony device `[F]`.

## 4. Local payload check and honest negatives `[N]`/`[U]`

- **0/28** rows have a byte-identical local payload by md5 in `data-fetch/`
  (only `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- The inventory `soc` cell is blank `[F]`, so no silicon argument is available
  `[U]`; `in_builds_csv=n` `[F]`.
- No container, ELF, hash-table, signature or ISA claim is made for any row
  `[N]`/`[U]`; no claim is made about on-device CDSP presence `[N]`.
- No bytes were fetched or committed.

## 5. Status

`cdsp` on Xperia_10 is **verifiably absent** from the 28-row census slice, and
the absence holds for **all 12 Sony devices** in the corpus with a public
vendor-manifest corroboration. Deliverable is the device-level census-absence
verdict; no hardware claim is made.
