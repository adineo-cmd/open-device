# sony Xperia_10_V (pdx235) — `cdsp` family: verified absent (0 rows), vendor drop ships only userspace support

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1927](https://github.com/adineo-cmd/open-device/issues/1927).

Gate −1: extends device work; `docs/devices/sony/Xperia_10/cdsp.md` (#1900,
all 12 Sony devices have 0 cdsp rows), `Xperia_10_IV/cdsp.md` (#1909, same
twin-shape vendor userspace-only negative), `Xperia_10_Plus/cdsp.md` (#1918),
`research/cdsp-fleet/census.md` (23-file canonical grammar) and
`research/fleet/other-gpu-compute.md` (`COMPUTE` is the corpus's `cdsp`-only
label) are cited and reused, not rebuilt. Gate 0: comment 7269679651 — 4 exact
GitHub code-search queries, **PARTIAL**: 6 / 1 / 0 / 1596 hits, all manifests,
kernel defconfig, hybris mount list or unrelated `.mdt` manifests; no CDSP
firmware payload decoder or source for this device.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; public `pdx235-vendor.mk`; `python3 -I` stdlib only.
Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`.
No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 20**
`[F]`. The 20 rows total **135,826,337 B** and partition as `adsp` 6 · `other`
5 · `boot` 3 · `gpu` 3 · `wifi` 2 · `modem` 1 `[F]`. No filename contains
`cdsp` or `dsp`, and there is no `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or
`cdspr.jsn` row `[F]`.

The `db_type` set has **no `COMPUTE` row** — the label the corpus uses only
for `cdsp` payloads (880 of 940 fleet `cdsp` rows) `[F]`/`[S, via prior]`.
Three corpus `.mdt` rows could be misread as CDSP by extension or `db_type`;
all belong to other families `[F]`/`[I]`:

| filename | bytes | family | role |
|---|---:|---|---|
| `evass.mdt` | 8,068 | `other` | EVA/audio header |
| `ipa_fws.mdt` | 6,868 | `modem` | IPA firmware header `[S, via prior]` |
| `a615_zap.mdt` | 6,708 | `gpu` | Adreno shader ZAP |

This is the same three-file guard set as `Xperia_10_IV/cdsp.md` §1 `[S, via
prior]`, now on the pdx235 twin. The canonical 23-file CDSP grammar documented
in `research/cdsp-fleet/census.md` appears on no Sony device `[S, via prior]`.

## 2. Vendor-manifest negative `[S, external]`/`[I]`

`blackshibe/android_vendor_sony_pdx235` `pdx235-vendor.mk` @ HEAD (122,629 B)
has **5** `cdsp`-matching lines, all userspace support software `[S, external]`:

- `vendor/etc/init/vendor.qti.cdsprpc-service.rc`;
- `libcdsp_default_listener`, `libcdsprpc`, `libsysmon_cdsp_skel`;
- `vendor/bin/cdsprpcd` (the CDSP RPC daemon).

It lists **zero** `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or `cdspr.jsn` entries
`[S, external]`. A `blackshibe/kernel_sony_sm6375` `pdx235_defconfig` hit in
Gate 0 is a kernel config mention, not a captured payload; no kernel source was
fetched or read here, and a DT/config node does not establish a firmware row
`[U]`/`[N]`. The manifest corroborates the corpus absence: the vendor drop has
CDSP userspace support but no CDSP firmware payload `[I]`, the same shape as
`Xperia_10_IV` (#1909), `Xperia_10_Plus` (#1918) and `kirin` (#1900)
`[S, via prior]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/20** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present in this workspace
  now `[F]`/`[N]`. No bytes were fetched.
- The inventory `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer on-device CDSP capability
  `[U]`/`[N]`.
- No ELF, MDT hash-segment, signature or ISA inspection was performed `[N]`;
  `db_type=ELF64` on three corpus rows is the corpus's own column `[I]`.
- No claim is made about why neither the corpus nor the vendor manifest reaches
  CDSP firmware `[U]`.

## 4. Status

`cdsp` on Xperia_10_V is **verifiably absent** from the 20-row census slice,
the fourth Sony device (after #1900, #1909, #1918) to confirm the vendor-wide
zero on a deeper extract. A full public pdx235 vendor manifest carries only
CDSP userspace support, no CDSP firmware payload, and three `.mdt`
false-positive guards are documented. Deliverable is the device-level
census-absence verdict; no hardware or device-tree claim is made.
