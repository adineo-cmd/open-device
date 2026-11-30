# sony Xperia_1_II (pdx215) — `cdsp` family: verified absent (0 rows), one public tree lists userspace support, the other lists nothing

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1936](https://github.com/adineo-cmd/open-device/issues/1936).

Gate −1: extends device work; `Xperia_10_V/cdsp.md` (#1927, the three-`.mdt`
guard set), `Xperia_10_IV/cdsp.md` (#1909, the vendor userspace-only negative),
`Xperia_10/cdsp.md` (#1900, all 12 Sony devices with 0 `cdsp` rows),
`Xperia_1_II/adsp.md` (#1933, this device's 26-row census and manifest
contrast), `research/cdsp-fleet/census.md` (23-file canonical grammar) and
`research/fleet/other-gpu-compute.md` (`COMPUTE` is the corpus's `cdsp`-only
label) are cited and reused, not rebuilt. Gate 0: comment 7272037631 — 4 exact
GitHub code-search queries, **PARTIAL**: 2 / 0 / 0 / 0 hits, public device trees
only; no CDSP firmware payload or decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; two public pdx215 manifests; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 26** `[F]`.
The 26 rows total **226,929,812 B** and partition as `other` 12 · `gpu` 7 ·
`boot` 4 · `wifi` 1 · `modem` 1 · `tz` 1 `[F]`. No filename contains `cdsp`,
and there is no `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or `cdspr.jsn` row `[F]`.
No `COMPUTE` `db_type` exists — the label the corpus uses only for `cdsp`
payloads (880 of 940 fleet `cdsp` rows) `[F]`/`[S, via prior]`. All **12**
Sony devices in the corpus have zero `cdsp` rows `[F]`, so this is a
vendor-wide zero confirmed on a 226.9-MB slice `[I]`.

Twelve corpus `.mdt` rows could be misread as CDSP by extension/type; all are
attributed to other families `[F]`/`[I]`:

| stems | count | family / role |
|---|---:|---|
| `a615_zap`, `a620_zap`, `a650_zap` | 3 | `gpu` Adreno shader ZAPs |
| `egista`, `ipa_uc` | 2 | `other` fingerprint / IPA user-space headers |
| `tzhdcp`, `tzsecuredata`, `tzsuntory`, `tztpm`, `tzwidevine`, `tzwvcpybuf` | 6 | `tz` (1 row) + `other` (5 rows) TAs, documented in #1940 |
| `ipa_fws` | 1 | `modem` IPA firmware header `[S, via prior]` |

This is a superset of the three-file guard set in `Xperia_10_V/cdsp.md` (#1927)
— this device has no `evass.mdt` but carries the six-TA Sony TZ set instead
`[F]`/`[S, via prior]`. The canonical 23-file CDSP grammar documented in
`research/cdsp-fleet/census.md` appears on no Sony device `[S, via prior]`.

## 2. The two public manifests disagree, neither lists firmware `[S, external]`/`[I]`

`XperiaLabs/device_sony_pdx215-clo` `proprietary-files.txt` @ HEAD (116,112 B,
2,867 lines) has **9** `cdsp`-matching lines `[S, external]`:

```
# CDSP
vendor/bin/cdsprpcd
vendor/etc/init/vendor.qti.cdsprpc-service.rc
vendor/lib/libcdsp_default_listener.so
vendor/lib/libcdsprpc.so
vendor/lib/libsysmon_cdsp_skel.so
vendor/lib64/libcdsp_default_listener.so
vendor/lib64/libcdsprpc.so
vendor/lib64/libsysmon_cdsp_skel.so
```

— the same userspace-only shape as the `pdx225` and `pdx235` vendor manifests
(#1909, #1927), with **zero** `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or
`cdspr.jsn` entries `[S, external]`/`[N]`. By contrast,
`TheMuppets/proprietary_vendor_sony_pdx215` `pdx215-vendor.mk` @ HEAD (117,311 B,
841 lines) lists **0** `cdsp` lines at all `[S, external]`. So the two public
manifests disagree on userspace support too, and the corpus matches neither
`[I]`. No kernel config was fetched; a Gate 0 hit would be a config mention,
not a firmware row `[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/26** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc` is blank for the `pdx215` inventory row (a second `pdx203` row is
  labelled SM8250) `[F]`; the codename is contested by #1934/#1940 `[S, via
  prior]`. No CDSP capability claim is made `[U]`.
- No ELF, MDT hash-segment, signature or ISA inspection was performed `[N]`;
  `db_type=ELF64` on the twelve rows is the corpus's own column `[I]`.
- No claim about why neither the corpus nor either manifest reaches CDSP
  firmware `[U]`.

## 4. Status

`cdsp` on Xperia_1_II is **verifiably absent** from the 26-row census slice — a
further confirmation of the all-12-Sony zero, now on a 226.9-MB extract. One
public pdx215 device tree lists nine CDSP userspace lines (the vendor `.mk`
lists none) but neither lists firmware payloads, and twelve `.mdt` rows are
documented as false positives. Deliverable is the device-level census-absence
verdict; no hardware or device-tree claim is made.
