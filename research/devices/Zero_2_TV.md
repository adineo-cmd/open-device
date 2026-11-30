# Device census — Radxa Zero 2 TV (`Zero_2_TV`, `radxa02`, Zero 2 S905D3 Android TV)

Issue adineo-cmd/open-device#524. Claimed `CLAIM OC-3 100milionseek-3 2026-11-30T07:02:31Z`.
Work date: 2026-11-30. Gate 0 verdict: **DELTA**.

Deliverables: this note plus `data/fleet/Zero_2_TV-census.csv` (sha256
`99bda8a244a2d4a64ca788a409ab1c411f16ce56d06e476484ea50569a378545`, 7 rows).

Evidence classes: `[F]` command output/byte content; `[I]` inference; `[N]` honest
negative; `[OPEN]` unresolved. Every number is from commands in this session.
No proprietary payload is committed — the CSV carries sizes, SHA-256 values,
≤16-byte samples, git blob IDs and public source refs only.

## Prior art — cited, not re-derived
- `research/devices/Jetson_TV.md`, `Galaxy_Tab_S5e_LTE.md`, `Galaxy_Tab_S5e_Wifi.md`,
  `Galaxy_TabA_8.0.md`, `M5_Tablet.md` — census method templates only.
- `LineageOS/android_device_radxa_radxa02@lineage-24.0` (`proprietary-files.txt`,
  `proprietary-firmware.txt`) and `TheMuppets/proprietary_vendor_radxa_radxa02`
  @lineage-22.2 — public inputs, fetched 2026-11-30.
- `LineageOS/lineage_wiki/_data/devices/radxa02.yml` — hardware identity only.

## 1. Database facts and hardware identity

| fact | value | source |
|---|---|---|
| vendor / model / codename | `radxa` / `Zero_2_TV` / `radxa02` | inventory [F] |
| `soc` / `soc_source` | blank / blank (inventory); wiki: `Amlogic S905D3` | inventory [F]; wiki [F external] |
| `released_year` | blank (inventory); wiki: `2022-12-01` | inventory [F]; wiki [F external] |
| `in_devices_sql` / `in_builds_csv` / `extract_status_22.2` | `y` / `y` / `fails` | inventory [F] |
| `in_count_csv` / `count_csv_total` | `y` / **22** | inventory [F] |
| `in_sizes_csv` / `in_devices_csv_bloblists` | `n` / `n` | inventory [F] |
| matrix rows matching `radxa02` or `Zero_2` | **0** | matrix [F] |
| `site/data/device-types.csv:243` | `Zero_2_TV,sbc,atv,"radxa02, Radxa Zero 2 SBC"` | repo [F] |
| wiki `radxa02.yml` | `name: Zero 2 (S905D3, eMMC Only) [Android TV]`, `type: Devkit`, `soc: Amlogic S905D3`, `gpu: ARM Mali-G31 MP2`, `versions: [22.1, 22.2]` | wiki [F external] |

```bash
python3 -I -c '
import csv
i=list(csv.DictReader(open("upstream-contribution/blob-database/device-inventory.csv",newline="")))
r=list(csv.DictReader(open("upstream-contribution/blob-database/coverage-matrix.csv",newline="")))
print([x for x in i if x["model"]=="Zero_2_TV"])
print(sum(1 for x in r if "radxa02" in str(x) or "Zero_2" in str(x)))
'
grep -n '^Zero_2_TV,' site/data/device-types.csv
```
→ one inventory row with `count_csv_total=22`, `extract_status_22.2=fails`; then `0`; then line 243 above. [F]

**Finding:** `sbc` is the site's type label for this board; the wiki calls the hardware class `Devkit` in its device-type field, so I do not claim the two vocabularies are identical. `atv` is supported as the image label by `name: … [Android TV]`. [I] `radxa02` is the codename, not the SoC; the wiki supplies `Amlogic S905D3` against a blank inventory `soc`. [F external]

## 2. Public manifests and pinned tree

`LineageOS/android_device_radxa_radxa02@lineage-24.0` has two relevant manifests:
`proprietary-files.txt` (**5 lines**; header `adt3-user 13 TTT1.230205.001 9565391 release-keys`) listing `vendor/lib/egl/libGLES_mali.so;SYMLINK=vendor/lib/hw/vulkan.amlogic.so`, and `proprietary-firmware.txt` (**7 lines**) listing `bootloader.img` and `misc.img`. [F external] The vendor ref `lineage-22.2` resolves to commit **`d069d79a18952c49e843cebfcd80fa858ef9398b`**; its recursive tree has **7 blobs / 14,113,667 B**: 4 root build files, 1 `libGLES_mali.so` (12,845,812 B), 2 radio images (`bootloader.img` 1,265,520 B, `misc.img` 512 B). [F external]

```bash
gh api repos/TheMuppets/proprietary_vendor_radxa_radxa02/git/ref/heads/lineage-22.2 --jq .object.sha
gh api 'repos/TheMuppets/proprietary_vendor_radxa_radxa02/git/trees/d069d79a18952c49e843cebfcd80fa858ef9398b?recursive=1' --jq '.tree[]|select(.type=="blob")|[.path,.size,.sha]|@tsv'
```
→ the commit SHA above; then 7 rows totaling 14,113,667 B. [F]

## 3. Byte verification and census contents

All **7** pinned raw blobs were fetched and verified: **7/7** byte-size and `git hash-object` SHA-1 match, **0** mismatches. [F] CSV: **7 rows / 14,113,667 B**; families `build_file 4 · gpu 1 · bootloader 2`; magic `text 5 · ELF 1 · binary 1`. `libGLES_mali.so` is ELF with 32-bit header sample `7f454c4601010100…`; `misc.img` is 512 B of text beginning `boot-recovery`. [F]

```bash
python3 -I /tmp/opencode/wt524/.scratch524/fetch.py
sha256sum data/fleet/Zero_2_TV-census.csv
python3 -I -c '
import csv,collections
r=list(csv.DictReader(open("data/fleet/Zero_2_TV-census.csv",newline="")))
print(len(r),sum(int(x["bytes"]) for x in r))
print(dict(collections.Counter(x["family"] for x in r)))
print(dict(collections.Counter(x["notes"].split("magic=")[1].split(";")[0] for x in r)))
'
```
→ `verified 7 bytes 14113667`; then `99bda8a244a2d4a64ca788a409ab1c411f16ce56d06e476484ea50569a378545  data/fleet/Zero_2_TV-census.csv`; then `7 14113667`, the family/magic counters above. [F]

## 4. Count reconciliation and honest negatives

Inventory `count.csv` says **22 blobs**; the public vendor tree has **7 blobs**; the matrix has **0 rows**; the sibling `Zero_2_Tablet` also has a count of 22. These are separate namespaces; I do not equate them. [F] [I]

1. **No coverage matrix row exists**; the CSV is a public-tree census, not a matrix repair. [N] [F]
2. **No proprietary payload committed**; only sizes, hashes, ≤16-byte samples, git blob IDs and refs. [N]
3. **Manifest-to-tree mapping is 3 payloads + 4 build files**, not 22; the remaining 19 count rows are not recoverable from this public tree. [N]
4. **`type=Devkit` vs `sbc`** is a vocabulary difference; hardware class is quoted, not translated. [N]
5. **ELF magic does not prove ISA**; Mali-G31 MP2 is wiki metadata, not derived from the `.so` bytes. [N]
6. **[OPEN]** The lineage-24.0 manifests are a different branch from the lineage-22.2 vendor tree; no build-ID cross-check.

## 5. Corrections for the lead (Rule 1)
- Do not write "S905Y4": the verified wiki SoC is `Amlogic S905D3`. This correction was posted publicly before any file edit.
- Do not read `count_csv_total=22` as the size of the public vendor tree (7 blobs).
- Do not call `radxa02` the SoC; it is the codename.
