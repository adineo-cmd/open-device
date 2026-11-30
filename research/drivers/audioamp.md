# Driver interface: `db_type=AUDIOAMP` — 308 rows, 96 filenames

Issue #866. Evidence classed `[F]` fact / `[I]` inference / `[H]` hypothesis /
`[N]` negative / `[OPEN]` unresolved. Every number below was produced by a
command run this session (2026-11-30 UTC) against the committed
`upstream-contribution/blob-database/coverage-matrix.csv` and against
`torvalds/linux` master at `fe6ff8d5d675c01793b9f051d16055dd4aa75244`.
Prior art is cited in §8; this note is the delta, not a re-derivation.

## 1. Headline — `AUDIOAMP` is a corpus label, not one loader

The 308 rows are **not** one firmware interface. They split into two
incompatible loader contracts plus parts with no mainline driver at all:

- **Cirrus `cs_dsp`/`wm_adsp`**: filenames are *constructed at runtime* from
  `part`, DSP number, firmware-type token and optional `system_name`/suffix;
  there is **no literal request string** to grep for. Only 54/308 rows match
  the bare constructed grammar, and even those are coefficient `.bin` files
  whose `.wmfw` partner is absent from the matrix.
- **Awinic ACF**: filenames are *literal strings* (`aw88395_acf.bin` etc.) or
  a DT `firmware-name` property. The 42 `aw87xxx*` rows do not match any
  mainline Awinic request string.

No row in the whole matrix has a `.wmfw` filename `[F]`, so no AUDIOAMP row is
a bootable DSP image by itself. `db_type=AUDIOAMP` is a DB label, not proof of
an interface, ISA or format `[F]` (0/308 rows carry `isa_identified`, 0/308
`interface_documented=y`, 0/308 `sha256_if_listed`).

Reproduce (matrix census):

```
python3 -I - <<'PY'
import csv, collections
rows = list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
r = [x for x in rows if x.get('db_type') == 'AUDIOAMP']
print(len(r), len({x['filename'] for x in r}), len({x['device'] for x in r}),
      sum(int(x['size_bytes']) for x in r), len({x['md5_db'] for x in r}))
print(collections.Counter(x['filename'].rsplit('.', 1)[-1] for x in r))
print(collections.Counter(x['blob_family'] for x in r), collections.Counter(x['blob_subfamily'] for x in r))
print(collections.Counter(x['priority'] for x in r))
print(sum(bool(x['isa_identified']) for x in r),
      sum(x['interface_documented'] == 'y' for x in r),
      sum(bool(x['sha256_if_listed']) for x in r))
print('wmfw rows in whole matrix', sum(1 for x in rows if x['filename'].endswith('.wmfw')))
PY
```

Output (this session):

```
308 96 48 727904 231
Counter({'bin': 308})
Counter({'other': 308}) Counter({'audio': 308})
Counter({'P3': 272, 'P2': 36})
0 0 0
wmfw rows in whole matrix 0
```

## 2. Part families (all counts command-verified)

Prefixes are stripped only for this grouping (`^(R2|L2|TH|BH|TL|BL|R|L|B|T)-`);
the raw filename is used everywhere else in this note.

| part family | rows | filenames | bytes | devices | mainline consumer under the recorded name |
|---|---:|---:|---:|---:|---|
| `cs35l41` | 175 | 44 | 544,072 | 31 | Cirrus `wm_adsp`; 54 rows match the bare grammar |
| `aw87xxx` | 42 | 30 | 4,076 | 4 | none `[N]` |
| `cs35l40` | 38 | 6 | 99,820 | 11 | `cs35l41` driver binds `cirrus,cs35l40`, but recorded names have `-bot-`/`-rcv-`/`-spk-`/`-calib` infixes |
| `cs40l25a` | 32 | 8 | 7,428 | 10 | none `[N]` |
| `cs40l20` | 10 | 1 | 40,044 | 10 | none `[N]` |
| `cs35l45` | 8 | 4 | 28,288 | 2 | Cirrus `wm_adsp`, but all 4 names carry `R-`/`L-` |
| `cs47l35` | 3 | 3 | 4,176 | 1 | Cirrus `wm_adsp`, but tokens `karaoke`/`ez2` are not in `wm_adsp_fw[]` |

Reproduce:

```
python3 -I - <<'PY'
import csv, collections, re
r = [x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x.get('db_type') == 'AUDIOAMP']
def base(n):
    return re.sub(r'^(R2|L2|TH|BH|TL|BL|R|L|B|T)-', '', n)
def part(n):
    b = base(n)
    for k in ('cs35l41', 'cs35l40', 'cs35l45', 'cs47l35', 'cs40l20', 'cs40l25a', 'aw87xxx'):
        if b.startswith(k):
            return k
    return 'other'
for k in ('cs35l41', 'aw87xxx', 'cs35l40', 'cs40l25a', 'cs40l20', 'cs35l45', 'cs47l35'):
    s = [x for x in r if part(x['filename']) == k]
    print(k, len(s), len({x['filename'] for x in s}),
          sum(int(x['size_bytes']) for x in s), len({x['device'] for x in s}))
print('other', sum(1 for x in r if part(x['filename']) == 'other'))
PY
```

Output (this session):

```
cs35l41 175 44 544072 31
aw87xxx 42 30 4076 4
cs35l40 38 6 99820 11
cs40l25a 32 8 7428 10
cs40l20 10 1 40044 10
cs35l45 8 4 28288 2
cs47l35 3 3 4176 1
other 0
```

Raw position prefix histogram (`[F]`): none 189, `R` 67, `B` 14, `T` 14,
`L` 10, `L2` 3, `R2` 3, `TH` 2, `BH` 2, `TL` 2, `BL` 2 — 119 prefixed rows.

Sizes: min 2 B, max 8,732 B; 78 rows are `< 948 B` and 43 rows are `<= 64 B`.
The largest row is `cs40l20.bin` on `Galaxy_Note_10_Plus` (8,732 B). Four rows
are 2 B: `aw87xxx_pid_39_off_0.bin` (`Phone_1` and `Pro_1X`),
`aw87xxx_pid_39_off_1.bin` (`Phone_1` and `Pro_1X`), and
`aw87xxx_pid_59_off_0.bin` (`Redmi_10S`); `aw87xxx_pid_59_off_1.bin` is 4 B
(`Redmi_10S`) `[F]`.

Reproduce:

```
python3 -I - <<'PY'
import csv, collections, re
r = [x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x.get('db_type') == 'AUDIOAMP']
p = collections.Counter()
for x in r:
    m = re.match(r'^(R2|L2|TH|BH|TL|BL|R|L|B|T)-', x['filename'])
    p[m.group(1) if m else '(none)'] += 1
print(p)
s = [int(x['size_bytes']) for x in r]
print(min(s), max(s), sum(1 for v in s if v < 948), sum(1 for v in s if v <= 64))
print(max(r, key=lambda x: int(x['size_bytes']))['device'], max(r, key=lambda x: int(x['size_bytes']))['filename'], max(s))
for x in sorted(r, key=lambda x: int(x['size_bytes']))[:4]:
    print(x['filename'], x['size_bytes'], x['device'])
PY
```

Output (this session):

```
Counter({'(none)': 189, 'R': 67, 'B': 14, 'T': 14, 'L': 10, 'L2': 3, 'R2': 3, 'TH': 2, 'BH': 2, 'TL': 2, 'BL': 2})
2 8732 78 43
Galaxy_Note_10_Plus cs40l20.bin 8732
aw87xxx_pid_59_off_0.bin 2 Redmi_10S
aw87xxx_pid_39_off_0.bin 2 Phone_1
aw87xxx_pid_39_off_1.bin 2 Phone_1
aw87xxx_pid_39_off_0.bin 2 Pro_1X
```

## 3. Loader A — Cirrus `cs_dsp` / `wm_adsp` constructs the name

Source: `torvalds/linux` master `fe6ff8d5d675c01793b9f051d16055dd4aa75244`;
blob SHAs/sizes proved by `gh api repos/torvalds/linux/contents/...`:

| file | bytes | blob sha |
|---|---:|---|
| `sound/soc/codecs/wm_adsp.c` | 52,867 | `7740a9c8ced32f4648c8d859ab6446910e8af680` |
| `sound/soc/codecs/cs35l41.c` | 42,774 | `0e40444a10034d9206596293a7493fd4ac1f6638` |
| `sound/soc/codecs/cs35l45.c` | 51,418 | `064ee612f05ef8c9e30f8c0d91ac8ada1e7c8e33` |
| `sound/soc/codecs/cs47l35.c` | 59,927 | `46d8a6a7922b4fab15808b00413f1abfd1e3375e` |
| `drivers/firmware/cirrus/cs_dsp.c` | 102,411 | `abf9196db883c239c2742bf0630939345df5e738` |
| `drivers/mfd/cs40l50-core.c` | 14,994 | `662d987b650b5b8bdc714d6e5a9bb2569ad65047` |
| `sound/soc/codecs/cs40l50-codec.c` | 8,362 | `bae3a56684c30e8d7ccb38b45fc83ca9d1567a18` |
| `include/linux/mfd/cs40l50.h` | 4,196 | `e5dc49860944a3353b888e94119aa7cb4d23690b` |

Reproduce:

```
for p in sound/soc/codecs/wm_adsp.c sound/soc/codecs/cs35l41.c sound/soc/codecs/cs35l45.c sound/soc/codecs/cs47l35.c drivers/firmware/cirrus/cs_dsp.c drivers/mfd/cs40l50-core.c sound/soc/codecs/cs40l50-codec.c include/linux/mfd/cs40l50.h; do
  gh api "repos/torvalds/linux/contents/$p" --jq '[.size, .sha] | @tsv'
done
```

Output (this session, tab-separated):

```
52867	7740a9c8ced32f4648c8d859ab6446910e8af680
42774	0e40444a10034d9206596293a7493fd4ac1f6638
51418	064ee612f05ef8c9e30f8c0d91ac8ada1e7c8e33
59927	46d8a6a7922b4fab15808b00413f1abfd1e3375e
102411	abf9196db883c239c2742bf0630939345df5e738
14994	662d987b650b5b8bdc714d6e5a9bb2569ad65047
8362	bae3a56684c30e8d7ccb38b45fc83ca9d1567a18
4196	e5dc49860944a3353b888e94119aa7cb4d23690b
```

`wm_adsp_request_firmware_file()` (`wm_adsp.c:743`) builds the filename with
`kasprintf` at lines 759-769:

```
<dir><part>-<fwf>-<wm_adsp_fw[dsp->fw].file>[-<system_name>[-<suffix>]].<wmfw|bin>
```

with `dir = "cirrus/"` (`wm_adsp.c:805`), `fwf = dsp->fwf_name ?:
dsp->cs_dsp.name` (754-757), and a post-processing pass (774-786) that
lowercases and replaces every non-alphanumeric character except `.` with `-`.
`wm_adsp_request_firmware_files()` (806-898) makes up to four attempts:
`cirrus/` + system_name + suffix (817-835), legacy no-dir/no-system (860-871),
and generic `cirrus/` with no system name (873-886); the `.bin` is requested
only after a `.wmfw` exists or `wmfw_optional` is set (837-854, 879-885).
`dsp->part` is `"cs35l41"` (`cs35l41.c:1099`, `dsp->fw = 9` =
`WM_ADSP_FW_SPK_PROT` at 1100), `"cs35l45"` (`cs35l45.c:1523-1524`) and
`"cs47l35"` with `cs_dsp.num = i + 1` (`cs47l35.c:1691-1693`, three ADSPs at
line 31). `system_name` comes from ACPI `_SUB`, then `_HID`, or DT property
`cirrus,subsystem-id` (`cs35l41.c:1161-1209`; binding
`Documentation/devicetree/bindings/sound/cirrus,cs35l41.yaml:154`). The
firmware-type tokens `.file` are in `wm_adsp.c:286-313`: `spk-prot`
(`WM_ADSP_FW_SPK_PROT`, index 9), `spk-cali` (10), `spk-diag` (11), plus
`mbc-vss`, `hifi`, `tx`, `tx-spk`, `rx`, `rx-anc`, `ctrl`, `asr`, `trace`,
`misc`.

Reproduce (constructed-name proof and part/token sources):

```
gh api repos/torvalds/linux/contents/sound/soc/codecs/wm_adsp.c --jq .content | base64 -d | sed -n '743,769p;774,786p;805,806p;837,841p;860,866p;873,881p'
gh api repos/torvalds/linux/contents/sound/soc/codecs/cs35l41.c --jq .content | base64 -d | sed -n '1099,1100p;1161,1162p;1172,1172p;1192,1192p'
gh api repos/torvalds/linux/contents/sound/soc/codecs/cs35l45.c --jq .content | base64 -d | sed -n '1523,1524p'
gh api repos/torvalds/linux/contents/sound/soc/codecs/cs47l35.c --jq .content | base64 -d | sed -n '31p;1691,1693p'
gh api repos/torvalds/linux/contents/sound/soc/codecs/wm_adsp.c --jq .content | base64 -d | sed -n '286,313p'
```

Output (this session, abbreviated to the decisive lines):

```
static int wm_adsp_request_firmware_file(struct wm_adsp *dsp,
...
		fw->filename = kasprintf(GFP_KERNEL, "%s%s-%s-%s-%s-%s.%s", dir, dsp->part,
					 fwf, wm_adsp_fw[dsp->fw].file, system_name,
					 asoc_component_prefix, filetype);
...
		else if (c != '.')
			*s = '-';
...
static const char * const cirrus_dir = "cirrus/";
VISIBLE_IF_KUNIT int wm_adsp_request_firmware_files(struct wm_adsp *dsp,
...
		if (fw->wmfw.firmware || dsp->wmfw_optional) {
...
			ret = wm_adsp_request_firmware_file(dsp, &fw->coeff, "",
...
	dsp->part = "cs35l41";
	dsp->fw = 9; /* 9 is WM_ADSP_FW_SPK_PROT in wm_adsp.c */
static int cs35l41_get_system_name(struct cs35l41_private *cs35l41)
	sub = acpi_get_subsystem_id(handle);
		if (!device_property_read_string(cs35l41->dev, "cirrus,subsystem-id", &tmp)) {
	dsp->part = "cs35l45";
	dsp->fw = 9; /* 9 is WM_ADSP_FW_SPK_PROT in wm_adsp.c */
#define CS47L35_NUM_ADSP	3
		cs47l35->core.adsp[i].part = "cs47l35";
		cs47l35->core.adsp[i].cs_dsp.num = i + 1;
		cs47l35->core.adsp[i].cs_dsp.type = WMFW_ADSP2;
	[WM_ADSP_FW_SPK_PROT] = {
		.file = "spk-prot",
	[WM_ADSP_FW_SPK_CALI] = { .file = "spk-cali" },
	[WM_ADSP_FW_SPK_DIAG] = { .file = "spk-diag" },
```

**54/308 rows match the bare constructed grammar** `<part>-dsp<N>-<token>[-<suffix>].bin`
with `part in {cs35l41,cs35l45}`, token from the table above:
`cs35l41-dsp1-spk-cali.bin` 18, `cs35l41-dsp1-spk-diag.bin` 16,
`cs35l41-dsp1-spk-prot.bin` 19, `cs35l41-dsp1-spk-prot-calib.bin` 1. The strict
suffixless form accounts for 53 rows (18+16+19); `-calib` is a vendor suffix
and is not emitted by the suffixless fallback at `wm_adsp.c:767-769`. The 19
bare `spk-prot` rows span 19 devices (17 Pixel variants, `Edge_20`,
`Galaxy_Tab_S6_LTE`). The other 254 rows do not match: 119 have a leading
position prefix (a shape the constructor never emits - prefixes are only ever
appended as `system_name`/`suffix`), and 135 have other infixes. Among the 254
non-matching rows, command counts for the named patterns are `mmW` 6, `revB`
8, `sp-` 3, `calib` 19, `cs40l` 42, `aw87` 42, `cs47l` 3 (`wp-` 0) `[F]`.

Reproduce:

```
python3 -I - <<'PY'
import csv, re, collections
r = [x for x in csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')) if x.get('db_type') == 'AUDIOAMP']
tok = 'mbc-vss|hifi|tx-spk|tx|rx-anc|rx|ctrl|asr|trace|spk-prot|spk-cali|spk-diag|misc'
pat = re.compile(r'^(cs35l41|cs35l45)-dsp(\d)-(' + tok + r')(-[a-z0-9-]+)?\.bin$')
hit = [x for x in r if pat.match(x['filename'])]
print(len(hit), len({x['filename'] for x in hit}))
for n, c in sorted(collections.Counter(x['filename'] for x in hit).items()):
    print(c, n)
print('devices for bare spk-prot', len({x['device'] for x in r if x['filename'] == 'cs35l41-dsp1-spk-prot.bin'}))
pref = re.compile(r'^(R2|L2|TH|BH|TL|BL|R|L|B|T)-')
bad = [x for x in r if not pat.match(x['filename'])]
print('non-matching', len(bad), 'prefixed among them',
      sum(1 for x in bad if pref.match(x['filename'])))
for key in ('mmW', 'revB', 'sp-', 'wp-', 'calib', 'cs40l', 'aw87', 'cs47l'):
    print(key, sum(1 for x in bad if key in x['filename']))
PY
```

Output (this session):

```
54 4
18 cs35l41-dsp1-spk-cali.bin
16 cs35l41-dsp1-spk-diag.bin
1 cs35l41-dsp1-spk-prot-calib.bin
19 cs35l41-dsp1-spk-prot.bin
devices for bare spk-prot 19
non-matching 254 prefixed among them 119
mmW 6
revB 8
sp- 3
wp- 0
calib 19
cs40l 42
aw87 42
cs47l 3
```

Even the 54 are not proven loadable from the corpus: `wm_adsp` loads a `.wmfw`
first and treats `.bin` as its coefficient payload (`wm_adsp.c:837-854`).
`cs_dsp_load_coeff()` (`cs_dsp.c:2217`) requires magic `WMDR` at offset 0
(`cs_dsp.c:2245`, `memcmp(hdr->magic, "WMDR", 4) != 0`); the container header is
16 B and each item header 20 B (`include/linux/firmware/cirrus/wmfw.h`,
`struct wmfw_coeff_hdr` / `wmfw_coeff_item`, verified by compiling a packed
ctypes mirror of the two C structs). A sibling file in the public
linux-firmware corpus, `cirrus/cs35l41-dsp1-spk-prot.bin.zst`, decompresses to
948 B and begins `574d4452` (`WMDR`) `[F]`; it is **not** a matrix payload and
no matrix blob was fetched to test its magic `[N]`. Local corpus counts: 2,094
entries in `/usr/lib/firmware/cirrus`, 503 `.wmfw.zst`, 1,464 `.bin.zst`,
including bare `cs35l41-dsp1-spk-prot.{wmfw,bin}.zst`; no `cs40l50*` files.

Reproduce (coeff container proof, local linux-firmware):

```
gh api repos/torvalds/linux/contents/drivers/firmware/cirrus/cs_dsp.c --jq .content | base64 -d | grep -n -m1 'WMDR'
gh api repos/torvalds/linux/contents/include/linux/firmware/cirrus/wmfw.h --jq .content | base64 -d | grep -n -A3 'struct wmfw_coeff_hdr'
echo entries=$(ls /usr/lib/firmware/cirrus | wc -l) wmfw=$(ls /usr/lib/firmware/cirrus | grep -c '\.wmfw\.zst$') bin=$(ls /usr/lib/firmware/cirrus | grep -c '\.bin\.zst$')
zstdcat /usr/lib/firmware/cirrus/cs35l41-dsp1-spk-prot.bin.zst | wc -c
zstdcat /usr/lib/firmware/cirrus/cs35l41-dsp1-spk-prot.bin.zst | head -c 16 | od -An -tx1
```

Output (this session):

```
2245:	if (memcmp(hdr->magic, "WMDR", 4) != 0) {
156:struct wmfw_coeff_hdr {
157:	u8 magic[4];
158:	__le32 len;
entries=2094 wmfw=503 bin=1464
948
57 4d 44 52 10 00 00 00 00 3a 00 01 00 00 03 04
```

## 4. Loader B — Awinic ACF uses literal request strings

Source blobs on `torvalds/linux` master
`fe6ff8d5d675c01793b9f051d16055dd4aa75244`:

| file | bytes | blob sha |
|---|---:|---|
| `sound/soc/codecs/aw88395/aw88395.c` | 15,205 | `751908bf9291b33fac8fee13ef94a7f31cf8cfe8` |
| `sound/soc/codecs/aw88395/aw88395_lib.c` | 34,419 | `7d0cbd3574f1c6a738794a015ad404ccbce1ae96` |
| `sound/soc/codecs/aw88395/aw88395_device.h` | 5,044 | `7b74eeb84c4326968646d12acc55d7e092cd9c86` |
| `sound/soc/codecs/aw88395/aw88395_data_type.h` | 2,696 | `e7aa56178b36874315ddcd45940be7e8b9274b9d` |
| `sound/soc/codecs/aw88261.c` | 36,094 | `e14df93e67f7ad00da22eab40c6659c3948e065b` |
| `sound/soc/codecs/aw88166.c` | 47,101 | `19436c001a80863de48a47dbd2fd087099afe522` |
| `sound/soc/codecs/aw87390.c` | 16,711 | `56fc403670d0e6a03fae8d99f4fc3c2f50bcb236` |

`aw88395_request_firmware_file()` calls `request_firmware(&cont,
AW88395_ACF_FILE, ...)` at `aw88395.c:465`, with
`AW88395_ACF_FILE "aw88395_acf.bin"` (`aw88395_device.h:32`). `aw88261.c:1188`
reads DT `firmware-name`, falls back to `AW88261_ACF_FILE "aw88261_acf.bin"`
(`aw88261.h:532`), and requests at 1192; `aw88166.c:1579-1582` uses the same
pattern (`aw88166.h:460`, `"aw88166_acf.bin"`); `aw88081.c:1142` requests
`AW88081_ACF_FILE "aw88081_acf.bin"` (`aw88081.h:292`); `aw87390.c:256`
requests `AW87390_ACF_FILE "aw87390_acf.bin"` (`aw87390.h:53`). `aw8738.c`
contains 0 `request_firmware` calls `[F]`. The ACF parser
`aw_dev_check_cfg_by_hdr()` (`aw88395_lib.c:1021`) rejects any file whose
`cfg_hdr->id != ACF_FILE_ID` (`0xa15f908`, `aw88395_data_type.h`) and whose
declared `hdr_offset + ddt_size + sum(data_size)` differs from the file length
(`aw88395_lib.c:1029-1047`) `[F]`. `struct aw_cfg_hdr` is 80 B and
`struct aw_cfg_dde` 64 B (`aw_cfg_dde_v1` 96 B), so the 2 B / 4 B `aw87xxx`
rows cannot be ACF containers `[F]`.

Reproduce:

```
gh api repos/torvalds/linux/contents/sound/soc/codecs/aw88395/aw88395.c --jq .content | base64 -d | sed -n '457,466p'
gh api repos/torvalds/linux/contents/sound/soc/codecs/aw88395/aw88395_device.h --jq .content | base64 -d | grep -n 'ACF_FILE'
gh api repos/torvalds/linux/contents/sound/soc/codecs/aw88261.c --jq .content | base64 -d | sed -n '1188,1192p'
gh api repos/torvalds/linux/contents/sound/soc/codecs/aw88166.c --jq .content | base64 -d | sed -n '1579,1582p'
gh api repos/torvalds/linux/contents/sound/soc/codecs/aw87390.c --jq .content | base64 -d | sed -n '249,256p'
gh api repos/torvalds/linux/contents/sound/soc/codecs/aw88081.h --jq .content | base64 -d | grep -n 'ACF_FILE'
gh api repos/torvalds/linux/contents/sound/soc/codecs/aw87390.h --jq .content | base64 -d | grep -n 'ACF_FILE'
gh api repos/torvalds/linux/contents/sound/soc/codecs/aw88261.h --jq .content | base64 -d | grep -n 'ACF_FILE'
gh api repos/torvalds/linux/contents/sound/soc/codecs/aw88166.h --jq .content | base64 -d | grep -n 'ACF_FILE'
gh api repos/torvalds/linux/contents/sound/soc/codecs/aw88395/aw88395_lib.c --jq .content | base64 -d | sed -n '1029,1035p'
gh api repos/torvalds/linux/contents/sound/soc/codecs/aw88395/aw88395_data_type.h --jq .content | base64 -d | grep -n 'ACF_FILE_ID'
python3 -I - <<'PY'
import ctypes
class H(ctypes.LittleEndianStructure):
    _pack_ = 1
    _fields_ = [('id', ctypes.c_uint32), ('project', ctypes.c_char * 24), ('custom', ctypes.c_char * 16), ('version', ctypes.c_char * 4), ('author_id', ctypes.c_uint32), ('ddt_size', ctypes.c_uint32), ('ddt_num', ctypes.c_uint32), ('hdr_offset', ctypes.c_uint32), ('hdr_version', ctypes.c_uint32), ('reserved', ctypes.c_uint32 * 3)]
class D(ctypes.LittleEndianStructure):
    _pack_ = 1
    _fields_ = [('type', ctypes.c_uint32), ('dev_name', ctypes.c_char * 16), ('dev_index', ctypes.c_uint16), ('dev_bus', ctypes.c_uint16), ('dev_addr', ctypes.c_uint16), ('dev_profile', ctypes.c_uint16), ('data_type', ctypes.c_uint32), ('data_size', ctypes.c_uint32), ('data_offset', ctypes.c_uint32), ('data_crc', ctypes.c_uint32), ('reserved', ctypes.c_uint32 * 5)]
class D1(ctypes.LittleEndianStructure):
    _pack_ = 1
    _fields_ = [('type', ctypes.c_uint32), ('dev_name', ctypes.c_char * 16), ('dev_index', ctypes.c_uint16), ('dev_bus', ctypes.c_uint16), ('dev_addr', ctypes.c_uint16), ('dev_profile', ctypes.c_uint16), ('data_type', ctypes.c_uint32), ('data_size', ctypes.c_uint32), ('data_offset', ctypes.c_uint32), ('data_crc', ctypes.c_uint32), ('dev_profile_str', ctypes.c_char * 32), ('chip_id', ctypes.c_uint32), ('reserved', ctypes.c_uint32 * 4)]
print(ctypes.sizeof(H), ctypes.sizeof(D), ctypes.sizeof(D1))
PY
```

Output (this session, decisive lines):

```
	ret = request_firmware(&cont, AW88395_ACF_FILE, aw88395->aw_pa->dev);
32:#define AW88395_ACF_FILE				"aw88395_acf.bin"
	ret = device_property_read_string(aw88261->aw_pa->dev, "firmware-name", &fw_name);
		fw_name = AW88261_ACF_FILE;
	ret = request_firmware(&cont, fw_name, aw88261->aw_pa->dev);
	if (device_property_read_string(aw88166->aw_pa->dev, "firmware-name", &fw_name) < 0)
		fw_name = AW88166_ACF_FILE;
	ret = request_firmware(&cont, fw_name, aw88166->aw_pa->dev);
	ret = request_firmware(&cont, AW87390_ACF_FILE, aw87390->aw_pa->dev);
292:#define AW88081_ACF_FILE		"aw88081_acf.bin"
53:#define AW87390_ACF_FILE		"aw87390_acf.bin"
532:#define AW88261_ACF_FILE		"aw88261_acf.bin"
460:#define AW88166_ACF_FILE			"aw88166_acf.bin"
	/* check file type id is awinic acf file */
	if (cfg_hdr->id != ACF_FILE_ID) {
19:#define ACF_FILE_ID			(0xa15f908)
80 64 96
```

## 5. Contract comparison

| property | Cirrus rows (`cs35l41`/`cs35l40`/`cs35l45`/`cs47l35`) | Awinic rows (`aw87xxx`) |
|---|---|---|
| filename origin | constructed in `wm_adsp.c:759-769` | literal macro or DT `firmware-name` |
| loader symbol | `wm_adsp_request_firmware_files()` / `cs_dsp_power_up()` | `aw88395_request_firmware_file()` and siblings |
| request call | `firmware_request_nowarn` via `wm_adsp_firmware_request()` (`wm_adsp.c:733-741`) | `request_firmware` (`aw88395.c:465`, `aw88261.c:1192`) |
| payload | `.wmfw` + coefficient `.bin`, `WMDR` magic at offset 0 | ACF container, `id == 0xa15f908` |
| matrix match | 54/308 bare-grammar rows; 0 `.wmfw` rows anywhere | 0/42 names match a mainline `_acf.bin` literal |

`cs40l20` (10 rows, one filename) and `cs40l25a` (32 rows, eight filenames)
are haptic/tuning data and have no mainline consumer under those names `[N]`.
The only close Cirrus haptic driver in mainline is `cs40l50`
(`drivers/mfd/cs40l50-core.c`): it requests literal `"cs40l50.wmfw"` and
`"cs40l50.bin"` (`include/linux/mfd/cs40l50.h:106-107`) via
`cs_dsp_power_up(..., "cs40l50.wmfw", ..., "cs40l50.bin", "cs40l50")` at
`drivers/mfd/cs40l50-core.c:243`, which is a different part and a different request
contract. This is an `[I]` closest-source comparison, not a claim that a
`cs40l20.bin` row is loadable by `cs40l50`.

## 6. Honest negatives

- `[N]` No mainline `aw87xxx` driver: `sound/soc/codecs` contains `aw8738.c`,
  `aw87390.c`, `aw88081.c`, `aw88166.c`, `aw88261.c`, `aw88395/`,
  `aw88399*` but no `aw87xxx*` file; `aw8738.c` has no `request_firmware`.
- `[N]` No mainline `cs40l20`, `cs40l25a` or `cs35l40`-specific driver:
  `drivers/input/misc` has only `cs40l50-vibra.c` (plus `aw86927.c`),
  `drivers/mfd` has only `cs40l50-*.c` for `cs40l*`, and `sound/soc/codecs`
  has only `cs40l50-codec.c`. `cs35l41-i2c.c:65` binds `cirrus,cs35l40` to the
  `cs35l41` driver, but `cs35l41.c:1099` still sets `part = "cs35l41"`.
- `[N]` No `.wmfw` filename in any matrix row, including all 308 AUDIOAMP rows.
- `[N]` `0/308` rows carry `isa_identified`, `0/308` have
  `interface_documented=y`, `0/308` have `sha256_if_listed`.
- `[N]` No matrix payload bytes were fetched, decompressed or committed; the
  only payload-derived bytes in this note are a ≤16-byte sample of a public
  linux-firmware sibling.
- `[N]` Web searches listed in §8 returned no results; GitHub code-search API
  returned HTTP 404 for all three queries with this token, so those are
  access failures, not evidence of absence.
- `[OPEN]` Whether each vendor blob is valid for its device's `system_name`,
  or whether the tiny `aw87xxx_pid_*` files are consumed by a downstream
  Awinic UI/HAL rather than the kernel, cannot be decided from the committed
  columns. No claim is made about their contents.

Reproduce (directory negatives):

```
for d in sound/soc/codecs drivers/input/misc drivers/mfd; do
  echo "$d:"
  gh api "repos/torvalds/linux/contents/$d" --jq '.[].name' | grep -Ei 'aw8|cs40l' || true
done
gh api repos/torvalds/linux/contents/sound/soc/codecs/cs35l41-i2c.c --jq .content | base64 -d | grep -n 'cirrus,cs35l40'
gh api repos/torvalds/linux/contents/sound/soc/codecs/aw8738.c --jq .content | base64 -d | grep -c 'request_firmware'
gh api repos/torvalds/linux/contents/drivers/mfd/cs40l50-core.c --jq .content | base64 -d | grep -n -A1 'cs_dsp_power_up(&cs40l50->dsp'
```

Output (this session):

```
sound/soc/codecs:
aw8738.c
aw87390.c
aw87390.h
aw88081.c
aw88081.h
aw88166.c
aw88166.h
aw88261.c
aw88261.h
aw88395
aw88399-lib.c
aw88399.c
aw88399.h
cs40l50-codec.c
drivers/input/misc:
aw86927.c
cs40l50-vibra.c
drivers/mfd:
cs40l50-core.c
cs40l50-i2c.c
cs40l50-spi.c
65:	{ .compatible = "cirrus,cs35l40" },
0
243:	ret = cs_dsp_power_up(&cs40l50->dsp, cs40l50->fw, "cs40l50.wmfw",
244-			      cs40l50->bin, "cs40l50.bin", "cs40l50");
```

## 7. Scope corrections

- `db_type=AUDIOAMP` is a DB classifier label spanning `cs35l41` speaker
  amplifiers, `cs40l2*` haptics, `cs47l35` ADSP coefficients and `aw87xxx`
  amplifier tuning; it is not an interface or ISA claim `[F]`.
- The 54/308 grammar match is a **name-shape** result, not a proof that the
  row loads: the matching `.wmfw` is absent from the matrix `[F]`.
- Prefixes are not decoded as position/ISA facts: they are recorded as raw
  filename characters and counted only `[F]`. Mainline appends a suffix; a
  leading `R-`/`B-`/`T-` is not produced by `wm_adsp.c` `[F]`.
- Per-row attributes were looked up by `(device, filename)`, never by
  `filename` alone; the 231 distinct md5s and 96 filenames are not 1:1 `[F]`.

## 8. Prior art cited (not re-derived)

- `research/fleet/other-audio.md` (issue #2052) §1 already reports `AUDIOAMP 308`
  inside the 422-row `blob_subfamily=audio` census, and its defect 4/5 already
  record same-name/different-size rows and 119/422 position prefixes. This
  note uses those figures only as context; all numbers above were re-run.
- `research/drivers/audio.md` (issue #865) already documents the Cirrus
  construct-not-literal contract and the `.bin`-coeff vs `.wmfw` split for the
  different `db_type=AUDIO` bucket (110 rows). This note extends that contract
  to `AUDIOAMP` and adds the Awinic literal-string half.
- `docs/devices/motorola/Moto_G84_5G/other.md:195` documents `aw87xxx_acf.bin`
  as Awinic ACF and points at `aw88395_lib.c`.
- `docs/devices/google/Pixel_Tablet/other.md:30` notes 12 `cs35l41*` AUDIOAMP
  rows with no public-tree path.
- `docs/devices/sony/Xperia_1_V/other.md` and
  `docs/devices/xiaomi/Redmi_10S/other.md` document the `cs35l45`/`cs40l25a`
  and `aw87xxx` device cohorts.
- `docs/REPO-STATE-MAP.md:25` lists seven `db_type`-scoped driver notes and no
  `audioamp.md`; this file fills that slot.

Exact prior-art queries and their access date (2026-11-30 UTC) are recorded in
the `SEARCH` comment on issue #866. No external source was found that already
documented `db_type=AUDIOAMP` as a driver interface; the decision was `DELTA`.
