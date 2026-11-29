# sony Xperia_10 — `modem` family: verified absent (0 rows), vendor lists carry only userspace modem support

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1902](https://github.com/adineo-cmd/open-device/issues/1902).

Gate −1: extends device work; `docs/devices/sony/Xperia_10/boot.md` (#1898, this
device's 28-row / 5-family slice), `tz.md` (#1904, the five 7,208-B TAs),
`adsp.md` (#1897, the `.mdt` guards), `Redmi_Note_8/modem.md` (#1893, how to read
an `ipa_fws.mdt` row) and `research/fleet/qualcomm-modem-mdt-hash-attestation.md`
are cited and reused, not rebuilt. Gate 0: comment 7256956165 — 5 exact GitHub
code-search queries, decision **PARTIAL**; no source reports modem firmware for
`kirin`, plus two public vendor-manifest fetches `[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. Verdict `[F]`/`[N]`

`modem` is **absent** from this device's census slice: **0 rows out of 28** `[F]`.
The 28 rows total **35,956,348 B** and partition as `wifi` 13 · `gpu` 9 ·
`other` 4 · `boot` 1 · `tz` 1 `[F]`. No filename contains `modem`, `md1img`,
`mbn`, `amss`, `mba`, `fsg`, `sbl`, `rpm` or `mcfg` `[F]`.

Six `*.mdt` rows could be misread as modem by extension or `db_type` search;
all belong to other families `[F]`/`[I]`:

- `a508_zap.mdt` (6,684 B, `gpu`) — Adreno shader ZAP (#1901);
- `tzhdcp.mdt` (7,208 B, `tz`) — HDCP Trusted Application (#1904);
- `tzwvcpybuf.mdt`, `tzwidevine.mdt`, `tzsuntory.mdt`, `tztpm.mdt` (7,208 B each,
  `other`) — four equal-size TAs.

`db_type=ELF64` on all six is the corpus's own container guess, not a modem
identity `[I]`. No `modem.img`, `modem.mdt` or `modem.bNN` row exists `[F]`.

## 2. Sony sibling contrast `[F]`/`[I]`

Exactly **five of the twelve Sony devices** carry a `modem` row, each a **single
`ipa_fws.mdt`** `[F]`:

| device | bytes | `db_path` |
|---|---:|---|
| `Xperia_10_IV` | 6,868 | `sony/pdx225/vendor/firmware` |
| `Xperia_10_V` | 6,868 | `sony/pdx235/vendor/firmware` |
| `Xperia_5_III` | 6,868 | `sony/pdx214/vendor/firmware` |
| `Xperia_1_II` | 7,276 | `sony/pdx215/vendor/firmware` |
| `Xperia_5_II` | 7,276 | `sony/pdx206/vendor/firmware` |

`ipa_fws.mdt` is an **IPA (IP Accelerator) firmware header**, not a cellular
modem image `[S, via prior]` — the same classification used in `Redmi_Note_8/modem.md`
(#1893). So even the five Sony siblings' single modem row is a partial header
capture, and this device's zero is the **stricter end of a shallow-extract
spectrum** `[I]`; the fleet-wide `modem` family has 2,539 rows on 107 devices
`[F]`. `research/fleet/qualcomm-modem-mdt-hash-attestation.md` records the MDT
hash-segment class without applying it here `[S, via prior]`.

## 3. Vendor-manifest negatives `[S, external]`

Two public vendor blob lists were fetched for `kirin`:

- `TheMuppets/proprietary_vendor_sony` `kirin/kirin-vendor.mk` @ `lineage-19.1`
  (50,002 B, 385 lines) — **zero** matches for modem-payload tokens `[S, external]`;
- `AndroidBlobs/vendor_sony_kirin` `kirin-vendor.mk` @
  `kirin-user-9-P-GANGES-CAF-190726-0522-1-dev-keys` (243,269 B, 1,938 lines) —
  eight `modem`-ish lines, **all userspace**: `vendor.somc.hardware.modemswitcher@1.0-service`,
  `sony-modem-fota-updater`, two `.rc` init scripts, `librpmb.so` (32/64-bit) and
  the modemswitcher `.so` `[S, external]`. **Zero** modem firmware payloads appear
  in either manifest `[S, external]`.

This corroborates the corpus absence at the vendor-list level: the platform has
modem *support* software but no modem images are shipped in these public drops
`[I]`. Neither fact proves anything about on-device cellular hardware `[U]`.

## 4. Local payload check and honest negatives `[N]`/`[U]`

- **0/28** rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`.
- No ELF header, hash segment, signature or ISA was inspected `[N]`/`[U]`; the
  inventory `soc` cell is blank `[F]`, so no modem generation or silicon claim is
  available `[U]`.
- No claim is made about cellular hardware presence or why neither the corpus
  nor the vendor lists reach modem images `[N]`/`[U]`.
- No bytes were fetched or committed.

## 5. Status

`modem` on Xperia_10 is **verifiably absent** from the 28-row census slice, with
six documented `.mdt` false-positive guards, a five-sibling `ipa_fws.mdt`
contrast, and vendor-manifest negatives `[S, external]`. Deliverable is the
device-level census-absence verdict; no hardware or generation claim is made.
