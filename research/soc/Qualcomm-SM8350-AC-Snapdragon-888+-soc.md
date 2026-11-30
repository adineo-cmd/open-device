# Qualcomm SM8350-AC Snapdragon 888+ — SoC package: 651-row `xpeng` slice, PAS/zap contract, firmware census and mainline boundaries

Issue #824. Evidence classes: **[F]** command output / **[I]** inference / **[H]** hypothesis / **[N]** negative / **[OPEN]** unresolved. Analysis date 2026-11-30. Analyst: OC-3. Every number below was produced by a command in this note or by a cited first-party source with access date 2026-11-30. No payload was fetched, parsed or committed; corpus statements are matrix metadata only.

## Prior art — cited, never re-derived

- `research/soc/Qualcomm-SM8350-Snapdragon-888-soc.md` (#823) owns the non-AC SoC package: boot chain, TrustZone layout, split-PIL census, and linux-firmware WHENCE `qcom/sm8350/` = exactly 1 `Link: qcom/sm8350/a660_zap.mbn -> ../qcm6490/a660_zap.mbn` (§6.2, 2026-11-22). [F cited]
- `research/soc/Qualcomm-SM8350-AC-Snapdragon-888+-cpu.md` (#860) owns the -AC CPU delta: 651-row slice, 888+ clocks, `QCOM_ID_SM8350 = 439` / no `QCOM_ID_SM8350_AC`, and boot/TZ named anchors. [F cited]
- `docs/devices/motorola/Moto_G200/{adsp,boot,bt,cdsp,gpu,modem,other,tz,wifi}.md` own per-family device evidence. `cdsp.md` proves the b00-b15 complete run at e_phnum 17. [F cited]
- `docs/devices/motorola/Moto_G200/*` and LineageOS wiki `xpeng_variant1.yml` own device identity. [F cited]

This note is the -AC **SoC package** delta: PAS firmware-name contract, A660 zap catalog split, the 651-row family census including the 179-row `bdwlan.eNN` wifi split, the 32-row b00 ELF size-law ambiguity, and mainline/linux-firmware/pmaports negatives.

## 1. Verdict

The `Qualcomm SM8350-AC Snapdragon 888+` matrix slice is 651 rows / 649 filenames / 599 distinct md5 / 833,798,522 B / 1 device (`Moto_G200`) `[F]`. It is a separate SoC part from non-AC SM8350 (693 rows / 2 devices); 508 filenames are shared, 121 are byte-identical by any shared md5, 141 are AC-only `[F]`. Mainline `sm8350.dtsi` exposes four PAS remoteprocs (`qcom,sm8350-adsp-pas`, `-mpss-pas`, `-slpi-pas`, `-cdsp-pas`) whose driver defaults request `adsp.mdt`, `modem.mdt`, `slpi.mdt`, `cdsp.mdt` — all four present in the corpus — while `wcnss.mdt` is absent `[F]`. No `sm8350` or `xpeng` board DT is in mainline; no `qcom/sm8350` linux-firmware dir exists locally; postmarketOS has `soc-qcom-sm8350` / `linux-postmarketos-qcom-sm8350` (5.16.0_rc1 fork) but no `device-motorola-xpeng` package (`xpeng` search count 0, `soc-qcom-sm8350` consumed by `device-oneplus-lemonade` only) `[F]`. The 32 b00 rows fit 52+20n (20), 52+32n (17), 64+56n (15) with 20 ambiguous and 0 unfittable — a size law alone cannot classify ELF class `[F]`.

## 2. Reproduce 1 — slice census, family profile, AC vs non-AC

```sh
python3 -I - <<'PY'
import csv,collections
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
ac=[x for x in rows if x['soc']=='Qualcomm SM8350-AC Snapdragon 888+']
na=[x for x in rows if x['soc']=='Qualcomm SM8350 Snapdragon 888']
print(len(ac),len({x['filename'] for x in ac}),len({x['device'] for x in ac}),sum(int(x['size_bytes']) for x in ac),len({x['md5_db'] for x in ac}))
print(sorted({x['device'] for x in ac}))
print(sum(bool(x['isa_identified']) for x in ac),sum(x['interface_documented']=='y' for x in ac),sum(bool(x['sha256_if_listed']) for x in ac))
for f in sorted({x['blob_family'] for x in ac}):
 s=[x for x in ac if x['blob_family']==f]
 print(f,len(s),sum(int(x['size_bytes']) for x in s),len({x['filename'] for x in s}),len({x['md5_db'] for x in s}),dict(collections.Counter(x['db_path'] for x in s)),dict(collections.Counter(x['db_type'] for x in s)))
acm={(x['filename'],x['md5_db']) for x in ac}; nam={(x['filename'],x['md5_db']) for x in na}
shared={f for f,_ in acm}&{f for f,_ in nam}
ident=[f for f in shared if {m for fn,m in acm if fn==f}&{m for fn,m in nam if fn==f}]
print('NA',len(na),sorted({x['device'] for x in na}),sum(int(x['size_bytes']) for x in na))
print('shared_names',len(shared),'identical_any_md5',len(ident),'ac_only',len({x['filename'] for x in ac}-{x['filename'] for x in na}),'na_only',len({x['filename'] for x in na}-{x['filename'] for x in ac}))
PY
```

Output (2026-11-30):

```
651 649 1 833798522 599
['Moto_G200']
0 0 0
adsp 35 24103809 35 35 {'motorola/xpeng/vendor/lib/rfsa/adsp': 6, 'motorola/xpeng/modem/image': 29} {'MODEM': 35}
boot 10 133468160 10 10 {'motorola/xpeng/radio': 10} {'UEFIBOOT': 2, 'UNKNOWN': 2, 'BOOT': 1, 'DTB': 1, 'ELF64': 3, 'AVB': 1}
bt 1 1048576 1 1 {'motorola/xpeng/radio': 1} {'BLUETOOTH': 1}
cdsp 18 5993435 18 18 {'motorola/xpeng/modem/image': 18} {'UNKNOWN': 1, 'COMPUTE': 17}
gpu 28 5636110 28 28 {'motorola/xpeng/vendor/gpu/kbc': 1, 'motorola/xpeng/modem/image': 24, 'motorola/xpeng/vendor/firmware': 3} {'UNKNOWN': 17, 'ELF64': 7, 'GPU': 2, 'AUDIO': 2}
modem 38 522180599 38 38 {'motorola/xpeng/radio': 2, 'motorola/xpeng/modem/image': 36} {'UNKNOWN': 3, 'CELL_WIFI_GPS_BLUETOOTH': 1, 'ELF64': 2, 'CELL': 32}
other 238 103109080 236 187 {'motorola/xpeng/radio': 3, 'motorola/xpeng/vendor/firmware': 11, 'motorola/xpeng/vendor/etc/camera': 3, 'motorola/xpeng/modem/image': 163, 'motorola/xpeng/bluetooth/image': 57, 'motorola/xpeng/vendor/gpu/kbc': 1} {'UNKNOWN': 178, 'ELF64': 46, 'FIRMWARE6': 1, 'CODEC': 5, 'FINGERPRINT': 8}
tz 95 19925363 95 95 {'motorola/xpeng/radio': 5, 'motorola/xpeng/modem/image': 90} {'UNKNOWN': 23, 'BOOT': 1, 'SECUREBOOT': 1, 'SECURITY': 17, 'ELF64': 13, 'DRM': 32, 'CERT': 8}
wifi 188 18333390 188 187 {'motorola/xpeng/vendor/etc/wifi': 2, 'motorola/xpeng/modem/image': 186} {'WIFI': 102, 'WIFI_BLUETOOTH': 86}
NA 693 ['OnePlus_9_Pro', 'Xperia_5_III'] 886208933
shared_names 508 identical_any_md5 121 ac_only 141 na_only 143
```

`db_type` is a DB label, not a format/ISA/function classifier `[F]`: two `gpu` rows are labeled `AUDIO` (`a660_gmu.bin` 55,256 B, `a660_sqe.fw` 40,496 B); `tz.img` is labeled `BOOT`; `adsp` rows are labeled `MODEM`. The `gpu` family also contains 17 `UNKNOWN` and 7 `ELF64` rows (including `egtzappf`/`fpctzapp`/`a660_zap` split segments and kbc) — a `blob_family` label artifact, not a GPU-ISA claim `[F]`.

## 3. Reproduce 2 — boot/TZ anchors and the 179-row bdwlan wifi split

```sh
python3 -I - <<'PY'
import csv,collections,re
rows=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
ac=[x for x in rows if x['soc']=='Qualcomm SM8350-AC Snapdragon 888+']
boot=[x for x in ac if x['blob_family']=='boot']
for x in sorted(boot,key=lambda y:-int(y['size_bytes'])):
    print('boot',x['filename'],x['size_bytes'],x['db_type'])
tz=[x for x in ac if x['blob_family']=='tz']
print('tz_rows',len(tz),'tz_bytes',sum(int(x['size_bytes']) for x in tz),'tz_stems',len({x['filename'].rsplit('.',1)[0] for x in tz}),'tz_sig',sum(1 for x in tz if x['filename'].endswith('.sig')))
print('tz_stem_top',collections.Counter(x['filename'].rsplit('.',1)[0] for x in tz).most_common(10))
print('tz_imgs',[(x['filename'],x['size_bytes'],x['db_type']) for x in tz if x['filename'].endswith('.img')])
wifi=[x for x in ac if x['blob_family']=='wifi']
bd=[x for x in wifi if re.match(r'^bdwlang?\.e[0-9a-f]{2}$',x['filename'])]
nb=[x for x in wifi if not re.match(r'^bdwlang?\.e[0-9a-f]{2}$',x['filename'])]
print('wifi',len(wifi),'bdwlan_eNN',len(bd),'other_wifi',len(nb))
print('bdwlan_stems',collections.Counter(x['filename'].rsplit('.',1)[0] for x in bd))
print('bdwlan_sizes',dict(collections.Counter(x['size_bytes'] for x in bd)))
for x in nb: print('wifi_other',x['filename'],x['size_bytes'],x['db_type'],x['db_path'])
PY
```

Output (2026-11-30):

```
boot boot.img 100663296 BOOT
boot dtbo.img 25165824 DTB
boot xbl.img 5242880 UEFIBOOT
boot cpucp.img 1048576 UNKNOWN
boot aop.img 524288 UNKNOWN
boot abl.img 339968 UEFIBOOT
boot xbl_config.img 262144 ELF64
boot shrm.img 131072 ELF64
boot qupfw.img 81920 ELF64
boot vbmeta.img 8192 AVB
tz_rows 95 tz_bytes 19925363 tz_stems 15 tz_sig 0
tz_stem_top [('featenabler', 9), ('loadalgota64', 9), ('winsecap', 9), ('smplap32', 9), ('smplap64', 9), ('dxhdcp2', 9), ('hdcp1', 9), ('hdcp2p2', 9), ('hdcpsrm', 9), ('sp_license', 9)]
tz_imgs [('devcfg.img', '131072', 'UNKNOWN'), ('uefisecapp.img', '2097152', 'UNKNOWN'), ('tz.img', '4194304', 'BOOT'), ('hyp.img', '8388608', 'SECUREBOOT'), ('keymaster.img', '524288', 'SECURITY')]
wifi 188 bdwlan_eNN 179 other_wifi 9
bdwlan_stems Counter({'bdwlan': 162, 'bdwlang': 17})
bdwlan_sizes {'59868': 162, '59872': 17}
wifi_other aoa_cldb_falcon.bin 839856 WIFI motorola/xpeng/vendor/etc/wifi
wifi_other aoa_cldb_swl14.bin 839856 WIFI motorola/xpeng/vendor/etc/wifi
wifi_other amss20.bin 5406720 WIFI_BLUETOOTH motorola/xpeng/modem/image
wifi_other m3.bin 266684 WIFI_BLUETOOTH motorola/xpeng/modem/image
wifi_other regdb.bin 24278 WIFI_BLUETOOTH motorola/xpeng/modem/image
wifi_other bdwlan.elf 59868 WIFI_BLUETOOTH motorola/xpeng/modem/image
wifi_other bdwlan.elf.tundra.epa 59908 WIFI_BLUETOOTH motorola/xpeng/modem/image
wifi_other bdwlan.elf.xpeng.epa 59908 WIFI_BLUETOOTH motorola/xpeng/modem/image
wifi_other bdwlang.elf 59872 WIFI_BLUETOOTH motorola/xpeng/modem/image
```

The 179 `eNN` rows are board-data segments under `motorola/xpeng/modem/image`, all `db_type=WIFI`: `bdwlan` 162 rows at 59,868 B and `bdwlang` 17 rows at 59,872 B `[F]`. They are not `.bNN` split-PIL segments and not ath11k `board-2.bin` `[I: name/form]`; their consumer is `[OPEN]`. The remaining 9 wifi rows include `aoa_cldb_*` (vendor/etc/wifi), `amss20.bin`/`m3.bin`/`regdb.bin`, and `bdwlan*.elf` plus `.epa` variants `[F]`.

## 4. Reproduce 3 — PAS remoteproc contract (mainline) vs corpus names

Source files (GitHub contents API, 2026-11-30):

| file | bytes | blob sha |
|---|---:|---|
| `arch/arm64/boot/dts/qcom/sm8350.dtsi` | 117,937 | `55b32050ce9c88e3532221f621a9f17d043470d3` |
| `drivers/remoteproc/qcom_q6v5_pas.c` | 52,404 | `e7dfad27e526331f1fb9debe9ef3294ed723b8fd` |

SM8350 PAS nodes in `sm8350.dtsi` `[F]`: `adsp: remoteproc@3000000` compatible `qcom,sm8350-adsp-pas` (line 1889-1890), `mpss: remoteproc@4080000` `qcom,sm8350-mpss-pas` (2225-2226), `slpi: remoteproc@5c00000` `qcom,sm8350-slpi-pas` (2267-2268), `cdsp: remoteproc@a300000` `qcom,sm8350-cdsp-pas` (2509-2510). No `firmware-name` property is present in `sm8350.dtsi` `[F]`.

`qcom_q6v5_pas.c` descriptor mapping `[F]`: `sm8350_adsp_resource` line 1198 `firmware_name = "adsp.mdt"`, `pas_id = 1`; `sm8350_cdsp_resource` line 1415 `"cdsp.mdt"`, `pas_id = 18`, `minidump_id = 7`; `sm8350-slpi-pas` match uses `sdm845_slpi_resource_init` (line 2063) whose firmware name is `"slpi.mdt"`, `pas_id = 12`; `sm8350-mpss-pas` uses `mpss_resource_init` (line 2064) whose firmware name is `"modem.mdt"`, `pas_id = 4`. `qcom_pas_probe` (line ~923-927) reads `firmware-name` from DT and overrides the descriptor default; if absent, descriptor `firmware_name` is used `[F]`.

```sh
python3 -I - <<'PY'
import csv
ac=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['soc']=='Qualcomm SM8350-AC Snapdragon 888+']
for n in ('adsp.mdt','cdsp.mdt','slpi.mdt','modem.mdt','adsp.b00','cdsp.b00','slpi.b00','modem.b00','wcnss.mdt','a660_zap.mdt','a660_zap.b00'):
    s=[x for x in ac if x['filename']==n]
    print(n,len(s),[(x['size_bytes'],x['blob_family'],x['db_path']) for x in s])
PY
```

Output (2026-11-30):

```
adsp.mdt 1 [('8780', 'adsp', 'motorola/xpeng/modem/image')]
cdsp.mdt 1 [('7980', 'cdsp', 'motorola/xpeng/modem/image')]
slpi.mdt 1 [('8620', 'other', 'motorola/xpeng/modem/image')]
modem.mdt 1 [('9020', 'modem', 'motorola/xpeng/modem/image')]
adsp.b00 1 [('916', 'adsp', 'motorola/xpeng/modem/image')]
cdsp.b00 1 [('596', 'cdsp', 'motorola/xpeng/modem/image')]
slpi.b00 1 [('852', 'other', 'motorola/xpeng/modem/image')]
modem.b00 1 [('1012', 'modem', 'motorola/xpeng/modem/image')]
wcnss.mdt 0 []
a660_zap.mdt 1 [('6860', 'gpu', 'motorola/xpeng/modem/image')]
a660_zap.b00 1 [('148', 'gpu', 'motorola/xpeng/modem/image')]
```

All four PAS default names exist in the corpus `[F]`. `wcnss.mdt` is absent (0 rows) `[F/N]`, consistent with SM8350 WiFi being WCN6855/PCIe plus board-data rather than wcnss remoteproc `[I]`. Presence in `modem/image` does not prove a mainline load path; mainline `request_firmware` resolves through `/lib/firmware` and the DT may override names `[F: driver behavior]`.

## 5. Reproduce 4 — A660 GPU zap/sqe/gmu contract

Source files (GitHub contents API, 2026-11-30):

| file | bytes | blob sha |
|---|---:|---|
| `drivers/gpu/drm/msm/adreno/a6xx_catalog.c` | 44,014 | `4ef2bd6e7ad26dc0f9c17adf30693e9370d27cfc` |
| `drivers/gpu/drm/msm/adreno/adreno_gpu.c` | 34,034 | `54f3374752317089ee91f13c1a6934fadc03e1db` |

`a6xx_catalog.c` contains three A660-family entries `[F]`: chip `0x06060001` rev 660 (`a660_sqe.fw`, `a660_gmu.bin`, `zapfw="a660_zap.mdt"`), chip `0x06060300` (`a660_sqe.fw`, `a663_gmu.bin`, **no zapfw**), chip `0x06030500` (`a660_sqe.fw`, `a660_gmu.bin`, `zapfw="a660_zap.mbn"`). `adreno_gpu.c` reads the zap node `firmware-name` DT property first; if absent it falls back to `adreno_request_fw()` with the catalog name (lines 82-103) `[F]`. `sm8350.dtsi` defines `gpu_zap_shader` with `memory-region = <&pil_gpu_mem>` and no `firmware-name` `[F]`.

```sh
python3 -I - <<'PY'
import csv,subprocess,os
ac=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['soc']=='Qualcomm SM8350-AC Snapdragon 888+']
for n in ('a660_gmu.bin','a660_sqe.fw','a663_gmu.bin'):
    s=[x for x in ac if x['filename']==n]
    print('corpus',n,[(x['size_bytes'],x['blob_family'],x['db_type']) for x in s])
for n in ('a660_gmu.bin.zst','a660_sqe.fw.zst'):
    p=f'/usr/lib/firmware/qcom/{n}'
    if os.path.exists(p):
        out=subprocess.check_output(['zstdcat',p])
        print('local',n.replace('.zst',''),len(out))
    else:
        print('local',n,'missing')
PY
```

Output (2026-11-30):

```
corpus a660_gmu.bin [('55256', 'gpu', 'AUDIO')]
corpus a660_sqe.fw [('40496', 'gpu', 'AUDIO')]
corpus a663_gmu.bin []
local a660_gmu.bin 55252
local a660_sqe.fw 43292
```

The -AC corpus carries `a660_gmu.bin`/`a660_sqe.fw` with sizes different from local linux-firmware builds (55,256 vs 55,252 B; 40,496 vs 43,292 B) `[F]`. `a663_gmu.bin` is absent from the corpus `[F/N]`. The zap split in the corpus is `a660_zap.mdt` + `a660_zap.b00/.b01/.b02` (four rows, `other`/`gpu` families) while the catalog uses `.mdt` or `.mbn` depending on chip-id; file extension alone does not prove loadability `[F/I]`.

## 6. Reproduce 5 — b00 ELF size-law census (ambiguity, not a classifier)

```sh
python3 -I - <<'PY'
import csv
ac=[x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x['soc']=='Qualcomm SM8350-AC Snapdragon 888+']
b00=[x for x in ac if x['filename'].endswith('.b00')]
laws=[('32@52+20n',52,20),('32@52+32n',52,32),('64@64+56n',64,56)]
print('b00_rows',len(b00))
for name,base,step in laws:
    s=[x for x in b00 if int(x['size_bytes'])>=base and (int(x['size_bytes'])-base)%step==0]
    print(name,'fits',len(s))
amb=[x for x in b00 if sum(int(x['size_bytes'])>=b and (int(x['size_bytes'])-b)%st==0 for _,b,st in laws)>1]
none=[x for x in b00 if not any(int(x['size_bytes'])>=b and (int(x['size_bytes'])-b)%st==0 for _,b,st in laws)]
print('multi_law',len(amb),'no_law',len(none))
for x in sorted(b00,key=lambda z:(z['blob_family'],z['filename'])):
    sz=int(x['size_bytes'])
    fits=[f"{n}:n={(sz-b)//st}" for n,b,st in laws if sz>=b and (sz-b)%st==0]
    print(x['blob_family'],x['filename'],sz,';'.join(fits))
PY
```

Output (2026-11-30):

```
b00_rows 32
32@52+20n fits 20
32@52+32n fits 17
64@64+56n fits 15
multi_law 20 no_law 0
adsp adsp.b00 916 32@52+32n:n=27
cdsp cdsp.b00 596 32@52+32n:n=17
gpu a660_zap.b00 148 32@52+32n:n=3
gpu egtzappf.b00 308 32@52+32n:n=8
gpu fpctzapp.b00 308 32@52+32n:n=8
modem ipa_fws.b00 212 32@52+20n:n=8;32@52+32n:n=5
modem modem.b00 1012 32@52+20n:n=48;32@52+32n:n=30
other eseservice.b00 512 32@52+20n:n=23;64@64+56n:n=8
other evass.b00 692 32@52+20n:n=32;32@52+32n:n=20
other evautil.b00 308 32@52+32n:n=8
other evautil64.b00 512 32@52+20n:n=23;64@64+56n:n=8
other fingerpr.b00 512 32@52+20n:n=23;64@64+56n:n=8
other goodixfp.b00 308 32@52+32n:n=8
other gpqese.b00 308 32@52+32n:n=8
other haventkn.b00 512 32@52+20n:n=23;64@64+56n:n=8
other identity_credential.b00 512 32@52+20n:n=23;64@64+56n:n=8
other mldapta.b00 512 32@52+20n:n=23;64@64+56n:n=8
other slpi.b00 852 32@52+20n:n=40;32@52+32n:n=25
other spss1p.b00 148 32@52+32n:n=3
other spss1t.b00 148 32@52+32n:n=3
other voicepri.b00 308 32@52+32n:n=8
other vpu20_4v.b00 692 32@52+20n:n=32;32@52+32n:n=20
tz dxhdcp2.b00 512 32@52+20n:n=23;64@64+56n:n=8
tz featenabler.b00 512 32@52+20n:n=23;64@64+56n:n=8
tz hdcp1.b00 512 32@52+20n:n=23;64@64+56n:n=8
tz hdcp2p2.b00 512 32@52+20n:n=23;64@64+56n:n=8
tz hdcpsrm.b00 512 32@52+20n:n=23;64@64+56n:n=8
tz loadalgota64.b00 512 32@52+20n:n=23;64@64+56n:n=8
tz smplap32.b00 308 32@52+32n:n=8
tz smplap64.b00 512 32@52+20n:n=23;64@64+56n:n=8
tz sp_license.b00 512 32@52+20n:n=23;64@64+56n:n=8
tz winsecap.b00 512 32@52+20n:n=23;64@64+56n:n=8
```

Size arithmetic is `[F]`. A size law alone cannot identify ELF class for 20/32 rows because they fit more than one law `[F]`. No row is unfittable by all three laws `[F]`. This is a slice-local arithmetic observation; do not generalise it as a universal MBN classifier and do not re-derive #823's non-AC b00 claims.

## 7. Mainline / linux-firmware / postmarketOS status

Mainline `sm8350` DT files (GitHub contents API, 2026-11-30): 7 files — `sm8350.dtsi`, `sm8350-hdk.dts`, `sm8350-mtp.dts`, `sm8350-microsoft-surface-duo2.dts`, `sm8350-sony-xperia-sagami.dtsi`, `-pdx214.dts`, `-pdx215.dts` `[F]`. No `xpeng`/`g200`/Motorola SM8350 board DT `[F/N]`. `sm8350.dtsi` has `gpu: gpu@3d00000` compatible `qcom,adreno-660.1, qcom,adreno` with `gpu_zap_shader` memory-region `&pil_gpu_mem` only `[F]`.

Linux-firmware: local `/usr/lib/firmware/qcom` has no `sm8350` or `xpeng` directory `[F/N]`. `a660_gmu.bin.zst`/`a660_sqe.fw.zst` exist at the qcom root with different uncompressed sizes than the corpus rows (§5) `[F]`. #823 §6.2 records `WHENCE` `qcom/sm8350/a660_zap.mbn -> ../qcm6490/a660_zap.mbn` as the sole sm8350 entry; cited, not re-derived.

PostmarketOS `mainlining/pmaports` (GitHub API, 2026-11-30): `device/testing/linux-postmarketos-qcom-sm8350/APKBUILD` exists (`pkgver=5.16.0_rc1`, `pkgrel=1`, upstream `https://github.com/ElRoberto538/linux`, `_commit=a0b805589392f9766c1a75bdf1e4eead6611a5ff`, `arch=aarch64`) `[F]`; `device/testing/soc-qcom-sm8350/APKBUILD` exists (`pkgver=5`, subpackage `nonfree-firmware` depends `pd-mapper pd-mapper-openrc tqftpserv tqftpserv-openrc msm-modem`) `[F]`. `search/code q=xpeng repo:mainlining/pmaports` total_count 0; `device-oneplus-lemonade` depends on `soc-qcom-sm8350` `[F/N]`. No `device-motorola-xpeng` package is present.

LineageOS wiki `_data/devices/xpeng_variant1.yml` (accessed 2026-11-30): codename `xpeng`, `soc: Qualcomm SM8350-AC Snapdragon 888+`, CPU Kryo 680 `1 x 3.0 GHz + 2 x 2.42 GHz & 4 x 1.8 GHz`, 8 cores, Adreno 660, `models: [XT2175-1]`, `release: 2021-11`, kernel `android_kernel_motorola_sm7325` 5.4, branches 20-24.0 `[F external]`.

## 8. Honest negatives and scope boundaries

- `[N]` No payload bytes fetched, decompressed, or committed for any matrix row. No opcode/ISA claim is made.
- `[N]` No `xpeng`/`g200`/Motorola SM8350 board DT in mainline qcom DT directory (2026-11-30 contents enumeration).
- `[N]` No `qcom/sm8350` or `qcom/xpeng` directory in local linux-firmware `/usr/lib/firmware/qcom`.
- `[N]` No `device-motorola-xpeng` package in `mainlining/pmaports`; `search/code xpeng repo:mainlining/pmaports` = 0.
- `[N]` `wcnss.mdt` absent from the -AC corpus (0 rows). `a663_gmu.bin` absent (0 rows).
- `[N]` `isa_identified` 0/651, `interface_documented=y` 0/651, `sha256_if_listed` 0/651.
- `[OPEN]` Consumer/runtime contract for the 179 uniform `bdwlan.eNN`/`bdwlang.eNN` wifi rows and the `.epa` variant triple (`bdwlan.elf.tundra.epa`, `bdwlan.elf.xpeng.epa`) is not identified by filename/size alone.
- `[OPEN]` Whether `a660_zap.mdt` in the corpus corresponds to the `0x06060001` catalog zapfw name or a different signed build cannot be proven without payload inspection.
- `[OPEN]` Mainline SM8350 GPU firmware selection for an xpeng board DT (if it existed) would require `firmware-name` because catalog `a660_zap.mdt` vs WHENCE `a660_zap.mbn` symlink naming differs.

## 9. Rule 1 correction for the lead

- Keep `Qualcomm SM8350-AC Snapdragon 888+` separate from `Qualcomm SM8350 Snapdragon 888`: different part numbers, 651 vs 693 rows, 1 vs 2 devices. Do not merge -AC counts into the non-AC SoC package or vice versa. [F]
- Do not treat the 32-row b00 size-law census as an ELF-class classifier: 20/32 rows fit more than one law. [F]
- `db_type` is a DB label: `gpu` rows labeled `AUDIO` and TZ-app split segments in `gpu`/`other` families are label/family artifacts, not ISA/function proof. [F]
- Count namespaces stay separate: 651 matrix rows / 649 filenames / 599 distinct md5 / 833,798,522 B are matrix facts; device-family note counts are per-family views and must not be swapped. [F]
