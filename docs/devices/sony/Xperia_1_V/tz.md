# sony Xperia_1_V (pdx234) — `tz` family: verified absent (0 rows), three trustlet `.mbn` names appear only in public manifests

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1949](https://github.com/adineo-cmd/open-device/issues/1949).

Gate −1: extends device work; `Xperia_1_II/tz.md` (#1940, one `tzhdcp.mdt`
`tz` row plus five other TZ-named `.mdt` rows under `other`),
`Xperia_1_V/other.md` (#1948, `CAMERA_ICP`/`evass` `.mdt` guards),
`Xperia_1_V/adsp.md` (#1942, this device's 69-row identity),
`Xperia_1_V/modem.md` (#1947) and
`research/fleet/qualcomm-modem-mdt-hash-attestation.md` are cited and reused,
not rebuilt. Gate 0: comment 7275131712 — 4 exact GitHub code-search queries,
**PARTIAL**: 0 / 4 / 0 / 1 hits; public device/vendor manifests only, no TZ
payload or QSEE decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; two public pdx234 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`tz` is **absent** from this device's census slice: **0 rows out of 69** `[F]`.
The 69 rows total **470,583,271 B** and partition as `adsp` 45 · `other` 14 ·
`boot` 5 · `gpu` 4 · `wifi` 1 `[F]`. No filename contains `tz`, `widevine`,
`tpm`, `suntory`, `securedata` or `wvcpybuf` `[F]`.

This is the cleanest TZ absence in the recent Sony batch: both pdx225/pdx235
siblings carry zero `[F]`, and `Xperia_1_II`'s pdx215 partition carries just
one `tzhdcp.mdt` under `tz` plus five TZ-named rows filed under `other`
(#1940) `[S, via prior]`. Fleet-wide the corpus does capture `tz` on 87
devices with 4,264 rows (up to 113 rows on `OnePlus_8_Pro`), so this is a
device/capture-specific gap, not a corpus blind spot `[F]`/`[I]`.

The three non-`tz` `.mdt` rows on this device — `CAMERA_ICP.mdt` (5,484 B),
`a740_zap.mdt` (4,044 B) and `evass.mdt` (5,404 B) — are already guarded in
`other.md` (#1948) and `cdsp.md` (#1945) as camera/audio/GPU headers `[F, via
prior]`. None is TZ-named, so there is no `tz`-family false positive to correct
`[I]`.

## 2. Public manifests name three trustlet `.mbn` files `[S, external]`/`[N]`

Both public pdx234 manifests were searched for eight TZ/TA tokens:

| token | `XperiaLabs/device_sony_pdx234` `proprietary-files.txt` (96,006 B, 2,490 lines) | `pa-sony-sm8550/vendor_sony_pdx234` `pdx234-vendor.mk` (127,613 B, 1,825 lines) |
|---|---:|---:|
| `tz.mbn` | 0 | 0 |
| `tzsecuredata.mbn` | 1 | 1 |
| `tzsuntory.mbn` | 1 | 1 |
| `tztpm.mbn` | 1 | 1 |
| `tzwidevine` / `tzwvcpybuf` | 0 | 0 |
| `tzhalt` / `tzapp` | 0 | 0 |

So the public drops name three trustlet-style `.mbn` images that the corpus
does **not** capture, while the pdx215 device tree (#1940) also lists
`tzwidevine.mbn` and `tzwvcpybuf.mbn` `[S, external]`/`[S, via prior]`. No
manifest provides sizes or md5s, so no payload identity, split-image count or
QSEE/TA role can be assigned `[U]`. No TZ header, ELF, hash-segment or
signature claim is applied: the MDT-hash-attestation prior art has no local
row to operate on `[N]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/69** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer TrustZone hardware or TA
  support `[U]`.
- No claim about why the corpus omits the three manifest-named trustlets
  (extraction gap vs manifest-only inclusion) `[U]`.

## 4. Status

`tz` on Xperia_1_V is **verifiably absent** from the 69-row census slice, with
no TZ-named `.mdt` false positive. Both public pdx234 manifests name three
trustlet `.mbn` files that are not captured, and the corpus capture gap remains
`[U]`. Deliverable is the device-level census-absence verdict; no hardware or
payload claim is made.
