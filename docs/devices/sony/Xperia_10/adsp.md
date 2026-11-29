# sony Xperia_10 — `adsp` family: verified absent (0 rows)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1897](https://github.com/adineo-cmd/open-device/issues/1897).

Gate −1: extends device work; `docs/devices/sony/Xperia_10/boot.md` (#1898, this
device's 28-row / 5-family slice and the `tz*` filename guard), `tz.md` (#1904),
`research/laptop/qualcomm-adsp-bm2n-fleet.md` and
`qualcomm-adsp-bm2n-container-header.md` (the `bm2n` ADSP fleet),
`research/laptop/qualcomm-adsp-mdt-hash-attestation.md` and
`Redmi_Note_8/adsp.md` (#1888, the `.mdt` false-positive guards) are cited and
reused, not rebuilt. Gate 0: comment 7256024067 — 5 exact GitHub code-search
queries, decision **PARTIAL**; two zero counts, the rest pmOS/wiki/vendor noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`. No payload bytes were read.

## 1. Verdict `[F]`/`[N]`

`adsp` is **absent** from this device's census slice: **0 rows out of 28** `[F]`.
The 28 rows total **35,956,348 B** and partition as `wifi` 13 · `gpu` 9 ·
`other` 4 · `boot` 1 · `tz` 1 `[F]`. No filename contains `adsp`, `dsp`, `bm2n`
or `misound`, and no `adsp.bNN`, `adspr.jsn` or `adsp.mdt` row exists `[F]`.

Six `*.mdt` rows could be misread as ADSP by a substring or `db_type` search;
all belong to other families `[F]`/`[I]`:

- `a508_zap.mdt` (6,684 B, `gpu`) — Adreno shader ZAP;
- `tzhdcp.mdt` (7,208 B, `tz`) — HDCP Trusted Application;
- `tzwvcpybuf.mdt`, `tzwidevine.mdt`, `tzsuntory.mdt`, `tztpm.mdt` (7,208 B each,
  `other`) — the four equal-size TAs documented in `tz.md` (#1904) `[F, via prior]`.

The ADSP naming guard from #1888 therefore extends cleanly: `db_type=ELF64` plus
an `.mdt` extension identifies neither an ADSP image nor any particular family
`[I]`.

## 2. Sibling and fleet contrast `[F]`/`[S, via prior]`/`[I]`

- The device's **five Sony siblings** that do carry `adsp` are `Xperia_10_IV`
  (6 `bm2n` rows), `Xperia_10_V`, `Xperia_1_V`, `Xperia_5_III` and `Xperia_5_V`
  — 108 Sony `adsp` rows in total `[F]`. The four `kirin`-era Sony devices
  (`Xperia_10`, `Xperia_10_Plus`, `Xperia_XA2`, `Xperia_XA2_Plus`,
  `Xperia_XA2_Ultra`) all carry **zero** `adsp` rows `[F]`.
- `Xperia_10_IV`'s six rows are `bm2n06/08/12/13/14/15.bin` at
  `sony/pdx225/vendor/lib/rfsa/adsp`, and all six `(filename, md5)` pairs are
  byte-identical to the corresponding `OnePlus_9 (lemonade)` rows `[F]`; each of
  those six md5s appears on **25-26 devices** fleet-wide `[F]`. The `bm2n` set is
  therefore a **platform-level** ADSP payload, not a device-specific one
  `[S, via prior]`/`[I]`.
- This device's slice reaches Wi-Fi `bdwlan`/CPP, Adreno microcode, boot and five
  TZ-named TAs, but no ADSP-region file `[F]`. The gap is a **coverage artefact**,
  not evidence of absent audio DSP hardware `[I]`; `qualcomm-adsp-bm2n-fleet.md`
  records the fleet as metadata-level with no public container specification
  `[S, via prior]`, so no byte-level claim is available even for devices that do
  carry it `[U]`.

## 3. Local payload check and honest negatives `[N]`/`[U]`

- **0/28** rows have a byte-identical local payload by md5 in `data-fetch/`
  (only `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`. Unlike
  the Redmi_Note_8 and Redmi_Note_7_Pro slices, this device shares no md5 with
  the local corpus at all `[F]`.
- The inventory `soc` cell is blank `[F]`, so no silicon argument is available
  `[U]`; `in_builds_csv=n` `[F]`.
- No container, ELF, hash-table, signature or ISA claim is made for any row
  `[N]`/`[U]`; no claim is made about on-device ADSP presence `[N]`.
- No bytes were fetched or committed.

## 4. Status

`adsp` on Xperia_10 is **verifiably absent** from the 28-row census slice, with
six documented `.mdt` false-positive guards and a contrast against five
`bm2n`-carrying Sony siblings and a 25-26-device platform-level ADSP fleet.
Deliverable is the device-level census-absence verdict; no hardware claim is
made.
