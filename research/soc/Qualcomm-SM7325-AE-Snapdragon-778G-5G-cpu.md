# Qualcomm SM7325-AE Snapdragon 778G 5G — CPU/SoC delta for the 338-row dubai slice

Issue #854. Evidence classes: **[F]** command output / **[I]** inference / **[H]** hypothesis / **[N]** negative / **[OPEN]** unresolved. Analysis date 2026-11-30. Analyst: OC-3. Every number below came from a reproduce block in this note or from a first-party source cited with access date 2026-11-30. **No payload was fetched, parsed or committed**; corpus statements are metadata only.

## Prior art — cited, never re-derived

- `research/soc/Qualcomm-SM7325-Snapdragon-778G-5G-cpu.md` (#853) owns the non-AE CPU core IDs, `yupik.dtsi` vendor DT, A78-prime correction, MIDRs and errata. [F cited]
- `research/soc/Qualcomm-SM7325-Snapdragon-778G-soc.md` (#817) owns the non-AE SoC package, boot chain, TZ region layout and firmware census; it already names `sm7325-motorola-dubai.dts` at `:543`/`:1096`. [F cited]
- `research/soc/Qualcomm-SM7325-Snapdragon-778G-5G-gpu.md` (#2030), `Qualcomm-SM7250-Snapdragon-765G-gpu.md` §2.1 and `docs/devices/motorola/Edge_30/*` are cited for the GPU/tundra/device-level facts. [F cited]
- First-party sources fetched 2026-11-30: LineageOS wiki `_data/devices/dubai.yml`; `torvalds/linux` `arch/arm64/boot/dts/qcom/sm7325-motorola-dubai.dts` (30,413 B, sha `d94571c05a59a89724c5222aea7228f7f68929a7`), `sm7325.dtsi` (537 B, sha `beb279956df69785682e20f6e99a86243da72e92`), `kodiak.dtsi` (202,322 B, sha `8c7523602d2719775b8f5c6a8cef138a93292721`) and `include/dt-bindings/arm/qcom,ids.h`. [F external]
- Public correction posted before edits: issue #854 comment `7276389246` narrows the board-DT claim; the board DT is prior art. [F]

## Verdict

The exact matrix label `Qualcomm SM7325-AE Snapdragon 778G 5G` comprises **338 rows / 805,161,240 B / 1 device** (`Edge_30`, codename `dubai`) [F]. Three public labels disagree: `device-inventory.csv:61` says `Qualcomm SM7250 Snapdragon 765G`; the matrix says `SM7325-AE Snapdragon 778G 5G`; LineageOS wiki `dubai.yml:34` says `Qualcomm SM7325-AE Snapdragon 778G+ 5G` with `:14` `1 x 2.5 GHz + 3 x 2.4 GHz & 4 x 1.9 GHz` [F]. This note reports the conflict as **[OPEN]**; it does not silently rewrite any shared cell. Mainline has a `Motorola Edge 30` board DT (`sm7325-motorola-dubai.dts`) and binds `sm7325` through the `kodiak.dtsi`/`sm7325.dtsi` overlay pair; `qcom,ids.h` defines `QCOM_ID_SM7325 475` and `QCOM_ID_SM7325P 499`, with no separate `-AE` ID [F external]. The corpus has **0** rows with instruction-level IDs or documented interfaces, so no CPU ISA proof comes from it [N].

## Reproduce 1 — exact 338-row slice

```bash
python3 -I -c "
import csv,collections
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['soc']=='Qualcomm SM7325-AE Snapdragon 778G 5G']
print(len(r),len(set(x['device'] for x in r)),sum(int(x['size_bytes']) for x in r),sorted(set(x['device'] for x in r)))
print(sum(1 for x in r if x['isa_identified']),sum(1 for x in r if x['interface_documented']=='y'),sum(1 for x in r if x['sha256_if_listed']))
for f in sorted(set(x['blob_family'] for x in r)):
 s=[x for x in r if x['blob_family']==f]
 print(f,len(s),sum(int(x['size_bytes']) for x in s),len(set(x['filename'] for x in s)),len(set(x['md5_db'] for x in s)),dict(collections.Counter(x['db_path'] for x in s)),dict(collections.Counter(x['db_type'] for x in s)))
"
```

→ `338 1 805161240 ['Edge_30']`, then `0 0 0`, then nine family lines:

| family | rows | bytes | filenames | distinct md5 | paths | db_type |
|---|---:|---:|---:|---:|---|---|
| adsp | 51 | 26,730,407 | 51 | 49 | `motorola/dubai/vendor/lib/rfsa/adsp` 6, `motorola/dubai/modem/image` 45 | `MODEM` 51 |
| boot | 10 | 134,176,768 | 10 | 10 | `motorola/dubai/radio` 10 | `UEFIBOOT` 2, `UNKNOWN` 2, `BOOT` 1, `DTB` 1, `ELF64` 3, `AVB` 1 |
| bt | 4 | 2,311,342 | 4 | 4 | `motorola/dubai/bluetooth/image` 3, `motorola/dubai/radio` 1 | `UNKNOWN` 3, `BLUETOOTH` 1 |
| cdsp | 18 | 3,576,182 | 18 | 18 | `motorola/dubai/modem/image` 18 | `UNKNOWN` 1, `COMPUTE` 17 |
| gpu | 10 | 189,084 | 10 | 10 | `motorola/dubai/vendor/gpu/kbc` 1, `motorola/dubai/modem/image` 6, `motorola/dubai/vendor/firmware` 3 | `UNKNOWN` 3, `ELF64` 3, `GPU` 2, `AUDIO` 2 |
| modem | 37 | 523,054,580 | 37 | 37 | `motorola/dubai/radio` 2, `motorola/dubai/modem/image` 35 | `UNKNOWN` 3, `CELL_WIFI_GPS_BLUETOOTH` 1, `ELF64` 1, `CELL` 32 |
| other | 88 | 87,781,709 | 88 | 87 | `motorola/dubai/radio` 3, `motorola/dubai/vendor/etc/camera` 3, `motorola/dubai/vendor/firmware` 12, `motorola/dubai/modem/image` 67, `motorola/dubai/bluetooth/image` 2, `motorola/dubai/vendor/gpu/kbc` 1 | `UNKNOWN` 38, `ELF64` 46, `CODEC` 3, `FIRMWARE6` 1 |
| tz | 77 | 16,213,083 | 77 | 77 | `motorola/dubai/radio` 5, `motorola/dubai/modem/image` 72 | `UNKNOWN` 23, `BOOT` 1, `SECUREBOOT` 1, `SECURITY` 1, `ELF64` 11, `DRM` 32, `CERT` 8 |
| wifi | 43 | 11,128,085 | 42 | 40 | `motorola/dubai/modem/image/qca6750` 1, `motorola/dubai/modem/image` 40, `motorola/dubai/vendor/etc/wifi` 2 | `UNKNOWN` 1, `BOOT` 8, `ELF64` 1, `WIFI` 13, `WIFI_BLUETOOTH` 20 |

Rows, distinct filenames and distinct md5s are separate namespaces: wifi has 43 rows but 42 filenames and 40 md5s; adsp has 51 rows but 49 md5s [F]. `db_type` strings such as `BOOT`, `ELF64`, `MODEM` and `CELL` are DB labels, not instruction-level or functional proofs [N].

## Reproduce 2 — identity conflict

```bash
nl -ba upstream-contribution/blob-database/device-inventory.csv | sed -n '61p'
python3 -I -c "
import csv
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['device']=='Edge_30']
print(sorted(set(x['soc'] for x in r)),len(r),sum(int(x['size_bytes']) for x in r))
"
gh api repos/LineageOS/lineage_wiki/contents/_data/devices/dubai.yml --jq .content | base64 -d | nl -ba | sed -n '11,15p;18p;22p;24p;32p;34p;37p'
```

→ inventory `:61` `motorola,Edge_30,dubai,Qualcomm SM7250 Snapdragon 765G,...,338,805161240,...` [F]; matrix `['Qualcomm SM7325-AE Snapdragon 778G 5G'] 338 805161240` [F]; wiki `:11/12/13/14/18/22/24/32/34/37` gives `codename: dubai`, `cpu: Kryo 670`, 8 cores, `1 x 2.5 GHz + 3 x 2.4 GHz & 4 x 1.9 GHz`, Adreno 642L, kernel repo `android_kernel_motorola_sm7325` 5.4, XT2203-1, release 2022-05, `soc: Qualcomm SM7325-AE Snapdragon 778G+ 5G`, `type: phone` [F external]. The inventory's 338/805,161,240 agrees with the matrix count but its SoC cell and the wiki SoC string disagree with the matrix label [F]/[OPEN].

## Reproduce 3 — mainline board/SoC provenance

```bash
gh api repos/torvalds/linux/contents/arch/arm64/boot/dts/qcom/sm7325-motorola-dubai.dts --jq '.size,.sha'
gh api repos/torvalds/linux/contents/arch/arm64/boot/dts/qcom/sm7325.dtsi --jq '.size,.sha'
gh api repos/torvalds/linux/contents/arch/arm64/boot/dts/qcom/kodiak.dtsi --jq '.size,.sha'
gh api repos/torvalds/linux/contents/include/dt-bindings/arm/qcom,ids.h --jq .content | base64 -d | grep -n 'QCOM_ID_SM7325'
gh api repos/torvalds/linux/contents/arch/arm64/boot/dts/qcom/sm7325-motorola-dubai.dts --jq .content | base64 -d | grep -n 'motorola,dubai\|sm7325' | sed -n '1,12p'
```

→ board 30,413 B / sha `d94571c05a59a89724c5222aea7228f7f68929a7`, overlay 537 B / sha `beb279956df69785682e20f6e99a86243da72e92`, SoC include 202,322 B / sha `8c7523602d2719775b8f5c6a8cef138a93292721`; `qcom,ids.h:239` `QCOM_ID_SM7325 475`, `:246` `QCOM_ID_SM7325P 499`; board line 27 `model = "Motorola Edge 30"` and line 28 `compatible = "motorola,dubai", "qcom,sm7325"` [F external]. **This board DT is prior art already named in #853/#817**; it is cited here only to bound the slice, not claimed as new [F cited]. No `QCOM_ID_SM7325_AE` line exists [N].

## Honest negatives and open boundaries

- No proprietary payload was fetched, parsed or committed; no instruction-level proof, ISA value, build ID or container layout is established here [N].
- `isa_identified`, `interface_documented=y` and `sha256_if_listed` are all 0 across 338 rows [F]/[N].
- The 1×2.5/3×2.4/4×1.9 GHz schedule is published wiki metadata, not a disassembly; core microarchitecture is not proven here [I].
- **[OPEN]** Three identities disagree: inventory `SM7250 765G`, matrix `SM7325-AE 778G 5G`, wiki `SM7325-AE 778G+ 5G`. No shared file is edited in this package.
- **[OPEN]** The separate `SM7325-AE Snapdragon 778G+ 5G` matrix label (475 rows, `Phone_1`) is not covered here; it is not merged into this 338-row slice.
- Prior work owns the vendor DT, MIDR arithmetic, non-AE boot/TZ/firmware census and postmarketOS status; none of that is rebuilt [F cited].

## Rule 1 note for the lead

Do not treat `SM7325-AE` as one merged bucket: this issue's exact label is 338 rows / 805,161,240 B on `Edge_30`, while `SM7325-AE ... 778G+ 5G` is a separate 475-row `Phone_1` label. Do not copy `Edge_30` family counts to `Edge_30_Fusion`/`tundra`, whose inventory cell is also stale (see `device-inventory.csv:84`). The board DT exists in mainline and is documented prior art; the genuine gap was the dedicated per-label CPU note.
