# sony Xperia_10_IV (pdx225) — `cdsp` family: verified absent (0 rows), vendor drop ships only userspace support

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1909](https://github.com/adineo-cmd/open-device/issues/1909).

Gate −1: extends device work; `Xperia_10/cdsp.md` (#1900, all 12 Sony devices
have 0 cdsp rows), `Xperia_10_IV/adsp.md` (#1906), `boot.md` (#1907), `bt.md`
(#1908), `research/cdsp-fleet/census.md` (23-file canonical grammar) and
`research/fleet/other-gpu-compute.md` (`COMPUTE` is the corpus's `cdsp`-only
label) are cited and reused, not rebuilt. Gate 0: comment 7258804765 — 5 exact
GitHub code-search queries, decision **PARTIAL**; two zero counts plus a public
vendor-manifest fetch `[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 23** `[F]`.
The 23 rows total **135,973,079 B** and partition as `other` 7 · `adsp` 6 ·
`boot` 3 · `wifi` 3 · `gpu` 3 · `modem` 1 `[F]`. No filename contains `cdsp`,
and there is no `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or `cdspr.jsn` row `[F]`.

The device's `db_type` set is `BOOT` 1 · `DTB` 1 · `AVB` 1 · `WIFI_BLUETOOTH` 1 ·
`WIFI` 2 · `ELF64` 3 · `UNKNOWN` 4 · `CODEC` 1 · `GPU` 1 · `TOUCHSCREEN5` 1 ·
`MODEM` 6 · `FIRMWARE6` 1 — **no `COMPUTE` row**, the label the corpus uses
only for `cdsp` payloads (880 of 940 fleet `cdsp` rows) `[F]`/`[S, via prior]`.

Three corpus `.mdt` rows could be misread as CDSP by extension or `db_type`
search; all belong to other families `[F]`/`[I]`:

- `evass.mdt` (8,068 B, `other`);
- `ipa_fws.mdt` (6,868 B, `modem`) — an IPA firmware header, not a CDSP image
  `[S, via prior]`;
- `a615_zap.mdt` (6,708 B, `gpu`) — an Adreno shader ZAP.

The vendor manifest lists **11** `.mdt` entries (including `tzsuntory`, `tztpm`,
`a615_zap`, `a660_zap`, `evass`, `ipa_fws`), none CDSP `[S, external]`/`[I]`.

## 2. A second Sony instance of a vendor-wide zero `[F]`/`[S, via prior]`

#1900 established that **all 12 Sony devices** have 0 `cdsp` rows while the
fleet has 940 rows on 63 devices `[S, via prior]`. This device independently
confirms it on a deeper 23-row slice with a populated `soc` cell
(`Qualcomm SM6375 Snapdragon 695`, `soc_source=builds.csv`) `[F]`. So the Sony
zero is not an artefact of the shallower `kirin` extract; it persists on the
6 nm SM6375 generation with 135 MB of captured rows `[I]`.

The device does carry six `bm2n` ADSP rows (#1906) that are byte-identical to a
25–26-device fleet `[F, via prior]`: the DSP-region capture is rich, yet no
CDSP image appears. `research/cdsp-fleet/census.md` documents the canonical
23-file grammar on 64 devices `[S, via prior]`; none of it appears on any Sony
device `[F]`.

## 3. Vendor-manifest negative `[S, external]`/`[I]`

`XperiaLabs/vendor_sony_pdx225` `pdx225-vendor.mk` @ `main` (270,175 B, 2,027
lines) has **8** `cdsp`-matching lines, all userspace support software `[S,
external]`:

- `vendor/bin/cdsprpcd` (the CDSP RPC daemon) and
  `vendor/etc/init/vendor.qti.cdsprpc-service.rc`;
- `libcdsp_default_listener.so` and `libcdsprpc.so` at 32 and 64 bit;
- `libsysmon_cdsp_skel.so` at 32 and 64 bit.

It has **zero** `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or `cdspr.jsn` entries,
despite 166 `vendor/firmware/` entries, 10 `.mbn` and 11 `.mdt` files `[S,
external]`. So the public vendor drop ships the CDSP userspace stack but no
CDSP firmware payload `[I]`. This is the same shape seen for `kirin` in #1900
(only `libcdsprpc.so` and a camera `adspstub`) and for `modem` in #1902 `[S,
via prior]`.

No device-tree claim is made: mainline DTS files for `pdx225` contain a `cdsp`
node label in search results `[F, from Gate 0 counts]`, but no kernel source
was fetched or read here, and a DT node does not establish a captured payload
`[U]`.

## 4. Local payload check and honest negatives `[N]`/`[U]`

- **0/23** rows have a byte-identical local payload by md5 in `data-fetch/`
  for any CDSP row — the family itself has 0 rows; 11/23 rows overall have
  local matches (#1908), none CDSP `[F]`.
- The inventory `soc` cell is populated `[F]`; no silicon-level claim about
  CDSP capability is derived from it `[U]`.
- No ELF, MDT hash-segment, signature or ISA inspection was performed `[N]`;
  `db_type=ELF64` on three corpus rows is the corpus's own column `[I]`.
- No bytes were fetched or committed.

## 5. Status

`cdsp` on Xperia_10_IV is **verifiably absent** from the 23-row census slice,
the second Sony device (after #1900) to confirm the vendor-wide zero on a
deeper extract. A public vendor manifest carries only CDSP userspace support,
with no CDSP firmware payload, and three `.mdt` false-positive guards are
documented. Deliverable is the device-level census-absence verdict; no
hardware or device-tree claim is made.
