# Qualcomm SM8350-AC Snapdragon 888+ — CPU/SoC delta: the -AC slice, 888+ clocks and mainline boundaries

Issue #860. Evidence classes: **[F]** command output / **[I]** inference / **[H]** hypothesis / **[N]** negative / **[OPEN]** unresolved. Analysis date 2026-11-30. Analyst: OC-3. Every number in this note was produced by a command below or by a cited first-party source with access date 2026-11-30. **No payload was fetched, parsed or committed**; all corpus statements are matrix metadata.

## Prior art — cited, never re-derived

- `research/soc/Qualcomm-SM8350-Snapdragon-888-cpu.md` (#859) owns the non-AC CPU core-ID work: three MIDRs, vendor `lahaina.dtsi`, CPUCP and errata scope. [F cited]
- `research/soc/Qualcomm-SM8350-Snapdragon-888-soc.md` (#823) owns the non-AC SoC package: boot chain, TrustZone, firmware census and mainline/postmarketOS status; §9.1–9.3 records `-AC` as 651 rows / 1 device and as a distinct part number. [F cited]
- `research/soc/Qualcomm-SM8350-Snapdragon-888-gpu.md`, `research/soc/Qualcomm-SM7250-Snapdragon-765G-gpu.md` §2.1, `research/fleet/wifi-wpss.md` §7, `docs/devices/motorola/Moto_G200/*` and `docs/devices/motorola/Edge_30_Fusion/*` are cited for the `tundra` relabel, `-AC` distinction and device-level facts. [F cited]
- Public sources fetched 2026-11-30: LineageOS wiki `_data/devices/xpeng_variant1.yml`; `torvalds/linux` `arch/arm64/boot/dts/qcom/sm8350.dtsi` (117,937 B, sha `55b32050ce9c88e3532221f621a9f17d043470d3`) and `include/dt-bindings/arm/qcom,ids.h` (10,143 B, sha `1352970275803b6f3a0093305c38a73698823a34`). [F external]

## Verdict

The SM8350-AC slice is a **651-row / 833,798,522-B** corpus slice with **one device**, `Moto_G200` / `xpeng` [F]. Its published hardware identity is Snapdragon 888+ (`SM8350-AC`), **Kryo 680**, **8 cores**, **1×3.0 GHz + 2×2.42 GHz + 4×1.8 GHz**, Adreno 660, model XT2175-1, `type: phone` [F external]. That 1+2+4 clock schedule is the 888+ distinction available from the cited wiki; this note does **not** claim separate CPU microarchitecture from SM8350 [I]. Mainline describes the same eight cores with real ARM compatibles — 4×`arm,cortex-a55`, 3×`arm,cortex-a78`, 1×`arm,cortex-x1` — and has **no** `QCOM_ID_SM8350_AC` [F external]. The corpus has **0** rows with `isa_identified` set and **0** with `interface_documented=y`, so instruction-level proof is not obtained from the corpus [N].

## Reproduce 1 — the exact -AC slice

```bash
python3 -I -c "
import csv,collections
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['soc']=='Qualcomm SM8350-AC Snapdragon 888+']
print(len(r),len(set(x['device'] for x in r)),sum(int(x['size_bytes']) for x in r))
print(sorted(set(x['device'] for x in r)))
print(sum(1 for x in r if x['isa_identified']),sum(1 for x in r if x['interface_documented']=='y'),sum(1 for x in r if x['sha256_if_listed']))
for f in sorted(set(x['blob_family'] for x in r)):
 s=[x for x in r if x['blob_family']==f]
 print(f,len(s),sum(int(x['size_bytes']) for x in s),len(set(x['filename'] for x in s)),len(set(x['md5_db'] for x in s)),dict(collections.Counter(x['db_path'] for x in s)),dict(collections.Counter(x['db_type'] for x in s)))
"
```

→ `651 1 833798522`, then `['Moto_G200']`, then `0 0 0`, then nine family lines:

| family | rows | bytes | filenames | distinct md5 | paths | db_type |
|---|---:|---:|---:|---:|---|---|
| adsp | 35 | 24,103,809 | 35 | 35 | `motorola/xpeng/vendor/lib/rfsa/adsp` 6, `motorola/xpeng/modem/image` 29 | `MODEM` 35 |
| boot | 10 | 133,468,160 | 10 | 10 | `motorola/xpeng/radio` 10 | `UEFIBOOT` 2, `UNKNOWN` 2, `BOOT` 1, `DTB` 1, `ELF64` 3, `AVB` 1 |
| bt | 1 | 1,048,576 | 1 | 1 | `motorola/xpeng/radio` 1 | `BLUETOOTH` 1 |
| cdsp | 18 | 5,993,435 | 18 | 18 | `motorola/xpeng/modem/image` 18 | `UNKNOWN` 1, `COMPUTE` 17 |
| gpu | 28 | 5,636,110 | 28 | 28 | `motorola/xpeng/vendor/gpu/kbc` 1, `motorola/xpeng/modem/image` 24, `motorola/xpeng/vendor/firmware` 3 | `UNKNOWN` 17, `ELF64` 7, `GPU` 2, `AUDIO` 2 |
| modem | 38 | 522,180,599 | 38 | 38 | `motorola/xpeng/radio` 2, `motorola/xpeng/modem/image` 36 | `UNKNOWN` 3, `CELL_WIFI_GPS_BLUETOOTH` 1, `ELF64` 2, `CELL` 32 |
| other | 238 | 103,109,080 | 236 | 187 | `motorola/xpeng/radio` 3, `motorola/xpeng/vendor/firmware` 11, `motorola/xpeng/vendor/etc/camera` 3, `motorola/xpeng/modem/image` 163, `motorola/xpeng/bluetooth/image` 57, `motorola/xpeng/vendor/gpu/kbc` 1 | `UNKNOWN` 178, `ELF64` 46, `FIRMWARE6` 1, `CODEC` 5, `FINGERPRINT` 8 |
| tz | 95 | 19,925,363 | 95 | 95 | `motorola/xpeng/radio` 5, `motorola/xpeng/modem/image` 90 | `UNKNOWN` 23, `BOOT` 1, `SECUREBOOT` 1, `SECURITY` 17, `ELF64` 13, `DRM` 32, `CERT` 8 |
| wifi | 188 | 18,333,390 | 188 | 187 | `motorola/xpeng/vendor/etc/wifi` 2, `motorola/xpeng/modem/image` 186 | `WIFI` 102, `WIFI_BLUETOOTH` 86 |

These are metadata counts, not proof of a CPU or a container format. `db_type` values are DB tags; `MODEM` on adsp rows and `AUDIO` on two gpu rows are labels, not ISA or functional proofs [N]. The `other` family has 238 rows but only 236 distinct filenames and 187 distinct md5s; rows, names and builds are different namespaces [F].

## Reproduce 2 — inventory and wiki identity

```bash
nl -ba upstream-contribution/blob-database/device-inventory.csv | sed -n '85p'
gh api repos/LineageOS/lineage_wiki/contents/_data/devices/xpeng_variant1.yml --jq .content | base64 -d | nl -ba | sed -n '12,15p;19p;25p;33p;35p;38p'
```

→ inventory line 85 reports `motorola,Moto_G200,xpeng,Qualcomm SM8350-AC Snapdragon 888+,...,651,833798522,y,fails,...,y,42,y,651,833798522,y,P3,...` [F]; wiki lines 12/13/14/15/19/25/33/35/38 report `codename: xpeng`, `cpu: Kryo 680`, `cpu_cores: '8'`, `cpu_freq: 1 x 3.0 GHz + 2 x 2.42 GHz & 4 x 1.8 GHz`, `gpu: Qualcomm Adreno 660`, `models: [XT2175-1]`, `release: 2021-11`, `soc: Qualcomm SM8350-AC Snapdragon 888+`, `type: phone` [F external]. The inventory's 651 rows / 833,798,522 B agree with the matrix slice; its 42 count.csv rows are a separate namespace [F].

## Reproduce 3 — mainline CPU and SoC-ID boundaries

```bash
gh api repos/torvalds/linux/contents/arch/arm64/boot/dts/qcom/sm8350.dtsi --jq '.size,.sha'
gh api repos/torvalds/linux/contents/arch/arm64/boot/dts/qcom/sm8350.dtsi --jq .content | base64 -d > /tmp/sm8350.dtsi
python3 -I -c "
import re
t=open('/tmp/sm8350.dtsi',encoding='utf-8').read()
print('bytes',len(t.encode()),'lines',len(t.splitlines()))
for m in re.finditer(r'compatible = \"(arm,cortex-[^\"]+)\"',t): print(t[:m.start()].count(chr(10))+1,m.group(1))
print('qcom,kryo',t.count('qcom,kryo'),'capacity',t.count('capacity-dmips-mhz'),'dynpower',t.count('dynamic-power-coefficient'))
print('freq-domain',len(re.findall(r'qcom,freq-domain',t)),'scm',t.count('qcom,scm-sm8350'),'aoss',t.count('qcom,sm8350-aoss-qmp'),'pcie',t.count('qcom,pcie-sm8350'))
"
gh api repos/torvalds/linux/contents/include/dt-bindings/arm/qcom,ids.h --jq .content | base64 -d | grep -n 'QCOM_ID_SM8350\|QCOM_ID_SM8350_AC'
```

→ DT size/SHA `117937` / `55b32050ce9c88e3532221f621a9f17d043470d3`; 4,634 lines; CPU compatible lines `59,83,102,121` A55, `140,159,178` A78, `197` X1; PMU lines `309,314,319`; `qcom,kryo 0 capacity 0 dynpower 0`; `freq-domain 8 scm 1 aoss 1 pcie 2`; `qcom,ids.h:223` defines `QCOM_ID_SM8350 439` and prints **no** `QCOM_ID_SM8350_AC` line [F external]. The DT's 4/3/1 core split matches the 888+ wiki clock schedule only at the cluster-shape level; the wiki's 1/2/4 numbers are clock bins, not a second topology [I].

## Reproduce 4 — TrustZone/boot slice names

```bash
python3 -I -c "
import csv,collections
r=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['soc']=='Qualcomm SM8350-AC Snapdragon 888+' and x['blob_family'] in ('boot','tz')]
print('rows',len(r),'bytes',sum(int(x['size_bytes']) for x in r))
print('stems',collections.Counter(x['filename'].rsplit('.',1)[0] for x in r).most_common(12))
for x in r:
 if x['filename'] in ('tz.img','hyp.img','keymaster.img','uefisecapp.img','xbl.img','abl.img'):
  print(x['blob_family'],x['filename'],x['size_bytes'],x['db_type'],x['db_path'],x['md5_db'])
"
```

→ `rows 105 bytes 153393523`; the two most common stem counts are ten stems at 9 rows each (`featenabler`, `loadalgota64`, `winsecap`, `smplap32`, `smplap64`, `dxhdcp2`, `hdcp1`, `hdcp2p2`, `hdcpsrm`, `sp_license`) and the one-row stems `abl`, `xbl` [F]. Named anchors: `abl.img` 339,968 B and `xbl.img` 5,242,880 B are both `UEFIBOOT`; `tz.img` 4,194,304 B `BOOT`, `hyp.img` 8,388,608 B `SECUREBOOT` subfamily `hyp`, `keymaster.img` 524,288 B `SECURITY`, `uefisecapp.img` 2,097,152 B `UNKNOWN`, all in `motorola/xpeng/radio` [F]. These are names and sizes only; no MBN/ELF container is opened and no TrustZone applet is identified [N].

## Honest negatives and open boundaries

- No proprietary payload was fetched or parsed; no instruction-level proof, ISA value, build ID or container layout is established here [N].
- `isa_identified` is empty and `interface_documented=n` on all 651 rows; `sha256_if_listed` is empty on all 651 [F]/[N].
- The wiki CPU clock schedule is first-party published metadata, not a disassembly; the prime is described as 3.0 GHz but its microarchitecture is not proven here [I].
- Mainline has `sm8350.dtsi` and the real ARM core names, but no `QCOM_ID_SM8350_AC`; `-AC` remains a matrix/wiki label with no distinct mainline SoC ID [F external].
- Prior work owns the non-AC MIDR arithmetic, the full vendor `lahaina.dtsi` comparison, boot-chain/TZ region census and postmarketOS status; none is re-derived or updated here [F cited].
- **[OPEN]** Whether the 888+ silicon differs in anything beyond clocks and binning is not resolved by matrix metadata or by the public DT; instruction-level captures would be required.

## Rule 1 note for the lead

Keep three namespaces distinct: 651 matrix rows / 833,798,522 B for the `-AC` label, 42 count.csv rows for `Moto_G200`, and the 3,113 public-tree blobs already reported in the device notes. Do not merge `SM8350` and `SM8350-AC` into one SoC count: prior art records them as distinct part numbers and mainline has only ID 439 [F cited].
