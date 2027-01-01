# January 2 first-content validation evidence

Raw reproducible evidence for the first-visible-content, startup/RSS, input-latency, native-interaction, and soak round. Deterministic synthetic fixtures only; no real accounts, credentials, OAuth, external mail, network send, deployment, or production data.

## Layout

- `perf/startup-events-{1000,50000,100000}-n30.csv` — paired direct-XCB first-content phase measurements with CPU/fault snapshots.
- `perf/*-analysis.txt` and `perf/first-content-summary.txt` — derived medians/means/paired ratios for those raw CSVs.
- `perf/paired-startup-rss-*-n30.csv` — required shell-harness paired startup/RSS/PSS/thread/idle-CPU measurements.
- `perf/input-realistic-100k-{baseline,current}.csv` — direct-XCB actual-input warm/cold query latency probes.
- `perf/broad-prefix-local-n120.log`, `perf/warm-incremental-local-n60*.log` — focused sustained latency benches.
- `perf/bench-final.txt` — full benchmark inventory output.
- `perf/soak-final-active/` — exact 30-minute active-input then idle concurrent 50k/100k RSS/CPU/thread soak output, logs, and analyzer.
- `perf/final-local-gates.txt` — final local check/lint/test output.
- `ci/` — exact hosted CI artifact text for check/lint/tests/benches/binary hash.
- `native/drivers/` — executable X11 interaction/capture drivers used for this exact round.
- `native/shots/`, `native/static-before/`, `native/static-after/` — real native window captures.
- `native/physical/matrix.md` — row-level 114-case physical matrix and blocked harness rows.
- `native/evidence/shots-sha256.txt`, `binary-sha256.txt`, `matrix-check.txt`, `physical-run.log` — exact capture/binary hashes, reference validation, and driver return-code log.
- `native/evidence/strace-final-4b31dee*.txt` — exact-final connect-syscall audit: zero IPv4/IPv6 endpoint connection attempts; only local AF_UNIX X11/nscd plumbing.

Measurement caveats are part of the evidence: XCB capture/hashing is an observable upper bound with polling quantization, not compositor frame-present timing; shell startup is window visibility, not first paint; benchmark timings are shared-host evidence and raw noise is retained rather than trimmed away.
