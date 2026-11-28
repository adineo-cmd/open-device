# Qualcomm `modem` MDT hash segment — ECDSA-P384-signed SHA-384 table, 3-class tail fingerprint, and fleet reach

**Issue:** #833 · **Analysis date:** 2026-11-28 · **Evidence classes:** `[F]` measured fact from bytes (command and output shown) · `[I]` inference from stated facts · `[N]` honest negative · `[U]` unresolved.

CLEAN-ROOM STATEMENT: this document is written from format observations on real bytes read in place and from public sources cited in §1. No proprietary payload, disassembly, or decrypted content is reproduced. Certificates are recorded only as SHA-256 digests, sizes and subject strings already published by the prior art in §1. No segment bytes appear here.

## 0. Relation to committed work (Gate -1)

This document **extends**, and does not replace, the committed modem work:

- `research/fleet/qdsp6sw-container.md` — `qdsp6sw.mbn`, 84,123,868 B, SM8250/SDX55M: container, 29-phdr table, metadata segment, embedded QuRT XML. **This is the fuller variant and it is not rebuilt here.**
- `research/fleet/pil-metadata-sweep.md` — 28 AP-side images across SM8250 (SHA-384, 168/288 base) and SDM845 (SHA-256, 40 base).
- `research/laptop/qualcomm-pil-manifest-family.md` — `.jsn` manifest family.
- Parsers `implementations/hexagon-qdsp6/` (47 tests, `qdsp6sw.mbn` container) and `implementations/pil-manifests/` (41 tests, `.jsn`). Neither is rebuilt.

The measured delta here is the **compact** hash-segment variant used by `modem.mdt`, plus the cryptographic verification of its signature and the fleet-wide tail classification. `qdsp6sw-container.md` §3.4 already established that the same header family appears with a different signature size; this document confirms that arithmetically across 59 corpus devices and verifies the signature for the first time.

## 1. Gate 0 — prior art

Exact GitHub code-search query strings and hit counts, access 2026-11-28:

| # | query | hits |
|---|---|---:|
| 1 | `"qdsp6sw" "mdn" "modem" "hash"` | 74 |
| 2 | `"qdsp6sw.mbn" "ELF" "segment"` | 406 |
| 3 | `"modem" "mba" "mbn" "qcom" "hash"` | 2848 |
| 4 | `"qcom" "modem" "mdt" "sha384"` | 16704 |
| 5 | `"modem" "milos" "qdsp6"` | 1428 |
| 6 | `"sdx55" "qdsp6sw"` | 133 |
| 7 | `"qcom" "modem" "sig" "ecdsa" "p384"` | 610 |
| 8 | `"modem" "mcfg" "qdsp6" "mbn"` | 749 |
| 9 | `"mba.mbn" "qdsp6sw.mbn" "hash"` | 640 |
| 10 | `"qcom" "modem" "dsp" "segment" "hash" "sha384"` | 1524 |
| 11 | `"Generated OEM Attestation CA"` | 2 |
| 12 | `"SecTools" "Generated OEM Root CA"` | 2 |
| 13 | `"T2MO OEM Key"` | 1 |
| 14 | `"MPSS.DE" "MILOS_GEN_PACK"` | 6 |
| 15 | `"milos.genmag.prodQ"` | 0 |
| 16 | `"qcom" "attestation" "sha384" "mdt" "certificate"` | 35 |
| 17 | `"pil" "mdt" "ecdsa" "p384" "certificate chain"` | 188 |

**Decision: PARTIAL.** Two prior-art hits were read at source and are acknowledged rather than re-derived:

1. `https://raw.githubusercontent.com/fabiorafaelcoutada/librephone/main/docs/wpss.b12.md` — 7,932 B, CC-BY-SA-4.0. Documents the **same Fairphone production chain** for `wpss.b12`: three certificates, root SHA-256 `9dda957a…`, intermediate `9538b9ce…`, leaf subject `C=US, ST=California, O=SecTools, L=San Diego` with no CN, CA validity 2025-03-05 → 2045-02-28. `[F]` My measured root and intermediate SHA-256 values match that document exactly (§5). **The chain's identity and its production-vs-test meaning are that document's result, not mine.**
2. `https://raw.githubusercontent.com/foundriesio/lmp-tools/master/security/qcom_ecdsa/README.txt` — 1,308 B. Publishes the SecTools V2 key-generation procedure: `openssl ecparam -genkey -name secp384r1`, `-sha384`, subjects `Generated OEM Root CA` / `Generated OEM Attestation CA`. This confirms **secp384r1 + SHA-384** as the published algorithm pair, so naming the algorithm is not a discovery either.

Also read: `linux-msm/pil-squasher` `pil-squasher.c` (type-2 hash-chunk handling), `torvalds/linux` `mdt_loader.c`, `mdt_loader.h` (`QCOM_MDT_TYPE_MASK`, `QCOM_MDT_TYPE_HASH`, `QCOM_MDT_RELOCATABLE`), `qcom_common.c`. These define the loader contract, not the hash-segment layout.

**The delta that survives** is in §3–§6: what the signature signs, the compact-variant layout, the tail-size fingerprint and the corpus arithmetic. None of it appears in the sources above.

## 2. Input and headline invariants

Primary evidence: read-only Lineage FP6 (`fairphone-fp6`) modem dump. Files read in place; nothing copied.

| family | `.mdt` size | md5 | ELF machine | phnum | hash sibling | hash size |
|---|---:|---|---:|---:|---|---:|
| `modem` | 6,284 B | `1608df31c8f25bd941d26c3b709e9e31` | 164 (Hexagon) | 31 | `modem.b30` | 5,240 B |
| `adsp` | 7,644 B | `0471cbb10fb16fb869d7cd793f64d470` | 164 (Hexagon) | 48 | `adsp.b47` | 6,056 B |
| `adsp_dtb` | 4,044 B | `a7d0057a0a27198e7fbed9da30fc3285` | 1 | 3 | `adsp_dtb.b02` | 3,896 B |
| `cdsp_dtb` | 4,044 B | `3a25707a0b09aaf9fce2b7062769bac1` | 1 | 3 | `cdsp_dtb.b02` | 3,896 B |

`[F]` `modem.mdt == modem.b00 (1,044 B) ++ modem.b30 (5,240 B)` — exact byte equality, `1044 + 5240 == 6284`.
`[F]` The same identity holds for all three ADSP families (§6). `mdt == b00 ++ hash` is not a modem-specific quirk; it is the physical form of a split PIL image.

`[I]` The MDT is a **physical container**: header and hash segment are contiguous at the front, while the program headers describe a **logical** reassembled image whose load segments live in `.bNN` siblings. This is why most `p_offset` values exceed the file size. This matches `pil-squasher.c`'s type-2 special case and the kernel's `qcom_mdt_bins_are_split()`.

`[F]` The hash-bearing phdr is always the last one — `modem` ph30, `adsp` ph47, both dtb families ph2 — with `(p_flags >> 24) & 7 == 2` (`QCOM_MDT_TYPE_HASH`), and its `p_filesz` equals the hash sibling size exactly.

## 3. Hash segment layout — 288-byte header, table at a fixed `0x120`

`[F]` Header words for the four measured families, read as u32 LE:

| offset | `modem.b30` | `adsp.b47` | `adsp_dtb.b02` | `cdsp_dtb.b02` | reading |
|---|---:|---:|---:|---:|---|
| `0x04` | 7 | 7 | 7 | 7 | `[U]` constant |
| `0x08` | 24 | 24 | 24 | 24 | header size `[F]` |
| `0x10` | 224 | 224 | 224 | 224 | `[U]`, **not** the table offset |
| `0x14` | 1488 | 2304 | 144 | 144 | digest-table bytes `[F]` |
| `0x20` | 104 | 104 | 104 | 104 | **signature bytes `[F]`** |
| `0x24` | 3360 | 3360 | 3360 | 3360 | **cert-region bytes `[F]`** |
| `0x30` | 4 | 4 | 0x53 | 0x53 | `[U]` |
| `0x38` | 3 | 3 | 3 | 3 | `[U]` |
| `0x40` | 3 | 3 | 3 | 3 | `[U]` |
| `0x48` | 1 | 1 | 1 | 1 | `[U]` |
| `0x50` | 0xa018 | 0xa018 | 0xa018 | 0xa018 | `[U]` |
| `0xc8` | 0x289 | 0x289 | 0x289 | 0x289 | `[U]` |
| `0xcc` | 1 | 1 | 1 | 1 | `[U]` |
| `0x11c` | 0x155a56 | 0x155a56 | 0x155a56 | 0x155a56 | `[U]` |

`[F]` **The four regions tile the file with zero slack**, and the total is a closed form:

```
size = 0x120 + 48·phnum + u32[0x20] + u32[0x24]
     =  288  + 48·phnum +    104    +   3360
     = 3752 + 48·phnum
```

| family | phnum | `3752 + 48·phnum` | measured size | equal |
|---|---:|---:|---:|---|
| `modem` | 31 | 5,240 | 5,240 | yes |
| `adsp` | 48 | 6,056 | 6,056 | yes |
| `adsp_dtb` | 3 | 3,896 | 3,896 | yes |
| `cdsp_dtb` | 3 | 3,896 | 3,896 | yes |

`[F]` The digest table begins at a **fixed `0x120`**, not at the `0x10` field (224 = `0xe0`). Slot count = `u32[0x14] / 48` = 31 (`modem`), 48 (`adsp`), 3 (both dtb). The `0x10` field's meaning remains `[U]`; it is recorded because it is invariant across families, not because it is understood.

`[F]` The trailing `0xff` filler is *inside* the declared cert region, not after it: `modem` cert region 3,360 B, three certs consume 1,949 B, leaving 1,411 B of `0xff`. Same for the other three families (1,410–1,411 B).

## 4. What the signature signs — the measured result

This is the finding that a parser needs and that no prior art above states.

`[F]` At `0x120 + u32[0x14]` sits a DER `SEQUENCE { INTEGER, INTEGER }`, i.e. an **ECDSA P-384** signature (`r` and `s` each 48–49 B, DER length 102–104, zero-padded to the declared 104).

`[F]` `openssl dgst -sha384 -verify <leaf-cert-pubkey> -signature <sig> <message>`:

| family | message = `header(0x120) ++ digest table` | message = digest table only |
|---|---|---|
| `modem` | **`Verified OK`** | `Verification failure` |
| `adsp` | **`Verified OK`** | `Verification failure` |
| `adsp_dtb` | **`Verified OK`** | `Verification failure` |
| `cdsp_dtb` | **`Verified OK`** | `Verification failure` |

`[F]` The signed message is therefore exactly `hash_segment[0 : 0x120 + u32[0x14]]` — the 288-byte header **and** the digest table, stopping before the signature. It is not the table alone, and not the header alone.

`[I]` Signing the header as well as the table is what makes the header fields tamper-evident: changing `u32[0x14]` (the table length) invalidates the signature, so a forger cannot shrink the table to hide a segment. This is the structural reason the header sits inside the signed range, and it is consistent with the loader having to re-derive the table length from the signed header.

`[F]` Signature `r`/`s` bit lengths per family: `modem` 381/382, `adsp` 384/384, `adsp_dtb` 384/383, `cdsp_dtb` 384/383 — all consistent with a 384-bit curve order, none with 256 or 521.

## 5. The certificate chain

`[F]` Three consecutive DER `SEQUENCE`s tile the front of the 3,360-byte cert region, followed by `0xff`:

| family | cert 0 (leaf) | cert 1 (intermediate) | cert 2 (root) | filler |
|---|---:|---:|---:|---:|
| `modem` | 602 B | 672 B | 675 B | 1,411 B |
| `adsp` | 602 B | 672 B | 675 B | 1,411 B |
| `adsp_dtb` | 603 B | 672 B | 675 B | 1,410 B |
| `cdsp_dtb` | 603 B | 672 B | 675 B | 1,410 B |

`[F]` SHA-256 of each certificate:

| cert | `modem` | `adsp` | `adsp_dtb` | `cdsp_dtb` |
|---|---|---|---|---|
| 0 (leaf) | `b3d4a72ab54b81d2…` | `6c2fca517e1684b3…` | `f9c2273440213a0f…` | `d04beb4cd760fe1d…` |
| 1 (intermediate) | `9538b9ce43da2bd5…` | same | same | same |
| 2 (root) | `9dda957ad47e1ac4…` | same | same | same |

`[F]` The **root and intermediate are byte-identical across all four families** (1 distinct SHA-256 each); only the **leaf differs** (4 distinct). This is the expected shape: one OEM root and one OEM attestation CA sign per-image device certificates.

`[F]` The root is the only self-signed certificate in each chain (issuer DN == subject DN), verified structurally by comparing the DER of the two `Name` fields.

`[F]` `openssl verify -partial_chain` validates leaf → intermediate → root for all four chains: `OK`.

`[F]` OID presence across every chain: `secp384r1` present, `ecdsa-with-SHA384` present, `ecPublicKey` present, **`rsaEncryption` absent**. So this variant is purely ECDSA P-384, unlike the RSA-2048 AP-side images in `pil-metadata-sweep.md`.

`[F]` Subject strings, quoted only because the prior art in §1 already publishes them: leaf `C = US, ST = California, O = SecTools, L = San Diego` (no CN); intermediate `C = NL, ST = North Holland, CN = Generated OEM Attestation CA, O = SecTools, L = San Diego`; root `C = NL, CN = " Generated OEM Root CA", OU = Fairphone BV, OU = T2MO OEM Key, L = Amsterdam, O = SecTools, ST = North Holland`. Validity: CA pair `2025-03-05 → 2045-02-28`, leaves `2026-08-31 → 2046-08-26`.

`[F]` My measured root SHA-256 `9dda957ad47e1ac4…` and intermediate `9538b9ce43da2bd5…` are **identical** to the values published for `wpss.b12` in the prior art of §1. `[I]` The FP6 firmware set therefore carries **one** OEM production chain, reused across `modem`, `adsp`, `adsp_dtb`, `cdsp_dtb` and `wpss`, with a per-image leaf.

`[I]` This is a **production** chain, not a test chain: the root names a real OEM (`Fairphone BV`, `T2MO OEM Key`) and the CA validity starts 2025-03-05. This contrasts with the `SecTools Test User` / `General Use Key` test chain measured on SM8250 `qdsp6sw.mbn` in `qdsp6sw-container.md` §3.3. `[U]` Whether the corresponding root is actually fused into this device's OTP is not observable from these bytes and is not claimed.

## 6. Slot↔phdr map and corpus invariants

`[F]` The digest table has exactly `e_phnum` slots, and slot `i` corresponds to program header `i`. Slot `i` is all-zero exactly when `phdr[i].p_filesz == 0` or `phdr[i]` is the hash segment itself; otherwise slot `i` equals `SHA-384` of the segment file `b<i>`.

| family | phnum | zero-slot indexes | `p_filesz == 0` | hash phdr | rule holds | slots verified |
|---|---:|---|---|---|---|---|
| `modem` | 31 | 14, 21, 29, 30 | 14, 21, 29 | 30 | yes | 27/31 |
| `adsp` | 48 | 24, 46, 47 | 24, 46 | 47 | yes | 45/48 |
| `adsp_dtb` | 3 | 2 | none | 2 | yes | 2/3 |
| `cdsp_dtb` | 3 | 2 | none | 2 | yes | 2/3 |

`[F]` `mdt == b00 ++ hash` was checked arithmetically on the whole corpus, not just FP6: for all **59** corpus devices carrying both `modem.mdt` and `modem.b00`, a `modem.bNN` sibling exists whose size equals `mdt_size − b00_size` — **59/59**.

`[F]` `modem.b00` size is always `52 + 32·phnum` for all 10 distinct corpus values: `980→29, 1012→30, 1044→31, 1076→32, 1108→33, 1172→35, 1204→36, 1268→38, 1428→43, 1556→47`. No remainder in any case. So `phnum` is recoverable from `modem.b00` alone without parsing the ELF.

## 7. The tail size is a 3-class fleet fingerprint

`[F]` Define `tail = (mdt_size − b00_size) − 48·phnum`. Across the 59 paired corpus devices it takes only eight values, and three of them account for 49 devices (83.1%):

| tail | devices | decomposition | status |
|---:|---:|---|---|
| 6,568 | 29 | `120 header + 48 zero-slot + 256 RSA-2048 sig + 6,144 certs` | `[I]` arithmetic fit |
| 3,752 | 10 | `288 header + 104 ECDSA sig + 3,360 certs` | `[F]` byte-verified here |
| 6,416 | 10 | `120 header + 48 zero-slot + 104 ECDSA sig + 6,144 certs` | `[I]` arithmetic fit |
| 3,272 | 5 | — | `[N]` unexplained |
| 2,972 | 2 | — | `[N]` unexplained |
| 5,228 | 1 | — | `[N]` unexplained |
| 5,524 | 1 | — | `[N]` unexplained |
| 5,552 | 1 | — | `[N]` unexplained |

`[F]` Each of the three decompositions sums **exactly** to its tail value: `120+48+256+6144 = 6568`, `288+104+3360 = 3752`, `120+48+104+6144 = 6416`. The `6,568` and `6,416` forms are the ones already measured in `qdsp6sw-container.md` §3.1 and §3.4 for the fuller variant — my arithmetic reproduces that document's `w[9]+w[7] = 6,248`-style relation and its note that a 104-byte ECDSA signature replaces a 256-byte RSA one.

`[I]` The three classes are therefore a **signature-scheme × cert-region-size** taxonomy: (RSA-2048, 6,144 certs), (ECDSA-P384, 6,144 certs), (ECDSA-P384, 3,360 certs). Because `tail` is computable from three file sizes in the corpus database alone, a device can be assigned to a signature class **without downloading or parsing any blob**.

`[F]` Device grouping by tail class:

| tail | phnum | devices |
|---:|---|---|
| 6,568 | 30–36 | Defy_2021, Edge_30 family, G_Stylus_5G, Mi_A3, Moto_E7/G10/G200/G30/G32/G34/G42/G52/G82/G84/G9 family, … (29 devices) |
| 3,752 | 31–32 | Edge_40_Pro, **FP6**, Mi_13, Mi_13_Pro, Nord_CE4, OnePlus_11_5G, Phone_2, Poco_F5, Poco_F6_PRo, Redmi_K60_Pro (10) |
| 6,416 | 29–36 | FP4, FP5, Nord_CE2, Nord_CE3, OnePlus_9/9RT/9_Pro, Phone_1, Realme_10_Pro, Realme_9_Pro (10) |

`[F]` The `3,752` class contains **both FP6 and the OnePlus 11 / Mi 13 / Edge 40 Pro generation** — i.e. the compact ECDSA layout is not Fairphone-specific, it is a recent-generation layout. The `6,416` class contains FP4/FP5, which is the earlier ECDSA generation with the larger cert region.

`[N]` Five tails remain unexplained. They are reported as unresolved rather than forced into a class: `3,272` (Mi_12S/12S_Pro/12S_Ultra/12T_Pro/Poco_F5_Pro), `2,972` (Mi_12/12_Pro), `5,228` (Nord_4), `5,524` (OnePlus_13), `5,552` (OnePlus_12). A plausible reading is a different cert-region size, but no decomposition sums exactly and none is claimed.

## 8. Fleet reach (`coverage-matrix.csv`)

Authority: `upstream-contribution/blob-database/coverage-matrix.csv`, measured 2026-11-28.

`[F]` `blob_family == modem`: 2,539 rows, 25,939,141,330 B, 107 devices, 1,657 distinct md5, 84 distinct filenames.
`[F]` `modem.mdt`: 59 rows, 59 devices, 53 md5, sizes `{5,584, 5,884, 6,284, 6,364, 8,320, 8,788, 8,868, 9,016, 9,020, 9,100, 9,260, 9,268, 9,348, 9,364, 9,420, 9,500}`.
`[F]` `modem.b00`: 59 rows, 59 devices, 52 md5, sizes `{980, 1,012, 1,044, 1,076, 1,108, 1,172, 1,204, 1,268, 1,428, 1,556}` — all exactly `52 + 32·phnum`.
`[F]` `modem.b30`: 23 rows, 23 devices, 8 md5, sizes `{128 ×4, 4,984 ×1, 5,240 ×1, 77,348 ×3, 81,988 ×11, 132,800 ×1, 1,543,316 ×1, 41,653,184 ×1}`. Only the single 5,240 B entry is a hash segment of this layout; 128 B cannot be one (`128 < 3,752`), and the multi-MB entries are payload.
`[F]` `modem.b31`: 38 rows, 38 devices, 24 md5.

`[N]` None of the three FP6 hashes measured here — `modem.mdt` `1608df31c8f25bd941d26c3b709e9e31`, `modem.b00` `02c56accf9628ba7efbb417ca251fbad`, `modem.b30` `b61ca1e637beae62179dfb3b4a922b95` — matches any row of `coverage-matrix.csv`. They are real bytes from the FP6 dump but absent from that database slice.

`[N]` `"milos.genmag.prodQ"` returns **0** hits in GitHub code search, and the `MPSS.DE.3.1.4.c4-00192-MILOS_GEN_PACK-1` version string returns 6. `[F]` `modem.b19` carries `QC_IMAGE_VERSION_STRING=MPSS.DE.3.1.4.c4-00192-MILOS_GEN_PACK-1`, `IMAGE_VARIANT_STRING=milos.genmag.prodQ`, `OEM_IMAGE_VERSION_STRING=T2M-NB-BY151`. `[I]` `milos` is the modem platform codename for this generation, distinct from the `MPSS.HI.2.5` / `sdx55` identity in `qdsp6sw-container.md` — so the committed doc's identity strings do **not** describe this image.

## 9. What the parser does and does not do

`implementations/modem-fleet/mdt_hash_probe.py` (stdlib only) implements the measured structure:

- ELF32 header and program-header parse; hash-bearing phdr detection via the public `QCOM_MDT_TYPE_HASH` mask.
- Hash header parse with all four region sizes and the exact tiling check (`tail_matches`, `tail_slack`).
- Digest-table extraction and the slot↔phdr consistency map.
- DER walk: signature `SEQUENCE{INTEGER,INTEGER}` with `r`/`s` recovery and padding measurement; certificate segmentation, SHA-256 per certificate, self-signed detection by issuer/subject DER equality, and OID presence tests.
- Optional per-slot verification against supplied `.bNN` segment bytes.
- `classify_tail()` for the three-decomposition fingerprint, which reports `known: False` rather than guessing.

It does **not** verify the ECDSA signature itself — that needs curve arithmetic or an external tool, and the `openssl` invocation is shown in §4 as the verification of record. It does not claim to explain the `[U]` header words, does not infer key material, and does not attempt disassembly or decompression.

## 10. Honest negatives and unresolved fields

- `[N]` Five corpus tail sizes remain unexplained (§7). They are listed, not guessed.
- `[N]` The `6,568` and `6,416` classes are **arithmetic fits**, not byte-verified by me. Only the `3,752` class was verified against real bytes in this session. They agree with `qdsp6sw-container.md`'s independently measured fuller variant, which is corroboration, not proof.
- `[N]` No FP6 modem hash appears in `coverage-matrix.csv`; this image is not represented in the fleet database slice.
- `[N]` No public spec for the compact hash-segment header was found. The loader contract (`mdt_loader.c`) and pil-squasher's type-2 heuristic are public; the four-region tiling and the signed range are not.
- `[U]` Header words `0x04` (7), `0x10` (224), `0x30` (4 vs `0x53`), `0x38` (3), `0x40` (3), `0x48` (1), `0x50` (0xa018), `0xc8` (0x289), `0xcc` (1), `0x11c` (0x155a56) are recorded, not explained. `0x10` is specifically **not** the table offset, which is a correction to a natural first guess.
- `[U]` Whether the root is fused on any specific device is not observable from these bytes. Signature verification proves the chain is internally consistent and signed by the leaf key; it does not prove the device trusts that root.
- `[N]` No disassembly, decompression, or proprietary payload is included. Certificate bytes appear only as SHA-256 digests, sizes and already-published subject strings.

## 11. Cross-links

- `research/laptop/qualcomm-adsp-mdt-hash-attestation.md` — the ADSP-specific treatment; §3 there now carries a correction pointing here for the signature finding.
- `research/fleet/qdsp6sw-container.md` — the fuller `qdsp6sw.mbn` variant, same header family, test chain.
- `research/fleet/pil-metadata-sweep.md` — 28 AP-side images; SHA-256 on SDM845, SHA-384 on SM8250, RSA-2048 and ECDSA signatures.
- `implementations/modem-fleet/` — parser, fixture generator, tests.
