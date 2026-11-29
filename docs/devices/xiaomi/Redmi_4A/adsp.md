# xiaomi Redmi_4A — `adsp` family: verified absent (0 rows)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1852](https://github.com/adineo-cmd/open-device/issues/1852).

Gate −1: extends the device-stub pattern; `research/laptop/wifi-cpp-firmware-family.md`
(Mi8917 in the 9-device `cpp_firmware` set), `research/fleet/boot-family-spec.md`
(Redmi_4A's non-MiB boot row) and #1856 (`Redmi_4A/gpu.md`) are cited and reused,
not rebuilt. Gate 0: comment 7253155372, decision **PARTIAL** — 5 exact GitHub
code-search queries, two of them zero; the rest are CVE/spec noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`.

## 1. Verdict `[F]`/`[N]`

`adsp` is **absent** from this device's census slice: **0 rows out of 17**. The
17 rows are `wifi` 12 · `boot` 3 · `gpu` 2 — no `adsp`, `cdsp`, `modem`, `tz` or
`other` rows. **No filename in the slice contains `dsp`, `mdt`, `adsp` or `bm2n`**
`[F]`. The slice's only compute-adjacent file is the Qualcomm `a300_pfp.fw`/
`a300_pm4.fw` GPU pair, which #1856 documents as Adreno 3xx microcode `[F, via
prior research]`.

The inventory records `xiaomi/Redmi_4A (Mi8917)` with 17 blob rows and an empty
SoC cell `[F]`; the corpus itself provides no SoC identification for this
device `[F]`. Whether the hardware lacks an ADSP entirely or the extraction
simply did not capture its firmware is therefore `[U]` — the honest verdict is
a **census absence**, not a hardware claim `[I]`. This matches the fleet's
small-slice MTK/Qualcomm feature-phone pattern where only boot/wifi/gpu rows were
captured `[I]`.

## 2. Local payload absence `[N]`

0 of the 17 rows have a byte-identical local payload by md5 in `data-fetch/`
(only `instantnoodle` and `larry` trees are local) `[F]`. No payload was fetched
or parsed in this issue `[N]`.

## 3. Honest negatives `[U]`

- 0/17 is a database-census fact; no statement is made about on-device ADSP
  hardware `[N]`/`[I]`.
- No container, ELF, ISA or signature claim is made for any row `[U]`; the
  `cpp_firmware_v1_*.fw` WiFi files are handled in #1860, not here `[I]`.
- The empty `soc` cell is a corpus fact, not a hardware identification `[F]`/`[U]`.

## 4. Status

`adsp` on Redmi_4A is **verifiably absent** from the corpus: 0/17 rows, with no
DSP-named file at all. The deliverable is the device-level census-absence
verdict; no bytes were fetched or committed.
