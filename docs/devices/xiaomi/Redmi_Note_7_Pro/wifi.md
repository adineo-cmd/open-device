# xiaomi Redmi_Note_7_Pro — `wifi` family: verified absent (0 rows)

Analysis date: 2026-11-29. Analyst: OC-1 (`100milionseek`), issue
[#1887](https://github.com/adineo-cmd/open-device/issues/1887).

Gate −1: extends device work; `docs/devices/xiaomi/Redmi_Note_7_Pro/tz.md` (#1886,
this device's 10-row / 4-family slice), `boot.md` (#1880), `adsp.md` (#1879),
`bt.md` (#1881, no connectivity substitute), `research/fleet/wifi-family-spec.md`
(`bdwlan` board-data fleet) and `research/laptop/wifi-cpp-firmware-family.md`
(the 9-device CPP set, including sibling `ginkgo`) are cited and reused, not
rebuilt. Gate 0: comment 7255189085 — 5 exact GitHub code-search queries;
decision **PARTIAL**; hits are tracker/dictionary/vendor/phone-list noise.

Input: `upstream-contribution/blob-database/coverage-matrix.csv`; local payloads
under `data-fetch/` searched by md5. Stdlib Python 3 with `python3 -I`. Evidence
classes `[F]`, `[I]`, `[N]`, `[U]`, `[S, via prior]`, `[S, external]`. No payload
bytes were read.

## 1. Verdict `[F]`/`[N]`

`wifi` is **absent** from this device's census slice: **0 rows out of 10**
`[F]`. The 10 rows total **142,697,259 B** and partition as `boot` 5 · `gpu` 3 ·
`modem` 1 · `other` 1 `[F]`. `db_type` is `BOOT` 3 · `ELF64` 2 · `UNKNOWN` 2 ·
`DTB` 1 · `AVB` 1 · `GPU` 1 — no `WIFI`, `WIFI_BLUETOOTH` or
`WIFI_GPS_BLUETOOTH` row `[F]`. A filename scan found **0** matches for `wifi`,
`wlan`, `bdwlan`, `cpp` or `regdb` `[F]`.

## 2. Sibling contrast `[F, via prior]`/`[I]`

The sibling `Redmi_Note_8 (ginkgo)` has **12 `wifi` rows / 196,352 B**, all
`cpp_firmware_v1_*` files tagged `WIFI_GPS_BLUETOOTH` at
`xiaomi/ginkgo/vendor/firmware` `[F]` — members of the 9-device CPP set in
`research/laptop/wifi-cpp-firmware-family.md` `[S, via prior]`. External
`violet` vendor lists also contain WLAN blobs `[S, external]`. This device's
slice reached GPU, IPA and audio files but no connectivity firmware `[F]`; the
gap is a **coverage artefact**, not a hardware absence `[I]`. `bt.md` (#1881)
recorded the same absence of any connectivity substitute, and `tz.md` (#1886)
placed the device in a depth-control triangle whose sibling branches add
disjoint slice-specific extras `[S, via prior]`/`[I]`.

## 3. Local payload check `[F]`/`[I]` and honest negatives `[N]`/`[U]`

- 1/10 rows have a local md5 match — `a630_sqe.fw` (32,136 B) in the
  `enchilada` tree — but it is GPU shader firmware, not Wi-Fi `[F]`/`[I]`,
  #1879. 9/10 rows have no local match `[F]`.
- No container, ELF, ISA or signature claim is made for any row `[U]`; the
  inventory `soc` cell is blank `[F]`, so no silicon argument is available `[U]`.
- No bytes were fetched or committed.

## 4. Status

`wifi` on Redmi_Note_7_Pro is **verifiably absent** from the 10-row census
slice, with no connectivity substitute and an honest 1/10 unrelated local
match. Deliverable is the device-level census-absence verdict; no hardware
claim is made.
