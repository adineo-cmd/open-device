# Qualcomm SM6115 Snapdragon 662 — CPU/SoC delta: four-device slice, kryo260 naming and PAS bindings

Issue #848. Evidence classes: **[F]** command output / **[I]** inference / **[H]** hypothesis / **[N]** negative / **[OPEN]** unresolved. Analysis date 2026-11-30. Analyst: OC-3. Every number below comes from a reproduce block or from a cited first-party source with access date 2026-11-30. **No payload was fetched, parsed or committed**; matrix statements are metadata only.

## Prior art — cited, never re-derived

- Device-family notes for `Defy_2021`, `Moto_G30`, `Moto_G_Power` and `Pro_1X` own their per-family blob censuses; they are cited, not rebuilt. [F cited]
- `research/soc/Qualcomm-SM4350-Snapdragon-480-gpu.md` and `research/soc/Qualcomm-SM4375-Snapdragon-4-Gen-1-soc.md` cite SM6115 fleet facts; `research/soc/per-soc-method-plans.md:60/355/357/402` lists the 967-row / 4-device package and codenames. [F cited]
- Public sources fetched 2026-11-30: LineageOS wiki `_data/devices/bathena.yml`; `torvalds/linux` `arch/arm64/boot/dts/qcom/sm6115.dtsi` (83,985 B, sha `0f2af8abacc3a09b342e791e1f5757c0f0d329ae`) and `include/dt-bindings/arm/qcom,ids.h`. [F external]

## Verdict

The exact SM6115 slice is **967 rows / 2,031,090,266 B / 4 devices** — Defy_2021, Moto_G30, Moto_G_Power, Pro_1X [F]. Published hardware identity (bathena/Defy 2021) is `Kryo 265`, 8 cores, **4×2.0 GHz + 4×1.8 GHz**, Adreno 610, SM6115, kernel repo `android_kernel_motorola_sm6225` 4.19 [F external]. Mainline `sm6115.dtsi` names all eight CPUs **`qcom,kryo260`** at lines 49/68/82/96/110/129/143/157 and **0** `arm,cortex-*` nodes; it has SCM, ADSP-PAS and CDSP-PAS bindings, but **0** `qcom,sm6115-aoss-qmp` and **0** `qcom,pcie-sm6115` matches [F external]. `qcom,ids.h:226` defines `QCOM_ID_SM6115 444` [F external]. All 967 rows have empty `isa_identified`, `interface_documented=n` and empty `sha256_if_listed`, so the corpus provides **no instruction-level proof** [N]/[F].

## Reproduce 1 — slice, devices and families

```bash
python3 -I -c "
import csv,collections
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['soc']=='Qualcomm SM6115 Snapdragon 662']
print(len(r),len(set(x['device'] for x in r)),sum(int(x['size_bytes']) for x in r))
print(sum(1 for x in r if x['isa_identified']),sum(1 for x in r if x['interface_documented']=='y'),sum(1 for x in r if x['sha256_if_listed']))
for d in sorted(set(x['device'] for x in r)):
 s=[x for x in r if x['device']==d]
 print(d,len(s),sum(int(x['size_bytes']) for x in s),len(set(x['filename'] for x in s)),len(set(x['md5_db'] for x in s)),dict(collections.Counter(x['blob_family'] for x in s)))
for f in sorted(set(x['blob_family'] for x in r)):
 s=[x for x in r if x['blob_family']==f]
 print(f,len(s),sum(int(x['size_bytes']) for x in s),len(set(x['filename'] for x in s)),len(set(x['md5_db'] for x in s)),dict(collections.Counter(x['db_type'] for x in s)))
"
```

→ `967 4 2031090266`, then `0 0 0`, then four device lines:

| device | rows | bytes | filenames | distinct md5 | families |
|---|---:|---:|---:|---:|---|
| Defy_2021 | 226 | 562,085,430 | 226 | 215 | boot 9, bt 11, tz 5, other 53, modem 43, gpu 14, cdsp 11, wifi 41, adsp 39 |
| Moto_G30 | 232 | 457,752,331 | 232 | 218 | boot 8, bt 11, tz 5, other 57, modem 43, cdsp 12, gpu 14, wifi 45, adsp 37 |
| Moto_G_Power | 222 | 560,367,829 | 222 | 211 | boot 9, bt 11, tz 5, other 41, modem 43, gpu 23, cdsp 11, wifi 40, adsp 39 |
| Pro_1X | 287 | 450,884,676 | 287 | 262 | boot 9, bt 11, tz 43, other 75, cdsp 12, modem 32, gpu 2, adsp 66, wifi 37 |

Then nine family lines:

| family | rows | bytes | filenames | distinct md5 | db_type |
|---|---:|---:|---:|---:|---|
| adsp | 181 | 70,641,059 | 69 | 143 | `MODEM` 181 |
| boot | 35 | 817,082,368 | 9 | 35 | `UEFIBOOT` 8, `BOOT` 7, `DTB` 4, `ELF64` 12, `AVB` 4 |
| bt | 44 | 6,575,108 | 11 | 20 | `BLUETOOTH` 8, `UNKNOWN` 36 |
| cdsp | 46 | 11,935,936 | 13 | 33 | `UNKNOWN` 4, `COMPUTE` 42 |
| gpu | 53 | 10,748,798 | 23 | 45 | `UNKNOWN` 34, `ELF64` 15, `GPU` 4 |
| modem | 161 | 925,990,043 | 45 | 119 | `UNKNOWN` 11, `CELL_WIFI_GPS_BLUETOOTH` 4, `ELF64` 8, `CELL` 138 |
| other | 226 | 153,339,116 | 128 | 152 | `UNKNOWN` 174, `ELF64` 34, `CODEC` 6, `AUDIOAMP` 12 |
| tz | 58 | 30,486,374 | 43 | 58 | `BOOT` 4, `UNKNOWN` 10, `SECUREBOOT` 4, `SECURITY` 20, `ELF64` 3, `FINGERPRINT` 9, `DRM` 8 |
| wifi | 163 | 4,291,464 | 46 | 47 | `WIFI` 27, `WIFI_BLUETOOTH` 136 |

Names, rows and builds differ: e.g. adsp has 181 rows but 69 filenames and 143 md5s; wifi has 163 rows but 46 filenames and 47 md5s [F]. `db_type` strings are DB labels, not ISA or function proofs [N].

## Reproduce 2 — mainline CPU and bindings

```bash
gh api repos/torvalds/linux/contents/arch/arm64/boot/dts/qcom/sm6115.dtsi --jq '.size,.sha'
gh api repos/torvalds/linux/contents/arch/arm64/boot/dts/qcom/sm6115.dtsi --jq .content | base64 -d > /tmp/sm6115.dtsi
python3 -I -c "
import re
t=open('/tmp/sm6115.dtsi',encoding='utf-8').read()
print('bytes',len(t.encode()),'lines',len(t.splitlines()))
for key in ['arm,cortex-a73','arm,cortex-a53','qcom,kryo','qcom,scm-sm6115','qcom,sm6115-adsp-pas','qcom,sm6115-cdsp-pas','qcom,sm6115-aoss-qmp','qcom,pcie-sm6115','capacity-dmips-mhz','dynamic-power-coefficient']:
 print(key,t.count(key))
for m in re.finditer(r'compatible = \"([^\"]*(?:cortex|kryo)[^\"]*)\"',t): print(t[:m.start()].count(chr(10))+1,m.group(1))
"
gh api repos/torvalds/linux/contents/include/dt-bindings/arm/qcom,ids.h --jq .content | base64 -d | grep -n 'QCOM_ID_SM6115'
```

→ DT size/SHA `83985` / `0f2af8abacc3a09b342e791e1f5757c0f0d329ae`, 3,535 lines; `arm,cortex-a73 0`, `arm,cortex-a53 0`, `qcom,kryo 8`, `qcom,scm-sm6115 1`, `qcom,sm6115-adsp-pas 1`, `qcom,sm6115-cdsp-pas 1`, `qcom,sm6115-aoss-qmp 0`, `qcom,pcie-sm6115 0`, `capacity-dmips-mhz 8`, `dynamic-power-coefficient 8`; `qcom,kryo260` at lines 49/68/82/96/110/129/143/157; `qcom,ids.h:226` `QCOM_ID_SM6115 444` [F external]. Mainline therefore describes the cores with a Qualified part name rather than ARM Cortex names; no Kryo-265-to-Cortex mapping is inferred from the DT alone [I].

## Reproduce 3 — published identity

```bash
gh api repos/LineageOS/lineage_wiki/contents/_data/devices/bathena.yml --jq .content | base64 -d | nl -ba | sed -n '11,15p;18p;22p;24p;32p;35p;38p'
```

→ wiki lines 11/12/13/14/18/22/24/32/35/38: `codename: bathena`, `cpu: Kryo 265`, `cpu_cores: '8'`, `cpu_freq: 4 x 2.0 GHz & 4 x 1.8 GHz`, `gpu: Qualcomm Adreno 610`, kernel `android_kernel_motorola_sm6225` 4.19, `models: [XT2083-8, XT2083-9]`, `release: 2021-06`, `soc: Qualcomm SM6115 Snapdragon 662`, `type: phone` [F external]. These clocks are published metadata, not disassembly [I].

## Honest negatives and open boundaries

- No payload was fetched or parsed; no instruction-level proof, ISA value, build ID or container layout is established [N].
- `isa_identified` is empty, `interface_documented=n` and `sha256_if_listed` is empty for all 967 rows [F]/[N].
- `qcom,kryo260` is a DT compatible string, not an instruction set; the wiki's `Kryo 265` label is not asserted to be identical to it [I].
- **0** `qcom,sm6115-aoss-qmp` and **0** `qcom,pcie-sm6115` in `sm6115.dtsi`; no boot-chain or PCIe claim is made from those strings [N].
- The four devices' per-family notes own their container/blob-level findings; none are re-derived here [F cited].
- **[OPEN]** Full boot-chain and TrustZone region mapping for all four devices would require the device notes' sources and vendor DTs; this package only records the PAS/SCM bindings it can prove.

## Rule 1 note for the lead

Keep the 967 matrix rows / 2,031,090,266 B separate from any `count.csv`/`sizes.csv` or public-tree blob counts. Do not infer that all four SM6115 devices share one CPU build just because the family counts rhyme; rows, filenames and md5s differ per device. The mainline ID is 444 and the `-AC` distinction does not apply here.
