# lenovo Z5_Pro_GT — `boot` family status (6 rows, 5 distinct)

Analysis date: 2026-11-29. Analyst: OC-3 (issue [#2006](https://github.com/adineo-cmd/open-device/issues/2006)).
Inputs: `upstream-contribution/blob-database/coverage-matrix.csv` (33,917 data rows, `feat/open-device-site` @ `1bf7d54`) and the external vendor manifest cited below. No payload fetched; hashes are DB column values. `websearch` HTTP 402; SearXNG and direct first-party fetches used.

Evidence classes: **[F]** command output / **[I]** inference / **[N]** negative / **[OPEN]** unresolved.

**Verdict: `boot` is PRESENT — 6 rows / 5 distinct filenames / 5 distinct md5 / 2 paths.** The six-row count overstates distinct boot content: `recovery.img` 100,663,296 B `8c3524ed…` appears twice, at `lenovo/heart/radio` and `lenovo/heart/vendor/etc`. The five distinct names are the canonical 11-device 5-filename boot set from `Redmi_Note_7_Pro/boot.md`, and the 96 MiB `boot.img` places this device in #1466's 53-device magnitude class. No external boot hash is published; all hashes are DB column values.

## Prior art — cited, not re-derived

- **`OnePlus_7T_Pro/boot.md` (#1466, mine)** — 96 MiB `boot.img` magnitude shared by 53 devices, incl. this one; **`Redmi_Note_7_Pro/boot.md`** — the 11-device set `{boot, dtbo, recovery, unsparse_super_empty, vbmeta}` including this device.
- **`Poco_F5/boot.md:296`** — 19 devices carry `recovery.img` at both `radio` and `vendor/etc` (18 Samsung + `lenovo/heart`); this note re-verifies the device-level duplicate, not the fleet class.
- **`Galaxy_A71/gpu.md:21`** — this device is in the 8-device gen-1 `a630_gmu.bin` group; **`Defy_2021/gpu.md:37`** — 12-device 32,304 B `a630_sqe.fw` group; **`Redmi_Note_8/gpu.md:56`** — 8-device `a630_gmu` group. **`Xperia_10_V/gpu.md:75`** — 20-row tie; **`Poco_12C/tz.md:137`** — zero-`tz` 20-row device.
- **External** — `https://raw.githubusercontent.com/AndroidBlobs/vendor_lenovo_heart/9efa1621a0514304d27e34d32501f3dc78b480ef/heart-vendor.mk` — 1,670 lines, 52 `vendor/firmware/` entries, `a640_zap` 5 files (`.b00`–`.b02`, `.elf`, `.mdt`), `a630_gmu` 1, `a630_sqe` 1, `a640_gmu` 1, `ipa_fws` 7, `ipa_uc` 0. No boot image or boot hash. Located via `gh api search/code` query `\"a640_zap.mdt\" \"heart\" -org:adineo-cmd` → 354 hits. [F; external]

## 1. Device identity and the boot rows

| fact | value | source |
|---|---|---|
| vendor / codename | `lenovo` / `heart` | inventory + matrix [F] |
| `soc` / `soc_source` | *(blank)* / *(blank)*, `in_builds_csv=y` | inventory [F] |
| whole device | **20 rows / 327,457,184 B** | matrix [F] |
| families | `boot` **6** · `other` 9 · `gpu` 4 · `modem` 1 | matrix [F] |
| boot slice | **6 rows / 5 names / 5 md5 / 2 paths** | matrix [F] |
| `isa_identified` / `sha256_if_listed` | empty **20/20** | matrix [F] |
| `interface_documented=y` | **0/20** | matrix [F] |

| filename | bytes | md5 (8) | `db_type` | `db_path` |
|---|---:|---|---|---|
| `boot.img` | 100,663,296 | `dc23962c` | `BOOT` | `lenovo/heart/radio` |
| `dtbo.img` | 25,165,824 | `bcfe1393` | `DTB` | `lenovo/heart/radio` |
| `recovery.img` | 100,663,296 | `8c3524ed` | `BOOT` | `lenovo/heart/radio` |
| `recovery.img` | 100,663,296 | `8c3524ed` | `BOOT` | `lenovo/heart/vendor/etc` |
| `unsparse_super_empty.img` | 4,708 | `46b25839` | `BOOT` | `lenovo/heart/radio` |
| `vbmeta.img` | 8,192 | `6f03dc8c` | `AVB` | `lenovo/heart/radio` |

The only repeated `md5_db` is `8c3524ed…`, and the only repeated filename is `recovery.img`, duplicated across paths. **[F]** No bytes fetched — no boot header, kernel, ramdisk, AVB descriptor or slot parse. [N]

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
a=[x for x in r if x['device']=='Z5_Pro_GT']
b=[x for x in a if x['blob_family']=='boot']
print(len(a),sum(int(x['size_bytes']) for x in a),dict(collections.Counter(x['blob_family'] for x in a)))
print(len(b),len({x['filename'] for x in b}),len({x['md5_db'] for x in b}),len({x['db_path'] for x in b}))
for x in b: print(x['filename'],x['size_bytes'],x['md5_db'][:8],x['db_path'])
print(sum(1 for x in a if x['isa_identified']),sum(1 for x in a if x['sha256_if_listed']),sum(1 for x in a if x['interface_documented']=='y'))
"
```
→ `20 327457184 {'boot': 6, 'other': 9, 'gpu': 4, 'modem': 1}`, then `6 5 5 2`, then the six rows above, then `0 0 0`

## 2. 6 rows = the 11-device canonical 5-name set + one path duplicate

The five distinct boot names `{boot.img, dtbo.img, recovery.img, unsparse_super_empty.img, vbmeta.img}` match the 11-device set from `Redmi_Note_7_Pro/boot.md`; this device is one of those 11. [F] The 96 MiB `boot.img` (100,663,296 B) matches #1466's 53-device magnitude class; the 24 MiB `dtbo.img` and 8 KiB `vbmeta.img` are the companion sizes in that class. [F; #1466]

```bash
python3 -I -c "
import csv,collections
r=list(csv.DictReader(open('upstream-contribution/blob-database/coverage-matrix.csv')))
names={'boot.img','dtbo.img','recovery.img','unsparse_super_empty.img','vbmeta.img'}
dev=collections.defaultdict(set)
for x in r:
    if x['blob_family']=='boot': dev[x['device']].add(x['filename'])
five=sorted(d for d,s in dev.items() if s==names)
print(len(five),five)
boot96=sum(1 for x in r if x['filename']=='boot.img' and x['size_bytes']=='100663296')
print(boot96)
"
```
→ `11 ['Galaxy_A21S', 'Galaxy_A71', 'Galaxy_F62', 'Galaxy_Tab_A7_LTE', 'Galaxy_Tab_A7_Wifi', 'Galaxy_Tab_S6_LTE', 'Galaxy_Tab_S6_Wifi', 'Mi_10T_5G', 'Redmi_8', 'Redmi_Note_7_Pro', 'Z5_Pro_GT']`, then `53`

## 3. The duplicate is same bytes at two paths

`recovery.img` at `lenovo/heart/radio` and `lenovo/heart/vendor/etc` has identical bytes (100,663,296 B) and identical md5 `8c3524ed8debb22553ce3e2c9015f9ee`. [F] This is a duplicate download counted twice, not two distinct builds — `Poco_F5/boot.md:296` already places `lenovo/heart` in the 19-device cross-path class. [F; #Poco_F5] No second `boot.img`, `dtbo.img` or `vbmeta.img` path exists. [F]

## 4. Three families, three structures on one device

| family | rows | observed structure |
|---|---:|---|
| `boot` | 6 | 5 names / 5 md5 / 2 paths, one cross-path duplicate [F] |
| `gpu` | 4 | `a630_gmu.bin` + `a630_sqe.fw` at 32,768/32,304 B (8-/12-device shared builds) plus `a640_gmu.bin` + `a640_zap.mdt` [F; #A71/#Defy] |
| `other` | 9 | three `cs35l41` music/ringtone/voice files, two sharing md5 `40b38167…`; fingerprint, touch and IPA container [F] |

[I] The 20-row device total is not a uniform measure: boot's six rows include a duplicate, GPU names four Adreno files across two generations, and `other` includes an md5-collapsed Cirrus triple. [I] No cross-family identity claim is supported by the count alone.

## 5. Honest negatives

1. **No payload fetched or parsed.** All hashes are DB column values; `isa_identified`/`sha256_if_listed` empty **20/20**. [N]
2. **No boot-header, AVB, kernel or ramdisk parse**, no slot or bad-block inference. [N]
3. **No independent external boot hash.** The `heart` vendor manifest exists but lists only firmware blobs; `\"lenovo/heart\" boot.img -org:adineo-cmd` returns 0. [N]
4. **External manifest is a different source** and may be a different build; no claim that its `a640_zap` split set appears in the extracted rows. [OPEN]
5. **Why `recovery.img` is duplicated at two paths is unresolved** — capture route, packaging or build artifact all fit; untested. [OPEN]
6. **Web search unavailable** through the original tool (HTTP 402); SearXNG + first-party fetches used. [N]

## 6. Corrections for the lead (Rule 1 — not applied)

### 6.1 6 boot rows ≠ 6 distinct boot images

The single duplicate is same-bytes-same-md5 at two paths. Counting rows as distinct builds overstates this device's boot content by one; the family index should record names/md5s alongside rows.

### 6.2 The `heart` vendor tree does not publish boot hashes

Searching external code for `lenovo/heart` boot content yields 0; the available vendor manifest covers firmware only. A "verified by upstream tree" claim for this device's boot would be wrong; the note's facts are matrix-only. [N]
