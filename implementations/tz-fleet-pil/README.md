# TZ PIL stem probe (OnePlus_8, issue #1508)

Clean-room, stdlib-only Python 3 probe for the 12 OnePlus_8 TZ PIL stems.

- `pil_probe.py` parses ELF32/ELF64 `.mdt` headers, discovers the SHA-384
  digest table by locating `SHA-384(b00)`, verifies one 48-byte slot per
  program header, and checks the phdr↔`bNN` 1:1 size law.
- `make_fixture.py` builds synthetic stems for ARM (ELF32, phnum 6/8),
  AArch64 (ELF64, phnum 6/8) and three distinct digest-table offsets.
- `test_pil_probe.py` — 10 unittest cases; run
  `python3 -I implementations/tz-fleet-pil/test_pil_probe.py`.

Verified on 12 real stems from `data-fetch/second-device/instantnoodle/`:
12/12 `all_segments_hashed=True` and 12/12 `all_phdrs_mapped=True`. No
proprietary bytes are committed; fixtures are generated. Signature validity
and hash-header word semantics remain `[U]`.
