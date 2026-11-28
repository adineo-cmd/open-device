# `bt` / QCA TLV patch trailer — the length law and the one verifiable digest

Analysis date: 2026-11-28. Analyst: OC-1 (`100milionseek`), issue
[#830](https://github.com/adineo-cmd/open-device/issues/830).

This note answers the one question the committed `bt` work left open and
falsifies one claim that work made. It does not re-specify the container:
`research/fleet/qca-bt-format.md` already does that against the GPL driver, and
`implementations/qca-bt/` already parses it with 30 tests. What follows is
strictly the delta.

Evidence classes: `[F]` fact read off a command, `[I]` inference, `[N]`
negative, `[U]` unknown, `[H]` hypothesis. Every number below was produced by a
command in this session; none is carried over from a prior note without
re-measurement.

---

## 0. Headline

| quantity | value |
|---|---:|
| real upstream payloads measured | **9** (5 patch, 4 NVM) |
| corpus basenames byte-identical to upstream | **2** (`apbtfw10.tlv`, `apnv10.bin`) |
| corpus rows those two cover | **58** (29 devices each) |
| `signature` values observed | **2** (0 and 2) |
| trailer length law holds | **5 / 5** |
| `signature == 0` trailer is `SHA-256(body[:total_size])` | **2 / 2, byte-exact** |
| `signature == 2` trailer length | **256 B on 3 / 3** |
| 256-byte trailer verified as any digest | **0 / 3** |
| type-3 NVM record is a clean tag stride | **3 / 3, closes exactly** |
| `bt` rows in corpus | 445 (1.3120 % of rows, 0.1658 % of bytes) |
| `bt` rank among 9 families | **#8 by bytes**, **#9 by rows** |

The single most useful result: **one of the two trailer forms is a
cryptographic digest that anyone can verify with no vendor key.** The other
form is not, and cannot be, verified from public material.

---

## 1. The payloads

Nine real files fetched from
`git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/plain/qca/`
on **2026-11-28**. Sizes and md5s are of the bytes actually on disk.

### 1.1 Patch files (`type = 1`)

| file | bytes | md5 | `signature` | trailer |
|---|---:|---|---:|---:|
| `apbtfw10.tlv` | 56,052 | `42a31bb8b2afa5b805dfda78cb1ed4c6` | 2 | 256 |
| `apbtfw11.tlv` | 225,236 | `493dd739fb352a5c53d1476d86b42b9e` | 2 | 256 |
| `crbtfw21.tlv` | 177,060 | `4fceacf111c621d93666aaeafc1eaf56` | 2 | 256 |
| `crbtfw32.tlv` | 117,664 | `f3cc84610d4a55aa8ab6f6c953772f22` | **0** | **32** |
| `msbtfw11.tlv` | 190,296 | `817031e22c16a3085d2395aa2243995a` | **0** | **32** |

### 1.2 NVM files

| file | bytes | md5 | top type | shape |
|---|---:|---|---:|---|
| `apnv10.bin` | 1,243 | `4905d516ca6ff77eee8f9f82a17a14ff` | 4 | type-2 set + type-3 set |
| `apnv11.bin` | 4,878 | `d90fd872e171b675d722d6ead61bf5b7` | 4 | type-2 set + type-3 set |
| `crnv21.bin` | 4,587 | `e31b6b4fc3eb807dac73b0838dfa3265` | 4 | type-2 set + type-3 set |
| `htnv20.bin` | 5,857 | `74ac04b7aa5e8d988e4813f6d9a20094` | **2** | flat, no envelope |

**Sixteen** paths were probed. **Seven return a 3,265-byte HTML error page**,
not a payload: `crbtfw20.tlv`, `crbtfw11.tlv`, `msbtfw10.tlv`, `msbtfw12.tlv`,
`crnv20.bin`, `crnv11.bin`, `htnv10.bin`. The remaining nine are the files in
§1.1 and §1.2. Every fetch was size- and magic-checked; the HTML pages begin
`<!DOCTYPE` and carry magic `0x4f44213c`. A fetch loop that trusted the HTTP
status would have "succeeded" on seven non-payloads. This is the same trap
recorded on #832 and it recurred here.

### 1.3 Which corpus rows these are

| basename | corpus rows | corpus md5 | upstream md5 | verdict |
|---|---:|---|---|---|
| `apbtfw10.tlv` | 29 | `42a31bb8…` | `42a31bb8…` | **byte-identical** |
| `apnv10.bin` | 29 | `4905d516…` | `4905d516…` | **byte-identical** |

58 corpus rows across 29 devices are covered by real, verified bytes. That is
the strongest corpus link any `bt` work has established: not a size class, not
a name match, but an md5 equality against a file fetched from `linux-firmware`.

**What it does not prove `[N]`.** The other 387 `bt` rows are **not** covered.
`apbtfw11.tlv` and `crbtfw21.tlv` exist upstream but their upstream md5s do not
appear in the corpus (the corpus carries 16 and 15 distinct md5s respectively
under those names, none matching), so those are different builds. `crbtfw20.tlv`
and `crbtfw11.tlv` are 404 upstream under those names. The 62-row
`bluetooth.img` (93,999,104 B — 81.22 % of family bytes) is a filesystem image,
not a TLV container, and is untouched here.

---

## 2. The trailer length law `[F]`

The type_len body of a patch file is `patch header + payload + trailer`.
`total_size` covers header + payload only, so the trailer is exactly
`type_len - total_size` bytes. Measured:

| file | `type_len` | `total_size` | `data_length` | `total_size - 24 - data_length` | `type_len - total_size` |
|---|---:|---:|---:|---:|---:|
| `apbtfw10.tlv` | 56,048 | 55,792 | 55,768 | 0 | **256** |
| `apbtfw11.tlv` | 225,232 | 224,976 | 224,952 | 0 | **256** |
| `crbtfw21.tlv` | 177,056 | 176,800 | 176,776 | 0 | **256** |
| `crbtfw32.tlv` | 117,660 | 117,628 | 117,592 | 12 | **32** |
| `msbtfw11.tlv` | 190,292 | 190,260 | 190,224 | 12 | **32** |

Two things fall out, and both matter.

**First, `total_size == 24 + data_length` holds 5/5.** The header is exactly
self-describing. The 12-byte residue on the two `signature == 0` files is
*because* their trailer is 32 rather than 256 — the field arithmetic is
unaffected, and a parser that assumed the residue must be zero would wrongly
reject two of five valid payloads.

**Second, the trailer length is selected by the `signature` byte.**

| `signature` | files | trailer length | consistent |
|---:|---:|---:|---|
| 0 | 2 | 32 B | 2 / 2 |
| 2 | 3 | 256 B | 3 / 3 |

32 bytes is 256 bits; 256 bytes is 2,048 bits. Both are the natural digest and
RSA-2048 output sizes, which is why the length law alone is suggestive but not
conclusive — see §3 and §4.

### 2.1 What the kernel does with it `[F]`

Nothing. `grep -n signature btqca.c` over the 26,363-byte fetched driver returns
exactly **one** hit:

```
346:		       tlv_patch->signature);
```

which is the argument list of a `BT_DBG` print. `total_size` likewise appears
only in a print (line 340). The loader then transmits the **whole file**,
container header and trailer included, in 243-byte segments
(`MAX_SIZE_PER_TLV_SEGMENT`, `btqca.h:18`), and never compares `total_size` to
`type_len` or to the file size.

Consequence, and it is the practical point: **the trailer is transmitted to the
controller but never validated by the host driver.** A replacement implementation
that emits the correct container and the correct trailer digest would satisfy
every check the mainline kernel performs; whether the *controller* enforces the
trailer is not observable without hardware `[U]`.

---

## 3. The `signature == 0` trailer is a SHA-256 `[F]`

For the two `signature == 0` files, the 32-byte trailer is **byte-exact**
`SHA-256(body[:total_size])`, where `body` is the type_len body starting at the
24-byte patch header.

| file | trailer sha256 | `sha256(body[:total_size])` | equal |
|---|---|---|---|
| `crbtfw32.tlv` | `2a199a52cf2cf8dd…` | `2a199a52cf2cf8dd…` | **yes** |
| `msbtfw11.tlv` | `d5e1da7b1b16450a…` | `d5e1da7b1b16450a…` | **yes** |

Tested and rejected as explanations:

- **Not reversed.** `tail[::-1] == sha256(...)` is `False` on both, so this is
  not an endianness artefact.
- **Not a hash of the payload alone.** `sha256(body[24:total_size])`,
  `sha256(body[24:])` and `sha256(whole file)` all fail on both.
- **Not a coincidence of the fixture.** Both are real upstream bytes, and one
  of the two basenames (`apnv10.bin`'s sibling `apbtfw10.tlv`) is itself a
  corpus-identical file, so the family is genuinely in the fleet.

This is the only cryptographic property in the whole `bt` family that can be
**confirmed** from public material. It is also the one thing a clean-room
replacement can check about itself: regenerate the trailer and compare.

**Limit `[N]`.** Two files is a small sample. The law is stated for
`signature == 0` and holds 2/2; it is not stated as universal, and the parser
reports a refutation rather than assuming it (see §6).

---

## 4. The `signature == 2` trailer is not `[I]`

The three 256-byte trailers are **not** a digest of anything in the file. Tested
against `sha256(body[:total_size])`, `sha256(body[24:total_size])`,
`sha256(body[24:])` and `sha256(whole file)`: no match on any of the three.

Measured properties:

| file | length | entropy (bits/byte) | ceiling for n=256 | all zero | all `0xFF` |
|---|---:|---:|---:|---|---|
| `apbtfw10.tlv` | 256 | 7.1832 | 8.0 | no | no |
| `apbtfw11.tlv` | 256 | 7.1764 | 8.0 | no | no |
| `crbtfw21.tlv` | 256 | 7.1746 | 8.0 | no | no |

All three are 253–256 non-zero bytes out of 256. Internal 32-, 64- and 128-byte
chunks are all distinct, so the block is not a repetition of one shorter value.

**`[H]` It is consistent with an RSA-2048 signature over the body.** 256 bytes
is exactly 2,048 bits; the content is high-entropy and not padded with zeros or
`0xFF`; and the trailer is excluded from `total_size`, which is what a signature
over the covered region would require.

**`[N]` I cannot confirm that, and I will not assert it.** The vendor public key
is not public. There is no way to distinguish "RSA-2048 signature" from
"256 bytes of opaque attestation data" from "256 bytes of high-entropy filler"
using only the files. The falsifiable test is named so that a future reader with
a key can settle it in one command:

```
RSA_verify(pubkey, sha256(body[:total_size]), trailer)  ->  valid?
```

The parser records `kind: opaque-high-entropy`, `confidence: [I]`, and the note
carrying that test. It does not label the field "RSA".

**Why the entropy number needs a ceiling next to it.** A 32-byte sample can
never exceed `log2(32) = 5.0` bits/byte, so reporting "4.9 bits/byte" for the
`signature == 0` trailer without the ceiling would make a random 32-byte block
look structurally different from a random 256-byte one when it is not. The
parser therefore reports `entropy_ceiling` alongside every entropy figure, and
there is a test pinning both.

---

## 5. The type-3 record inside a type-4 NVM envelope `[F]`

The committed note says the type-3 set is "unknown content" and that the kernel
"skips the type-3 set entirely". The second half is correct. The first half is
now falsifiable, and it is false in a useful way.

A type-4 NVM envelope contains **exactly two inner records** on all three
enveloped files measured:

| file | envelope body | record 1 | record 2 | closes exactly |
|---|---:|---|---|---|
| `apnv10.bin` | 1,239 | type 2, 288 B, 9 tags | type 3, 943 B, 12 tags | yes |
| `apnv11.bin` | 4,874 | type 2, 3,558 B, 45 tags | type 3, 1,308 B, 15 tags | yes |
| `crnv21.bin` | 4,583 | type 2, 3,575 B, 44 tags | type 3, 1,000 B, 14 tags | yes |

The type-3 record's **body is itself a clean `struct tlv_type_nvm` stride** —
12-byte prefix (`tag_id u16, tag_len u16, reserve1 u32, reserve2 u32`) followed
by `tag_len` bytes, repeating until the declared length is consumed. It closes
**exactly**, remainder 0, on 3/3. `reserve1` and `reserve2` are zero on all 41
type-3 tags measured, matching the type-2 convention.

`htnv20.bin` is the counter-example that keeps this honest: it is a **top-level
type-2** with no type-4 envelope, 53 tags, closing exactly. So the envelope is
not mandatory, and a parser must handle both shapes.

### 5.1 The type-3 tag surface

16 distinct tag ids across the three files. Lengths are **stable across files**
for 15 of 16 (`tag 22` varies 33/34/34):

| tag | length | tag | length | tag | length |
|---:|---:|---:|---:|---:|---:|
| 22 | 33–34 | 37 | 37 | 68 | 20 |
| 30 | 244 | 38 | 6 | 69 | 182 |
| 31 | 5 | 40 | 14 | 72 | 9 |
| 46 | 59 | 42 | 20 | 74 | 63 |
| 64 | 12 | 44 | 58 | 76 | 128 |
| 77 | 249 | | | | |

Seven ids appear in **both** the type-2 and type-3 sets: `22, 31, 37, 38, 42,
44, 64`. Forty-four appear only in type-2; nine appear only in type-3 (`30, 40,
46, 68, 69, 72, 74, 76, 77`). The two surfaces are largely disjoint, which is
the evidence that type-3 is not a duplicate of type-2 — it carries its own tag
namespace.

**`[U]` What the type-3 tags mean is unknown.** No public source names them.
`btqca.c` reads the first type-2 set and returns; the type-3 record is never
touched. This note reports the surface, its stability, and its separateness from
type-2 — and stops there. Inventing names would be the failure mode the evidence
classes exist to prevent.

---

## 6. Rule 1 — corrections to committed text

`research/fleet/qca-bt-format.md` line 73 states:

> Every patch file carries a **256-byte tail after `total_size`** (0.4-1.2%
> zero bytes — content, not padding). Unknown role: attestation/
> signature/manifest — open item.

**Two false statements, corrected in place.**

**`[F]` "Every patch file carries a 256-byte tail" is false.** Two of the five
measured payloads carry a **32-byte** tail, and those are precisely the two whose
tail is a verifiable SHA-256. The word "every" made a 2-of-5 minority into a
universal, and it would have caused a parser to mis-slice 40 % of real files.

**`[F]` The zero-byte fraction is not "0.4-1.2 %".** Measured on the three
256-byte trailers: **1.17 %, 0.00 %, 0.00 %**. Two of the three contain no zero
byte at all. The original range does not describe the set it was applied to.

Open item 3 in the same file, "The 256-byte patch tails (role unknown)", is
**partly closed**: the 32-byte form now has a known role (SHA-256 of the covered
body) and a verified test; the 256-byte form now has a known length law, a known
selection rule (`signature == 2`) and a measured entropy, but **still no known
role**. The note says that split rather than claiming the item closed.

`implementations/qca-bt/README.md` carries the same two `[OPEN]` items —
"whether the cr/ap fleet files carry 24-byte or vendor-extended patch headers"
and the tail role. The first is now answered for every file measured: **the
24-byte header decodes correctly on 5/5 and no vendor extension is needed to
explain the file**, because the extra bytes are a *trailer*, not a longer header.
That distinction is the actual resolution — the "vendor-extended header"
hypothesis and the "256-byte tail" observation were two descriptions of the same
bytes, and the trailer law settles which one it is.

---

## 7. Census `[F]`

`blob_family=bt`, from `upstream-contribution/blob-database/coverage-matrix.csv`
(33,917 rows / 69,797,539,502 B corpus-wide):

| quantity | value |
|---|---:|
| `bt` rows | **445** |
| `bt` bytes | **115,730,553** |
| `bt` devices | **73** |
| `bt` distinct basenames | **33** |
| share of corpus rows | 1.3120 % |
| share of corpus bytes | 0.1658 % |
| rank by bytes | **#8 of 9** |
| rank by rows | **#9 of 9** |

Composition by extension:

| group | rows | bytes | basenames | % rows | % bytes |
|---|---:|---:|---:|---:|---:|
| `.tlv` | 167 | 19,723,120 | 9 | 37.53 % | 17.04 % |
| `.bin` / `.bNN` | 207 | 2,007,977 | 21 | 46.52 % | 1.74 % |
| `.ver` | 9 | 352 | 2 | 2.02 % | 0.00 % |
| `bluetooth.img` | 62 | 93,999,104 | 1 | 13.93 % | **81.22 %** |

**The byte distribution is the thing worth noticing.** One basename,
`bluetooth.img`, is 81.22 % of family bytes and is a filesystem image, not a TLV
container — so this note's grammar covers 17.04 % of `bt` bytes and 37.53 % of
`bt` rows. Saying "the `bt` family is specified" would be wrong; the honest
statement is that the TLV patch and NVM containers are specified and the image
is a different problem.

Per-basename md5 spread shows where the fleet actually differs:

| basename | rows | distinct md5s |
|---|---:|---:|
| `apbtfw10.tlv` | 29 | **1** |
| `crbtfw20.tlv` | 29 | **1** |
| `crbtfw11.tlv` | 29 | **1** |
| `apnv10.bin` | 29 | **1** |
| `apbtfw11.tlv` | 29 | **16** |
| `crbtfw21.tlv` | 29 | **15** |
| `crbtfw32.tlv` | 8 | 5 |
| `msbtfw11.tlv` | 6 | 4 |
| `msbtfw12.tlv` | 3 | 3 |

The 2.0-generation files are single-build across all 29 devices; the 2.1 and
3.2 generations carry 15–16 different builds under one basename. A grammar
verified on one 2.1 build is verified on one of sixteen — which is exactly why
the length law and the digest law are stated as laws with sample counts attached
rather than as facts about "the file".

---

## 8. Honest negatives

`[N]` **The 256-byte trailer's role is unknown.** Length law and entropy
measured; meaning not established; RSA-2048 is a hypothesis with a named
falsifying test, not a finding.

`[N]` **No vendor key exists publicly**, so no signature in this family can be
verified. The `signature == 0` digest is the sole exception because a SHA-256
needs no key.

`[N]` **387 of 445 `bt` rows are not covered by verified bytes.** The two
byte-identical basenames cover 58 rows / 29 devices. Everything else is either a
different build than the upstream file of the same name, a 404 upstream, or the
`bluetooth.img` image.

`[N]` **`bluetooth.img` (81.22 % of family bytes) is untouched.** It is a
filesystem image; the `tools/fat_extract.py` walker mentioned in the committed
note was used for a prior extraction and is not re-exercised here.

`[N]` **The `signature == 0` law rests on two files.** 2/2 is a law stated with
its sample count, not a universal. The parser reports a refutation
(`sha256-body-unverified`, class `[N]`, diagnostic `trailer-digest-mismatch`)
when a `signature == 0` file's trailer is not the digest, and there is a fixture
and a test for exactly that case.

`[N]` **Type-3 tag meanings are unknown.** Surface, stability and separateness
from type-2 reported; names not invented.

`[N]` **Whether the controller enforces the trailer is unobservable without
hardware.** The host driver does not check it; the controller's behaviour on a
wrong trailer is `[U]`.

`[N]` **Seven upstream paths return 3,265-byte HTML error pages** under the
matrix names. Recorded so a future reader does not repeat the fetch expecting
success.

`[U]` **Why `signature` takes values 0 and 2 and not 1.** Two values observed,
no file with `signature == 1` found upstream. The parser treats any value
outside `{0, 2}` as `unobserved-signature-value` / `[U]` rather than guessing.

---

## 9. Method

- Every payload was size-checked and magic-checked before use. The HTML 404 page
  is 3,265 B with magic `0x4f44213c`; the firmware magic is `0x01f0da00`-class
  (`type_len` with type 1).
- `SHA-256` comparisons are on exact bytes, and each was also tested reversed to
  exclude an endianness coincidence.
- Entropy is Shannon over the byte histogram, always reported with the
  sample-size ceiling `log2(min(n, 256))`.
- The trailer walk uses `type_len` for the body end and `total_size` for the
  trailer start, so a file whose `type_len` disagrees with its size is caught by
  the existing `length-field-mismatch` diagnostic rather than silently
  mis-sliced.
- The type-4 envelope walk uses the **envelope's own length field** for its end
  boundary. An earlier version of this measurement walked the whole file and
  mis-read `htnv20.bin`'s first tag as a record header, producing a phantom
  type-2 record of 1,536 B. That error is recorded here because it is the exact
  failure mode the note warns about: a loop that assumed a container shape
  instead of reading the length field.

---

## 10. Open items

1. **The 256-byte trailer's role.** Needs a vendor key or a public CSF/attestation
   spec. Falsifying test named in §4.
2. **`signature == 1`.** No file with that value found; the meaning of the gap
   between 0 and 2 is `[U]`.
3. **Type-3 tag meanings.** 16 ids, stable lengths, no public names.
4. **`bluetooth.img`** — 93,999,104 B, 81.22 % of family bytes, a filesystem
   image. Out of scope for a container grammar.
5. **The 387 uncovered `bt` rows** — mostly 2.1-generation builds whose md5s do
   not match the upstream file of the same name.
6. **Controller-side trailer enforcement** — needs hardware.
