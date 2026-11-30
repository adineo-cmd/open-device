# sony Xperia_5_V (pdx237) — `bt` family: verified absent (0 rows), three public vendor drops omit even the twin-shared regulatory DB

Analysis date: 2026-11-30. Analyst: OC-1 (`100milionseek`), issue
[#1971](https://github.com/adineo-cmd/open-device/issues/1971).

Gate −1: extends device work; `Xperia_1_V/bt.md` (#1945, twin's 0-row verdict),
`Xperia_5_III/bt.md` (#1962, 0/43 + regdb false positive),
`Xperia_5_II/bt.md` (#1953), `Xperia_5_V/wifi.md` (#1977, this exact regdb
md5 and its measured 208-country container) and
`research/fleet/wifi-family-spec.md` are cited and reused, not rebuilt. Gate
0: comment 7280529585 — 4 exact GitHub code-search queries, **PARTIAL**:
0 / 25 / 2 / 3 hits; public device/vendor trees, wiki pages and unrelated
files only, no BT payload or decoder.

Input: `upstream-contribution/blob-database/coverage-matrix.csv` and
`device-inventory.csv`; three public pdx237 vendor `.mk` files; `python3 -I`
stdlib only. Evidence classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`,
`[S, external]`. No payload bytes were read or committed.

## 1. Verdict `[F]`/`[N]`

`bt` is **absent** from this device's census slice: **0 rows out of 69** `[F]`.
The 69 rows total **470,583,279 B** and partition as `adsp` 45 · `other` 14 ·
`boot` 5 · `gpu` 4 · `wifi` 1 `[F]`. No filename contains `bt`, `bluetooth`,
`btfw` or `bthdr`, and no plain `BLUETOOTH` `db_type` exists `[F]`. 73 devices
in the corpus have at least one `bt` row, but no Sony device does `[F]`/
`[S, via prior]`.

The sole `WIFI_BLUETOOTH`-tagged row is `regdb.bin` (24,278 B, `wifi` family,
`sony/pdx237/vendor/etc/wifi`, md5 `3a7d9c0fb0d9a4cf7cc610f976990c7f`) `[F]`.
It is a **wireless regulatory database**, not BT firmware `[S, via prior]`;
#1977 measured its 208-country table from a public vendor blob and proved the
matrix row byte-identical to the shipped file `[M, via prior]`. The md5 is
shared only with the SM6375 twin `Xperia_1_V` (pdx234) `[F]`/`[S, via prior]`.
Together with the pdx214 device-unique `234aa5f3…` (#1962) and the pdx206/
pdx215 `088534d8…` (#1953/#1941) builds, Sony now shows at least three
distinct regdb identities across five codenames `[I]`. The tag is a shape
guess, not a functional classification `[I]`; no band or country claim is made
`[U]`.

## 2. Three public pdx237 drops: no BT firmware, only regdb `[S, external]`/`[N]`

| public file @ HEAD | bytes | lines | BT firmware tokens | `bluetooth` | `regdb` |
|---|---:|---:|---:|---:|---:|
| `TheMuppets/proprietary_vendor_sony_pdx237` `pdx237-vendor.mk` | 49,721 | 636 | **0** | 0 | 2 |
| `EmanuelCN/proprietary_vendor_sony_pdx237` `pdx237-vendor.mk` | 46,469 | 614 | **0** | 0 | 2 |
| `kyasu/proprietary_vendor_sony_pdx237` `pdx237-vendor.mk` | 46,603 | 614 | **0** | 0 | 2 |

All three list `regdb.bin` as `vendor/etc/wifi/regdb.bin` plus a variable
declaration; none has any `btfw`/`bthdr`/`bt_dl`/`bt_cfg`/`bluetooth` entry
`[S, external]`/`[N]`. This differs from the fuller pdx214 drops, which had
21–29 Bluetooth HAL/acdb support lines but no firmware (#1962) `[S, via
prior]`/`[I]`: public-manifest coverage varies by drop and device, so absence
is not hardware absence `[U]`. No manifest gives sizes or md5s beyond #1977's
byte-backed regdb proof `[U]`.

## 3. Honest negatives `[F]`/`[N]`/`[U]`

- **0/69** rows have a byte-identical local payload under workspace
  `data-fetch/` trees; no `data-fetch/` directory is present now `[F]`/`[N]`.
  No bytes were fetched.
- `soc=Qualcomm SM6375 Snapdragon 695` (`soc_source=builds.csv`,
  `in_builds_csv=y`) `[F]` is not used to infer Bluetooth hardware `[U]`.
- No BT TLV/HCI/NVRAM claim is applied: `research/fleet/qca-bt-format.md` has
  no matching payload to operate on `[N]`.
- No claim about why neither corpus nor manifests reach BT firmware `[U]`.

## 4. Status

`bt` on Xperia_5_V is **verifiably absent** from the 69-row census slice, as
it is on every Sony device in this corpus. The sole `WIFI_BLUETOOTH` row is the
24,278-B `3a7d9c0f…` wireless-regdb shared with `Xperia_1_V` and already
byte-measured in #1977. Three public pdx237 vendor drops list regdb but no BT
firmware at all. Deliverable is the device-level census-absence verdict; no
hardware claim is made.
