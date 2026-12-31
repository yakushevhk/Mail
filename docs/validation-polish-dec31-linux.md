# December 31 polish/performance validation (Linux)

Application commit: `6e43d0c39f164dc4bf4693e04a9fc9c91278d091`  
Exact final local interactive/performance binary SHA-256: `597b968d848aa89e62f3bfda3a2f62b121e8332c851affd2ee5cbbd5cd203fa3` (default `blood build` harness artifact, the same build mode as the baseline measurements)  
Exact baseline application: `3aedb9a75ee673038ccdf53deb2e9cf86eddc2f4`  
Exact baseline binary SHA-256: `f1757315a6568cb64a7d534c6bc4afc468fd1f5dded02c9b8467c66df82be191`  
Exact hosted CI: [run 52881134011](https://github.com/yakushevhk/Mail/actions/runs/52881134011) — success; CI release binary SHA-256 `03dbb0e0db1fcb90492c13d7afd81575bc6a5d2b7930447ca164570e71f45ef6`

PASS below means a native Linux binary was driven or measured on this machine. It does not mean a screenshot was generated from mock markup. The comprehensive control/state matrix below was run on the exact final binary; older matrices are retained only as defect history and are not counted as current final passes.

## Gates

| Gate | Result |
|---|---|
| `blood check` | PASS |
| `blood lint` | PASS, 0 findings |
| `blood test` | PASS, 168/168 |
| `blood bench` | PASS, 17 benchmark entry points |
| release build | PASS |
| exact hosted CI for `6e43d0c` | PASS |
| exact final binary identity | PASS, SHA-256 verified before/after physical testing |

## Physical interaction evidence

Comprehensive exact-final matrix: [`../evidence/2026-12-31-polish/native/physical/comprehensive-6e43/matrix.md`](../evidence/2026-12-31-polish/native/physical/comprehensive-6e43/matrix.md)  
Recording: [`../evidence/2026-12-31-polish/native/physical/comprehensive-6e43/physical-validation.mp4`](../evidence/2026-12-31-polish/native/physical/comprehensive-6e43/physical-validation.mp4)  
Focused exact-final regression matrix: [`../evidence/2026-12-31-polish/native/physical/exact-final/matrix.md`](../evidence/2026-12-31-polish/native/physical/exact-final/matrix.md)

| Matrix | Binary | Result |
|---|---|---:|
| Comprehensive control/state matrix | final binary `597b968d…` | **101 PASS / 0 FAIL / 2 BLOCKED across 103 rows** |
| Exact-final defect/label/memo matrix | final binary `597b968d…` | **18 PASS / 0 FAIL / 0 BLOCKED** |
| Historical broad control/state matrix | pre-fix visual/performance binary `327ba0ca…` | 88 PASS / 0 FAIL / 2 BLOCKED across 90 rows |
| Historical focused regression matrix | intermediate binary `55de08cb…` | 42 PASS / 2 FAIL / 0 BLOCKED across 44 rows |

The comprehensive 103-row matrix physically exercised exact final native windows across 320/390/768/1280/1440 dark and light, narrow navigation/composer, desktop panes and resizing, search/filter/sort, reader/thread actions, reply/reply-all/forward, drafts, attachments/import/export, settings, offline/loading/error/cancel, keyboard paging, splitter persistence, composer input isolation, narrow metadata, virtual labels, undo, and memo identity. Rows 18 and 69 initially appeared as automation false negatives because screenshot-derived coordinates missed small composer controls. Independent real X11 window-relative physical retests on the same exact binary passed both rows; original miss captures, passing retest captures, methodology, and SHA-256s are preserved in [`evidence/coordinate-retest-notes.txt`](../evidence/2026-12-31-polish/native/physical/comprehensive-6e43/evidence/coordinate-retest-notes.txt). No application defect is hidden by that correction.

The two failures in the historical intermediate 44-row matrix were real defects and were fixed: composer click-through mutated background star/read state, and narrow sender metadata split `<ada@bloodmail.de` / `v>` mid-token. The final matrices verify those fixes rather than waiving them.

The two comprehensive-matrix BLOCKED rows are platform/harness limits, not observed app failures:

- true OS-theme following, because Blood 0.0.26 exposes no OS theme query;
- external AT-SPI/accessibility-tree inspection, unavailable in this X11/VNC harness; visible labels and keyboard operation were physically inspected instead.

One fixture-packaging caveat was documented honestly in this report: offline MIME import depended on process working directory unless `BLOODMAIL_MIME_FIXTURE` pointed at the bundled synthetic `.eml`. The follow-up transport-readiness commit embeds the deterministic fixture in the binary, so the default import is no longer cwd-dependent; the environment variable remains an explicit local validation override. This remains fixture/demo import behavior, not a real mail import claim.

## Before/after exact-binary PNG pairs

Raw pairs live in [`../evidence/2026-12-31-polish/native/pairs/`](../evidence/2026-12-31-polish/native/pairs/). Before files are exact baseline `3aedb9a` captures; after files are exact final `6e43d0c` captures. Widths are physical X11 client widths 320/390/768/1280/1440 in both dark and light. No generated mockups or pixel-edited substitutes are used.

Example pair:

| Width/theme | Before | After |
|---|---|---|
| 320 dark | ![before](../evidence/2026-12-31-polish/native/pairs/before-320-dark.png) | ![after](../evidence/2026-12-31-polish/native/pairs/after-320-dark.png) |
| 768 light | ![before](../evidence/2026-12-31-polish/native/pairs/before-768-light.png) | ![after](../evidence/2026-12-31-polish/native/pairs/after-768-light.png) |
| 1280 dark | ![before](../evidence/2026-12-31-polish/native/pairs/before-1280-dark.png) | ![after](../evidence/2026-12-31-polish/native/pairs/after-1280-dark.png) |

## Search/filter performance

Exact CI key lines: [`../evidence/2026-12-31-polish/perf/ci-52881134011-key-lines.txt`](../evidence/2026-12-31-polish/perf/ci-52881134011-key-lines.txt)  
Local raw outputs: [`bench-baseline-3aedb9a.txt`](../evidence/2026-12-31-polish/perf/bench-baseline-3aedb9a.txt), [`bench-final-6e43d0c.txt`](../evidence/2026-12-31-polish/perf/bench-final-6e43d0c.txt)

| Workload | Baseline local median/p95 | Final local median/p95 | Final exact hosted CI median/p95 |
|---|---:|---:|---:|
| 100k exact typed search update | 18.161 / 18.834 ms | 3.135 / 3.169 ms | 2.921 / 2.949 ms |
| 100k direct virtual search | 18.453 / 19.717 ms | 3.074 / 3.094 ms | 2.901 / 2.911 ms |
| 100k broad prefix typed search | 3.732 / 13.808 ms | 4.579 / 4.747 ms | 4.956 / 5.034 ms |
| 50k exact typed search update | not present in baseline benchmark | 1.515 / 1.531 ms | 1.406 / 1.416 ms |

The CI p95 constraint `<=25 ms` is met with wide margin. Exact-search local latency improved about 83% by median and p95. Against the exact redesign hosted baseline (`23.776/24.001 ms`), final hosted exact search improved about 88%. Exact-search benchmark peak RSS fell from 36.6 MiB baseline to 26.5 MiB final. Fixture-build peak RSS fell from 5.7 MiB to 3.7 MiB.

The broad-prefix local median is not claimed as an improvement; it is 4.579 ms versus a noisy 3.732 ms baseline median, although baseline p95 was 13.808 ms and final p95 is 4.747 ms. This tradeoff is reported rather than hidden. These are reducer/model measurements, not frame-present latency.

## Kept optimizations

- redraw/list selection avoids a second full `visible_thread_indices` filter/search scan for heading counts;
- visible rows and sidebar account rows are read-borrowed instead of cloned;
- memo stamps encode deterministic subject/snippet identity without allocating generated text;
- query-invariant fixed-text possibility checks run once per search rather than once per row;
- deterministic scaled subjects/snippets are lazy while search uses virtual non-allocating matchers;
- virtual row memo keys are bounded to 32 slots while stamps include thread identity and action-relevant inputs;
- scaled custom-label membership is virtual until a row is locally edited, at which point the label vector is materialized so removal/reapply/undo semantics remain correct.

## Paired startup/RSS/idle process comparison

Raw n=15 CSV: [`paired-startup-rss-n15.csv`](../evidence/2026-12-31-polish/perf/paired-startup-rss-n15.csv)  
Analysis: [`paired-startup-rss-n15-summary.txt`](../evidence/2026-12-31-polish/perf/paired-startup-rss-n15-summary.txt)

| Build | Window-visible median | Window-visible mean | RSS median | PSS median | Threads | Idle CPU median |
|---|---:|---:|---:|---:|---:|---:|
| Baseline `3aedb9a` | 27 ms | 27.867 ms | 164668 KiB | 106446 KiB | 36 | 0.000% |
| Final `6e43d0c` | 27 ms | 27.667 ms | 165676 KiB | 106797 KiB | 36 | 0.333% |

Paired startup deltas have median `+1.0 ms`, mean `−0.200 ms`, range `−7..+2 ms`, with eight positive and five negative pairs. The required `<=29 ms` median is met, and there is no proven startup regression within the polling quantization. The baseline idle median of zero is a sampling artifact of short idle intervals; raw means and maxima are retained in the CSV. Final idle CPU median is exactly the `<=0.333%` ceiling. The 1k RSS cost is `+1008 KiB` median and is reported rather than hidden; large-scale fixture memory is lower because deterministic text/label storage is virtualized.

True cold-cache paired visibility was measured with successful privileged cache drops. Raw/summary: [`startup-cold-n5.csv`](../evidence/2026-12-31-polish/perf/startup-cold-n5.csv), [`startup-cold-summary.txt`](../evidence/2026-12-31-polish/perf/startup-cold-summary.txt). Baseline median/mean `46.589/47.797 ms`; final `45.520/46.818 ms`. This is a window-visibility proxy after cache drop, not compositor frame-present latency.

## Input-to-capture proxy

Raw files: [`input-capture-baseline-n15.csv`](../evidence/2026-12-31-polish/perf/input-capture-baseline-n15.csv), [`input-capture-final-n15-a.csv`](../evidence/2026-12-31-polish/perf/input-capture-final-n15-a.csv), [`input-capture-final-n15-b.csv`](../evidence/2026-12-31-polish/perf/input-capture-final-n15-b.csv)  
Summary: [`input-capture-summary.txt`](../evidence/2026-12-31-polish/perf/input-capture-summary.txt)

| Distribution | Median | Mean | Min/max |
|---|---:|---:|---:|
| Baseline n=15 | 125.868 ms | 130.515 ms | 113.369–180.978 ms |
| Final run A n=15 | 132.603 ms | 141.084 ms | 111.079–190.884 ms |
| Final run B n=15 | 127.530 ms | 126.228 ms | 116.686–138.002 ms |
| Final combined n=30 | 127.852 ms | 133.656 ms | 111.079–190.884 ms |

This is deliberately **not** called frame-present latency. It is the time from an X11 key event through ImageMagick window-capture completion and is dominated by capture/encode work. Run A had a 190.884 ms capture outlier; it is reported rather than hidden. The small combined median difference is not treated as a proven user-visible latency regression. Exact frame-present decomposition remains BLOCKED without correlated input/frame timestamps.

## Large-fixture resident-memory probes

Raw probe notes: [`large-fixture-keydown-probes.txt`](../evidence/2026-12-31-polish/perf/large-fixture-keydown-probes.txt)

A controlled 50k/100k probe launched each exact final process, positioned a 1000×900 window, sent 220 real X11 `Down` key events, then sampled `/proc` RSS. Results: 50k `180204→180680 KiB`; 100k `191644→192380 KiB`. These are below the required `181128/198060 KiB` ceilings, but they are probes only. The concurrent active+idle soak below is the authoritative flatness evidence.

## Active/idle concurrent 50k/100k soak

Raw CSV: [`active-soak-final-6e43.csv`](../evidence/2026-12-31-polish/perf/active-soak-final-6e43.csv)  
Analyses: [`active-soak-final-6e43-analysis.txt`](../evidence/2026-12-31-polish/perf/active-soak-final-6e43-analysis.txt), [`active-soak-final-6e43-posttransition-analysis.txt`](../evidence/2026-12-31-polish/perf/active-soak-final-6e43-posttransition-analysis.txt)

The exact final 50k and 100k processes ran concurrently for the scripted 30-minute lifetime: real X11 key input during the first half, idle during the second half, and `/proc` RSS/thread/CPU-tick samples every 30 seconds. The final sample timestamp is 1770 s because the sampler exits at the 1800 s deadline before its next 30 s tick; the process lifetime is the full scripted half hour. This is process-residency/CPU evidence, not frame-present telemetry.

| Scale | Warm/final RSS | RSS behavior | Threads | Post-transition idle CPU |
|---|---:|---|---:|---:|
| 50k | 180880 → 180904 KiB | one 24 KiB warm-up/boundary step, then exactly flat for the final 870 sampled seconds | exactly 36 | mean 0.197%, median 0.200%, max 0.233% |
| 100k | 192732 → 192748 KiB | one 16 KiB warm-up/boundary step, then exactly flat for the final 870 sampled seconds | exactly 36 | mean 0.198%, median 0.200%, max 0.267% |

Both memory ceilings are met: 50k `180904 <= 181128 KiB`; 100k `192748 <= 198060 KiB`. Post-transition idle CPU is below the `<=0.333%` ceiling by mean and median. The boundary-inclusive idle mean is higher only because the first idle interval still contains final active-input rendering work; the raw 8.367/8.533% boundary maxima are retained and explained rather than hidden. There is no sustained positive RSS slope: each series has one small warm-up/boundary page-residency step and then an exactly flat 870-second suffix.

Final-binary network syscall audit: [`no-network-final.txt`](../evidence/2026-12-31-polish/no-network-final.txt). No IPv4/IPv6 endpoint connection attempt was observed; only local AF_UNIX X11/desktop/name-service IPC appeared.

## Network/TLS/API readiness boundary

Real Gmail/IMAP/OAuth/network sending remains disabled. The December 31 transport-readiness re-audit corrected the precise blocker: Blood 0.0.26 documents first-party `tls`/`tls.io`/`http.tls` packages, but upstream TLS/cryptography remains pre-alpha/unaudited, the package source/test corpus is not fully cached offline, and cross-platform certificate/hostname validation evidence is absent. The synthetic loopback contracts are useful for state-machine and UI validation only; they are not proof of real service readiness.

Minimum production-enablement conditions remain: audited TLS/crypto implementation and test vectors, certificate-chain/hostname validation, explicit proxy/timeout/cancellation semantics, platform secret-store integration, OAuth threat model, sanitized remote-content policy, authorized test accounts, and real network failure matrix. None of those production paths are enabled here.

## Remaining honest limits

- macOS/Windows runtime validation: BLOCKED without real authorized machines.
- live platform IME/Cyrillic committed input: BLOCKED in this Linux/VNC harness; deterministic Unicode/preedit tests exist, but platform IME is not claimed.
- exact input-to-present p50/p95: BLOCKED without correlated input/frame-present timestamps.
- exact public render-node/allocation counters: UNSUPPORTED by Blood 0.0.26.
- OS theme query: UNSUPPORTED by Blood 0.0.26; System remains documented Dark fallback.
- real Gmail/IMAP/OAuth/network/send: intentionally disabled; only deterministic synthetic fixtures were used.
