# sony Xperia_10_IV (pdx225) — `modem` family (1 row / 6,868 B, an `ipa_fws.mdt` header only)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1911](https://github.com/adineo-cmd/open-device/issues/1911).

Gate −1: extends device work; `Redmi_Note_8/modem.md` (#1893, `ipa_fws.mdt` is an
IPA header, not a modem image), `Xperia_10/modem.md` (#1902, the five Sony
siblings carrying one `ipa_fws.mdt` each), `Xperia_10_IV/adsp.md` (#1906),
`cdsp.md` (#1909) and `research/fleet/qualcomm-modem-mdt-hash-attestation.md`
are cited and reused, not rebuilt. Gate 0: comment 7258925772 — 5 exact GitHub
code-search queries, decision **PARTIAL**; no zero counts, no cellular modem
image reported for `pdx225`, plus a public vendor-manifest fetch `[S, external]`.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. The 1 row `[F]`

| filename | bytes | md5 | `db_type` | `db_path` | devices with this md5 |
|---|---:|---|---|---|---:|
| `ipa_fws.mdt` | 6,868 | `8ba9427c92a6a3df58b9d1341226984c` | `ELF64` | `sony/pdx225/vendor/firmware` | **2** (`Xperia_10_IV`, `Xperia_10_V`) |

`interface_documented=n`, blank `isa_identified`, `blob_subfamily` and
`sha256_if_listed`, `priority=P3` `[F]`. The row is 0.0051 % of the device's
135,973,079-B slice `[F]`.

This is a **`modem` family label on a non-modem file**. `Redmi_Note_8/modem.md`
(#1893) and `Xperia_10/modem.md` (#1902) established that `ipa_fws.mdt` is the
header of an **IPA (IP Accelerator) firmware** split image, not a cellular
modem image `[S, via prior]`. So the family count of 1 is a filing fact; no
cellular modem payload exists in this slice `[I]`/`[N]`.

## 2. Fleet and Sony placement `[F]`/`[S, via prior]`

Fleet-wide, `ipa_fws.mdt` appears on 77 devices with 61 distinct md5s and four
common sizes: 7,020 B (dominant), 6,868 B, 7,276 B and 4,204 B `[F]`. #1902
recorded five Sony devices carrying one row each: `Xperia_10_IV`, `Xperia_10_V`
and `Xperia_5_III` at 6,868 B, `Xperia_1_II` and `Xperia_5_II` at 7,276 B
`[S, via prior]`. This device's md5 is **shared only with `Xperia_10_V`**, so
the two 6,868-B Sony `ipa_fws` headers are byte-identical while the other three
Sony rows are not `[F]`.

That pairing is the same one seen in this device's ADSP and boot sections: the
six `bm2n` rows are byte-identical with `Xperia_10_V` and a 25–26-device fleet
(#1906), while the three boot rows are not shared even with the same sibling
(#1907) `[F, via prior]`. The `ipa_fws` header sits between: shared with exactly
one sibling, not the whole fleet `[I]`. Three families, three sharing
behaviours, one device pair.

## 3. Vendor manifest bounds the capture `[S, external]`/`[I]`

`XperiaLabs/vendor_sony_pdx225` `pdx225-vendor.mk` @ `main` (270,175 B, 2,027
lines) lists **8** `ipa_fws` entries `[S, external]`:

```
vendor/etc/init/ipa_fws.rc
vendor/firmware/ipa_fws.b00
vendor/firmware/ipa_fws.b01
vendor/firmware/ipa_fws.b02
vendor/firmware/ipa_fws.b03
vendor/firmware/ipa_fws.b04
vendor/firmware/ipa_fws.elf
vendor/firmware/ipa_fws.mdt
```

So the corpus holds the `.mdt` header but **not** the five segments, the `.elf`
image or the init script — **1 of 8** listed files `[S, external]`/`[I]`. This
is the same header-only capture shape found for `a508_zap` (#1901) and the
four `other` TAs (#1903), and it confirms the partial-capture reading of #1893
`[S, via prior]`/`[I]`.

The manifest's only other modem-ish lines (10 total) are support software in
the same pattern as #1908's Bluetooth entries; no `modem.img`, `md1img`, `mbn`,
`amss` or `mcfg` firmware payload is listed `[S, external]`. No cellular modem
image is present in either corpus or vendor list `[I]`.

## 4. Local payload check and honest negatives `[N]`/`[U]`

- **0/1** rows have a byte-identical local payload by md5 in `data-fetch/`
  (only `instantnoodle`, `larry` and `enchilada` trees are local) `[F]`, unlike
  this device's 6/6 local ADSP matches (#1906) `[F, via prior]`.
- `db_type=ELF64` is the corpus's container column, not a header read here; no
  ELF/MDT hash-segment decode, signature check, ISA measurement,IPA role proof
  or disassembly was performed `[N]`/`[U]`.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`) `[F]` is not
  used to infer cellular hardware or IPA capability `[U]`.
- No bytes were fetched or committed.

## 5. Status

`modem` on Xperia_10_IV is **present as 1 row / 6,868 B**, but the row is an
`ipa_fws.mdt` IPA firmware header rather than a cellular modem payload
`[S, via prior]`. It is byte-identical only to `Xperia_10_V` and the vendor
manifest shows 1 of 8 split-image files captured. Deliverable is the
filing-level verdict with role and container claims left `[U]`.
