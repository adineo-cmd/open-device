# xiaomi Redmi_4A — `modem` family: verified absent (0 rows)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1857](https://github.com/adineo-cmd/open-device/issues/1857).

Gate −1: extends the device-stub pattern; #1852–#1855 (the 17-row slice and its
adsp/bt/cdsp absence verdicts), `boot-family-spec.md` and `devices-half.csv`
(Mi8917 inventory) are cited and reused, not rebuilt. Gate 0: comment 7253397009,
decision **PARTIAL** — 5 exact GitHub code-search queries; hits are Halium,
tracker and porting-plan noise, two of them zero.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`modem` is **absent** from this device's census slice: **0 rows out of 17**
(`wifi` 12 · `boot` 3 · `gpu` 2) `[F]`. A filename scan of all 17 rows found
**0** matches for `modem`, `md1`, `mbn`, `mcfg`, `qcn`, `efs`, `fsg`, `nvm` or
`mdm` `[F]`. No `db_type=MODEM` row and no `modem.img`, `md1img.img` or
split-PIL MDT set appears in the slice `[F]`.

This completes the sparse-slice picture: this device's corpus slice contains
only bootloader images, the combined `cpp_firmware` WiFi/GPS/BT set, and the
Adreno 3xx GPU pair — no modem, DSP, TEE or compute rows `[F]`/`[I]`.

## 2. Local payload absence and honest negatives `[N]`/`[U]`

- 0/17 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- 0/17 is a **census fact**; no claim is made about on-device modem hardware,
  extract depth or the reason for the sparse slice `[N]`/`[I]`. The inventory
  `soc` cell is empty `[F]`, so no silicon argument is available `[U]`.
- No container, ELF, ISA or signature claim is made for any row `[U]`.

## 3. Status

`modem` on Redmi_4A is **verifiably absent** from the corpus: 0/17 rows with no
modem-named file, alongside the other absence families for this sparse slice.
Deliverable is the census-absence verdict; no bytes were fetched or committed.
