# xiaomi Redmi_4A — `other` family: verified absent (0 rows), no census remainder

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1858](https://github.com/adineo-cmd/open-device/issues/1858).

Gate −1: extends the device-stub pattern; #1852–#1857 (the 17-row slice and its
absence verdicts) and `wifi-cpp-firmware-family.md` are cited and reused, not
rebuilt. Gate 0: comment 7253460934, decision **PARTIAL** — 5 exact GitHub
code-search queries; hits are CVE/Halium/porting noise, one zero count.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`other` is **absent** from this device's census slice: **0 rows out of 17**
`[F]`. The entire 17-row slice partitions completely into three named
families — `wifi` 12 · `boot` 3 · `gpu` 2 — leaving no unclassified remainder
`[F]`. `blob_subfamily` is blank on all 17 rows, but `db_type` splits cleanly
as `WIFI_GPS_BLUETOOTH` 12 · `BOOT` 3 · `UNKNOWN` 2 `[F]`.

This is an unusual small-slice shape: the extraction captured only the
combined `cpp_firmware_v1_*.fw` connectivity set (12 rows), the bootloader
images (3 rows) and the Adreno 3xx GPU microcode pair (2 rows), with no files
falling through to `other` `[F]`/`[I]`. Compare `Redmi_10S`, whose 89-row slice
has 80 `other` rows (#1849) `[F, via prior]`.

## 2. Local payload absence and honest negatives `[N]`/`[U]`

- 0/17 rows have a byte-identical local payload by md5 in `data-fetch/` (only
  `instantnoodle` and `larry` trees are local) `[F]`.
- 0/17 is a **census fact**; it does not assert that the device has no
  unclassified firmware on-device — only that none was captured in this slice
  `[N]`/`[I]`.
- The two `db_type=UNKNOWN` rows are the `gpu` microcode files #1856 documents;
  `UNKNOWN` here is not the `other` family `[F]`/`[I]`.
- No container, ELF, ISA or signature claim is made for any row `[U]`.

## 3. Status

`other` on Redmi_4A is **verifiably absent** from the corpus: 0/17 rows, with
the slice fully partitioned among `wifi`, `boot` and `gpu`. Deliverable is the
census-absence verdict; no bytes were fetched or committed.
