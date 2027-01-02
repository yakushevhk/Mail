# 2027-01-02 UX/accessibility validation evidence

This directory contains raw reproducible evidence for the compact bulk-action,
keyboard-focus, accessible-name, message-hierarchy, responsive compose/search,
narrow empty/error copy-layout, and performance-preservation round.

Exact application head during native validation: `53f278231fc8ed9b087dd06c6531964e84c16fa8`  
Exact validation binary: `/tmp/bloodmail-jan02-ux-final`  
Binary SHA256: `44504dd945cc819f8ba461956610cbf251e7647b1b6fd8dd3d7ee0c4cdbacdad`

Key subdirectories:

- `perf/` — paired direct-XCB first-content, shell startup/RSS, positive-query
  input-capture, benchmark, and analysis output.
- `native/drivers/` — executable physical X11 drivers used for the matrix.
- `native/shots/` — fresh interaction captures on the exact validation binary.
- `native/static-before/` and `native/static-after/` — paired static width/theme
  captures at 320, 390, 768, 1280, 1440, and 1920 px in dark and light themes.
- `native/physical/matrix.md` — row-by-row physical verification matrix.
- `native/evidence/physical-run.log` — raw exact-final driver transcript; 16/16
  stages exited `rc=0`.
- `native/evidence/shots-sha256.txt` — SHA256 hashes for 109 fresh interaction
  captures referenced by the matrix.
- `native/evidence/matrix-reference-check.txt` — reference integrity check: 134
  matrix PNG references, 119 unique files, zero missing.

Exact-final matrix result: 119 PASS / 0 FAIL / 3 BLOCKED across 122 rows. The
three blocked rows are external AT-SPI inspection, exact input-to-present timing,
and OS theme query; they are harness/platform limitations and are not counted as
passes.

All fixtures are deterministic synthetic local data. TLS/IMAP/SMTP/OAuth remain
fail-closed; no credentials, real user mail, external endpoint, send, deploy,
merge, paid runner, or external side effect is part of this evidence.
