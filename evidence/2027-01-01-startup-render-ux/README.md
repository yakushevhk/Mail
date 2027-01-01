# January 1 startup/render/UX evidence

Exact application commit: `225c29adfea1c60afaeb33e528e0cb9b415956bb`  
Exact validation binary SHA-256: `be617d4db1946f2711c79c259bcb5f7849626fe8d1f287435fc6a624348a42bf`

This evidence tree uses deterministic synthetic fixtures only. No real account, credential, mailbox, OAuth flow, external endpoint, production deployment, or network mail send is present.

## Layout

- `perf/` — paired n=30 shell startup/RSS CSVs, high-resolution startup event CSVs, strace phase archive, actual-keystroke query CSV/captures, focused/full benchmark output, index-memory probes, exact CI log extracts, and the completed 30-minute active+idle soak data.
- `native/shots/` — 93 fresh interaction captures from the exact validation binary.
- `native/static-before/` and `native/static-after/` — exact 320/390/768/1280/1440/1920 dark+light baseline/final native captures.
- `native/physical/matrix.md` — 114-row physical verification matrix: 111 PASS / 0 FAIL / 3 BLOCKED.
- `native/evidence/` — binary/static/interaction hashes, matrix reference check, exported synthetic attachment, static pixel-difference summary, and physical driver log.
- `native/drivers/` — exact scripts used to drive the native X11 windows.
- `run-final-validation.sh` — the ordered local validation sequence used after the exact final release build; it assumes the exact baseline/current binaries documented in the report.

## Measurement caveats

Window-visible startup is not compositor frame-present timing. First-content and keystroke measurements are observable X11 capture upper bounds that include capture, PNG encode, pixel comparison, polling, input delivery, rendering, and scheduling. The shell startup harness remains the required apples-to-apples harness even though it has external-process polling/scheduler quantization.

The three blocked matrix rows are OS theme query, external AT-SPI tree inspection, and exact input-to-present timing. They are harness/platform limitations and are not counted as passes.
