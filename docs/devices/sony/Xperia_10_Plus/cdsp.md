# sony Xperia_10_Plus (mermaid / pdx201) — `cdsp` family: verified absent (0 rows), vendor drops ship only userspace support

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1918](https://github.com/adineo-cmd/open-device/issues/1918).

Gate −1: extends device work; `Xperia_10/cdsp.md` (#1900, all 12 Sony devices
have 0 cdsp rows), `Xperia_10_IV/cdsp.md` (#1909, vendor userspace-only
negative), `Xperia_10_Plus/adsp.md` (#1915), `bt.md` (#1917) and
`research/cdsp-fleet/census.md` (23-file canonical grammar) are cited and
reused, not rebuilt. Gate 0: comment 7260777635 — 5 exact GitHub code-search
queries, decision **PARTIAL**; two zero counts plus two public vendor-manifest
fetches `[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. Verdict `[F]`/`[N]`

`cdsp` is **absent** from this device's census slice: **0 rows out of 29**
`[F]`. The 29 rows total **36,307,096 B** and partition as `wifi` 13 · `gpu` 10 ·
`other` 4 · `boot` 1 · `tz` 1 `[F]`. No filename contains `cdsp`, and there is
no `cdsp.bNN`, `cdsp.mdt`, `cdsp_dtb.*` or `cdspr.jsn` row `[F]`.

The `db_type` set is `BOOT` 1 · `WIFI_BLUETOOTH` 8 · `WIFI_GPS_BLUETOOTH` 11 ·
`ELF64` 7 · `WIFI` 2 — **no `COMPUTE` row**, the label the corpus uses only for
`cdsp` payloads (880 of 940 fleet rows) `[F]`/`[S, via prior]`. This is a
third Sony instance of the vendor-wide zero (#1900, #1909), now on the SDM636
generation with a *complete* extract `[F]`/`[I]`.

Seven `.mdt` rows are false-positive guards; all belong to other families `[F]`:

| filename | bytes | family | role |
|---|---:|---|---|
| `tzhdcp.mdt` | 7,208 | `tz` | TrustZone header |
| `tzwvcpybuf.mdt` | 7,208 | `other` | TrustZone Widevine copy buffer |
| `tzwidevine.mdt` | 7,208 | `other` | TrustZone Widevine |
| `tzsuntory.mdt` | 7,208 | `other` | TrustZone Suntory |
| `tztpm.mdt` | 7,208 | `other` | TrustZone TPM |
| `a508_zap.mdt` | 6,684 | `gpu` | Adreno shader ZAP |
| `a512_zap.mdt` | 6,684 | `gpu` | Adreno shader ZAP |

None is a CDSP MDT `[I]`. The 23-file canonical CDSP grammar on 64 devices
(`research/cdsp-fleet/census.md`) appears on no Sony device `[S, via prior]`.

## 2. Vendor-manifest negatives `[S, external]`/`[I]`

Two public vendor manifests were fetched and counted `[S, external]`:

| repo | ref | bytes | `cdsp`-named entries | payload entries |
|---|---|---:|---:|---:|
| `AndroidBlobs/vendor_sony_mermaid` | 9-P-GANGES-CAF tag | 248,644 | 7 | **0** |
| `lineageos-on-pdx201/proprietary_vendor_sony_pdx201` | `lineage-21` | 177,072 | 6 | **0** |

The entries are all userspace support software: `cdsprpcd` (the RPC daemon),
`libcdsp_default_listener.so`, `libcdsprpc.so`, `libsysmon_cdsp_skel.so` at
32/64 bit, plus an init `.rc` in the pdx201 manifest `[S, external]`. Neither
manifest lists `cdsp.bNN`, `cdsp.mdt`, `cdspr.jsn` or `cdsp_dtb.*` `[S,
external]`. So the public vendor drops ship the CDSP userspace stack but no
CDSP firmware payload — the same shape as `Xperia_10_IV` (#1909) and `kirin`
(#1900) `[S, via prior]`/`[I]`.

No device-tree claim is made: `pdx201` DTS/defconfig files contain `cdsp`
labels in search results, but no kernel source was fetched or read here, and a
DT node does not establish a captured payload `[U]`/`[N]`.

## 3. Local payload check and honest negatives `[F]`/`[N]`/`[U]`

- **0/29** rows have byte-identical local payloads by md5 in `data-fetch/`;
  no mermaid/pdx201 tree is local, so the local check cannot add evidence
  either way `[F]`/`[U]`.
- The inventory `soc=Qualcomm SDM636 Snapdragon 636` (`soc_source=builds.csv`)
  `[F]` is not used to infer CDSP silicon capability `[U]`.
- No ELF/MDT hash-segment decode, signature check, ISA measurement or
  disassembly was performed `[N]`/`[U]`; `db_type=ELF64` on seven corpus rows
  is a column value, not a CDSP header read `[I]`/`[N]`.
- No bytes were fetched or committed.

## 4. Status

`cdsp` on Xperia_10_Plus is **verifiably absent** from a complete 29-row
extract, a third Sony instance of the vendor-wide zero. Two public vendor
manifests carry only CDSP userspace support, seven `.mdt` false positives are
guarded, and there are no local payload matches. Deliverable is the
device-level census-absence verdict; hardware and device-tree claims remain
`[U]`.
