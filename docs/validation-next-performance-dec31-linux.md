# Linux validation — December 31 next performance and transport readiness

**Exact application commit:** `37f4d45994eeb56ea36d1d5c79729d33d8fc46c6`  
**Exact tested binary SHA-256:** `71211ba6cb0a6638b3c5c956fabebe2349f09013fe723d0f1d37094f22661b13`  
**Environment:** Linux X11/VNC session VM, Blood `0.0.26`, Clang 19, deterministic synthetic fixtures only.

This round did not connect Gmail, IMAP, SMTP, OAuth, or any mail endpoint. No real account, credential, key, certificate, user mail, production setting, paid runner, external transfer, merge, or deployment was used.

## Verdict summary

| Area | Verdict | Exact result |
|---|---|---|
| Automated correctness | **PASS** | `blood check` pass, `blood lint` 0 findings, `blood test` 180/180, `blood bench` 17/17 in exact application CI |
| Exact application CI | **PASS** | [run 53011957450](https://github.com/yakushevhk/Mail/actions/runs/53011957450), commit `37f4d45`, success |
| Synthetic transport readiness | **PASS** | existing deterministic loopback lifecycle, auth/reconnection, retry/deadline/cancellation, malformed bounded parsing, UID/idempotency, drafts/outbox/offline state coverage retained; 180/180 tests pass |
| Production Gmail/IMAP/OAuth transport | **BLOCKED** | reviewed mail-grade TLS certificate/hostname/platform-root/deadline/cancellation evidence is still unavailable; exact API/test-vector requirements are documented |
| 1k warm RSS | **FAIL** | paired median `164692 KiB` vs `<=164668 KiB` — missed by 24 KiB despite a 1136 KiB baseline reduction |
| 50k warm RSS | **PASS** | paired median `173848 KiB` vs `<=180904 KiB` |
| 100k warm RSS | **PASS** | paired median `183316 KiB` vs `<=192748 KiB` |
| Startup proxy at 50k/100k | **FAIL** | final paired medians `30→31 ms` at 50k and `50→49 ms` at 100k; neither <=29 ms nor >=20% same-feature improvement is met |
| Startup proxy at 1k | **FAIL** | paired median `33 ms` vs `<=29 ms`; no improvement in the final n=15 run |
| Exact local search p95 | **PASS** | focused local exact 100k p95 `0.000452 ms` vs `<=2.90 ms` after inverse indexing |
| Broad local search p95 | **PASS** | focused local broad 100k p95 `2.283128 ms` vs `<=2.70 ms`; hosted CI p95 `1.172673 ms` |
| 50k/100k 30-minute soak | **PASS with caveat** | fully idle RSS exactly flat `178360/188004 KiB`, mean idle CPU `0.004%`, median `0.000%`, threads exactly 36; active-input realization growth is reported, not hidden |
| Native physical matrix | **PASS with harness BLOCKED rows** | 110 PASS / 0 FAIL / 3 BLOCKED across 113 rows; blocked harness rows are not counted as pass |

## Application changes measured here

Four commits form the optimization sequence:

1. `b1b45e2cfff8efc56401f9202ab6a526e1899908` — packed fixed-height virtual row tags, a compact mail-specific virtual list, direct newest-mode row construction, and viewport-aware realization.
2. `1730adb5d9a7152bd1799398c96cbd281f085744` — conservative chrome-aware viewport estimation and asymmetric overscan.
3. `ca794ce052360ea4482d8b40be8bbde454e1db76` — removal of trailing overscan after proving that scroll offsets are applied synchronously before drawing; leading overscan remains for upward scroll and viewport-anchor semantics.
4. `37f4d45994eeb56ea36d1d5c79729d33d8fc46c6` — decimal-prefix-aware inverse indexing for exact generated-subject search in unmodified scaled fixtures, with full-scan fallback after non-generated threads are added.

These are not cosmetic changes. The static before/after captures are expected to be visually identical and are used as regression evidence.

## Performance evidence

### Paired n=15 process measurements

Baseline is exact prior application `27d446a7eaf9f5f4c2400087321125701b0fe2f7`; current is exact `37f4d45`. Fifteen alternating paired runs per fixture used the same host, display, config/state isolation, and measurement script. Window-visible startup is a proxy, not frame-present timing.

| Fixture | Build | Startup median/mean | RSS median | PSS median | Threads | Idle CPU median |
|---:|---|---:|---:|---:|---:|---:|
| 1k | baseline | 31 ms / 34.200 ms | 165828 KiB | 106935 KiB | 36 | 0.000% |
| 1k | final | 33 ms / 34.800 ms | 164692 KiB | 105816 KiB | 36 | 0.000% |
| 50k | baseline | 30 ms / 35.267 ms | 176624 KiB | 117643 KiB | 36 | 0.000% |
| 50k | final | 31 ms / 34.400 ms | 173848 KiB | 114972 KiB | 36 | 0.000% |
| 100k | baseline | 50 ms / 55.200 ms | 187796 KiB | 128865 KiB | 36 | 0.000% |
| 100k | final | 49 ms / 51.933 ms | 183316 KiB | 124273 KiB | 36 | 0.000% |

Final direct startup medians do not show the required improvement: paired delta medians are `+2 ms` at 1k, `0 ms` at 50k, and `−2 ms` at 100k. The absolute `<=29 ms` target is missed at every scale and the alternative `>=20%` same-feature improvement is not met. Earlier `ca794ce` exploratory/pairing batches showed larger apparent improvements, but exact final-binary evidence is noisy and is reported as a miss rather than selectively reused as a pass.

Raw CSVs and target evaluation are in [`../evidence/2026-12-31-next-performance/perf/`](../evidence/2026-12-31-next-performance/perf/).

### Search/query benchmarks

The final inverse-index commit changes exact generated-subject search materially. Focused local n=80 results:

| Workload | Median | p95 | Verdict |
|---|---:|---:|---|
| 100k exact typed search | 0.000387 ms | 0.000452 ms | PASS vs <=2.90 ms |
| 100k direct virtual exact search | 0.000354 ms | 0.000392 ms | PASS |
| 100k broad prefix typed search | 1.529115 ms | 2.283128 ms | PASS vs <=2.70 ms |

Exact hosted CI [run 53011957450](https://github.com/yakushevhk/Mail/actions/runs/53011957450) independently passed: exact typed p95 `0.000410 ms`, direct virtual exact p95 `0.000539 ms`, and broad prefix p95 `1.172673 ms`. The exact fast path is specific to the deterministic scaled fixture and falls back to the full scan once non-generated threads are present; it is evidence for indexed-cache architecture, not proof of real-provider search performance. Raw outputs are committed. An earlier `@inline` experiment was explicitly rejected and reverted because it did not produce a reproducible improvement.

### Thirty-minute active+idle soak

The exact concurrent 50k/100k process soak ran for 1800 seconds with real X11 key input during the first half and no input during the second half. Results:

| Scale | Warm/active RSS behavior | Fully idle RSS | Fully idle CPU | Threads | Ceiling verdict |
|---:|---|---|---|---|---|
| 50k | sample-1 warm `177700 KiB` → final `178360 KiB` (+660 KiB during active input realization) | exactly flat `178360 KiB`, span 0 KiB | mean `0.004%`, median `0.000%`, max interval `0.033%` | exactly 36 after startup | PASS vs <=180904 KiB |
| 100k | sample-1 warm `187744 KiB` → final `188004 KiB` (+260 KiB during active input realization) | exactly flat `188004 KiB`, span 0 KiB | mean `0.004%`, median `0.000%`, max interval `0.033%` | exactly 36 after startup | PASS vs <=192748 KiB |

This is not claimed as flat RSS across the whole cold-start+active-input window: active realization produced the small bounded increases above. The steady-state requirement is supported by exactly flat fully idle RSS and no sustained idle CPU. The whole-window positive slope in `scripts/analyze_active_soak.py` spans those active-input realization steps, so it is not evidence of continuing idle growth. Raw CSV, process logs, and both analyses are in [`../evidence/2026-12-31-next-performance/perf/`](../evidence/2026-12-31-next-performance/perf/).

## Transport/TLS readiness

No real transport was enabled. The audit now records both the exact `std.sys.TlsRoots` / `std.sys.RootSource` boundary and the inspectable first-party `tls`/`tls.io` API shape. The cached packages expose X.509 path validation, SAN DNS/IP verification, platform roots, non-blocking handshake deadlines, manual event-loop cancellation ownership, close/cancellation, backpressure, close_notify, and truncation semantics. Production transport nevertheless remains blocked because both packages declare themselves early pre-alpha and unaudited, OCSP/CRL revocation is explicitly absent, and cross-platform/root-store/constant-time assurance is incomplete.

The exact `37f4d45` validation binary was launched under `strace`: 11 observed `connect` calls were local Unix desktop/X11/nscd plumbing and there were zero IPv4/IPv6 endpoint connection attempts. Raw output and the connect-family summary are in [`../evidence/2026-12-31-next-performance/native/evidence/`](../evidence/2026-12-31-next-performance/native/evidence/).

Exact requirements remain in [`transport-readiness-dec31.md`](transport-readiness-dec31.md) and [`tls-boundary-audit.md`](tls-boundary-audit.md). The transport-disabled UI and synthetic loopback fixture behavior remain intact. Regression coverage explicitly includes deterministic pagination/offline backoff/cancellation, reconnect cursor preservation, UIDVALIDITY generation invalidation, duplicate replay suppression, repeated SMTP retry idempotency, crash/restart cursor recovery, draft-generation reconciliation, malformed IMAP/SMTP/HTTP-shaped parser input, corrupted MIME/truncated draft data, and exactly-once loopback send completion.

## Native physical evidence

Exact final matrix: **110 PASS / 0 FAIL / 3 BLOCKED across 113 rows**. The blocked rows are OS theme query, external AT-SPI tree inspection, and exact input-to-present timing; they are harness/platform evidence gaps and are not counted as passes.

Static captures cover exact widths 320/390/768/1280/1440/1920 in dark and light. All 12 before/after pairs are byte-identical because the changes are non-cosmetic virtualization/cache behavior. All 89 matrix-referenced interaction captures were regenerated on the exact final binary. Seventy-six of 85 overlapping deterministic interaction captures are byte-identical to the previously inspected transport-round evidence; the differing captures were inspected directly. First-pass coordinate false negatives were corrected and recaptured on the same binary for unified-account selection, multi-select checkbox position, explicit draft resume, local demo send, and Sent projection. Additional exact-current 1k virtual-scroll captures verify that initial, PageDown, deep-scroll, PageUp, search, and search-open states fill the list viewport without a blank bottom.

Row-level evidence is in [`../evidence/2026-12-31-next-performance/native/physical/matrix.md`](../evidence/2026-12-31-next-performance/native/physical/matrix.md); freshness, hashes, driver scripts, and verification notes are in [`../evidence/2026-12-31-next-performance/native/evidence/`](../evidence/2026-12-31-next-performance/native/evidence/).

## Honest limitations

- startup targets are missed at 1k/50k/100k; startup remains a window-visibility proxy rather than frame-present timing.
- exact search results are specific to the deterministic scaled fixture index path; they are not real-provider search performance proof.
- 1k RSS misses the ceiling by 24 KiB in the exact paired run despite a 1136 KiB reduction from baseline.
- macOS/Windows runtime validation remains blocked without real authorized machines.
- live platform IME/Cyrillic committed input remains blocked in this Linux VNC harness.
- exact input-to-present timing and exact render-node/allocation counters remain unsupported.
- OS theme query is unsupported in Blood 0.0.26.
- synthetic loopback readiness is not provider interoperability proof.
- real Gmail/IMAP/SMTP/OAuth/network/send remain disabled pending the exact upstream evidence in [`transport-readiness-dec31.md`](transport-readiness-dec31.md).
