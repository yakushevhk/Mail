# Linux validation — January 2 first-visible-content, input latency, and UX evidence

**Exact application commit:** `4b31dee8d74f93f06a592ecbbaa63e3959dfa62d`  
**Exact measurement-tooling commit:** `082e74fdf148ec40ccef46790e7c20e974baf572`  
**Evidence/documentation commit:** the final PR head containing this file; a commit cannot embed its own hash.  
**Exact tested binary SHA-256:** `bfe2c74162372fd41d19bea392dc11f2a67a5e93c6bc7923189d1bd68a71bc79`  
**Environment:** Linux X11/VNC session VM, Blood `0.0.26`, Clang 19, deterministic synthetic fixtures only.

This round did not connect Gmail, IMAP, SMTP, OAuth, or any mail endpoint. No real account, credential, key, certificate, user mail, production setting, paid runner, external transfer, merge, or deployment was used.

## Verdict summary

| Area | Verdict | Exact result |
|---|---|---|
| Automated correctness | **PASS** | `blood check` pass, `blood lint` 0 findings, `blood test` 193/193, `blood bench` 29/29 entry points, release build pass |
| Exact measurement-head CI | **PASS** | [run 53213843782](https://github.com/yakushevhk/Mail/actions/runs/53213843782), commit `082e74f`, success; exact application commit `4b31dee` CI [run 53209742962](https://github.com/yakushevhk/Mail/actions/runs/53209742962), success |
| First observable content | **PARTIAL** | direct-XCB paired n=30 medians `257.176→243.394`, `261.909→240.056`, `334.591→294.560 ms` at 1k/50k/100k; median-of-medians reductions `5.36/8.34/11.96%`, so the >=10% all-scale target is not claimed |
| First-content CPU/fault attribution | **PASS with upstream blocker** | content-time user CPU medians fell `53→36`, `53→36`, `61→43 ticks`; major faults were zero in final runs; remaining wall time is dominated by synchronous upstream X11/GPU/font/pipeline/present initialization |
| Required shell startup/RSS regression | **PASS with noise caveat** | startup medians `31/33.5/36.5 ms` current versus `31/32/33 ms` baseline, but paired deltas are centered near zero and this measurement precedes first-frame rendering; RSS medians improve to `162878/172248/181352 KiB` and remain below ceilings |
| Broad scaled-prefix sustained p95 | **PASS** | local n=120 `672095 ns` versus `<=940287 ns`; exact hosted CI `648438 ns` |
| Warm incremental sustained p95 | **PASS** | local n=60 first run `70729 ns`, independent replication `28709 ns`, hosted `30406 ns`, all far below `<=7.98 ms`; the first/replication spread is retained as shared-host jitter |
| Realistic input-to-visible latency | **PASS improvement** | direct-XCB warm final-byte median `84.928→58.365 ms` at realistic mixed 100k, a 31.3% median improvement; capture-control median about `1.9 ms`; still not frame-present timing |
| Native physical matrix | **PASS** | 111 PASS / 0 FAIL / 3 harness BLOCKED across 114 rows; 93 interaction captures regenerated on the exact binary; 118 matrix PNG references resolve with zero missing |
| Post-active soak | **PASS** | exact 30-minute active+idle run: post-active RSS `173380/182608 KiB` versus ceilings `173848/183316 KiB`; both exactly flat for 15 fully idle minutes, idle CPU median `0.000%`, threads constant 38 |
| Production Gmail/IMAP/OAuth transport | **BLOCKED** | reviewed/audited mail-grade TLS assurance remains unavailable; transport stays fail-closed |

## Application changes measured here

After the exact prior application binary for `225c29adfea1c60afaeb33e528e0cb9b415956bb` (`be617d4db1946f2711c79c259bcb5f7849626fe8d1f287435fc6a624348a42bf`), the application sequence is:

1. `7cc8c46c5e61406c4e7778a46f91605ccf125a40` — removes an invisible full-screen root quad and suppresses the transient startup toast during the critical first paint. The opaque titlebar/workspace panes already tile the client area; startup state remains visible in account/status chrome.
2. `9b54ada594217564af76008ef0bd5ecfe0d9b318` — measurement-only direct-XCB first-content probe replacing the roughly 100 ms ImageMagick/PNG observer path.
3. `4b31dee8d74f93f06a592ecbbaa63e3959dfa62d` — responsive folder/attachment polish: 900–1279 px folder rows use enough width for labels such as Operations, folder names ellipsize intentionally, attachment filename measurement uses actual reader width, and a redundant flexible spacer no longer halves the attachment copy column.
4. `082e74fdf148ec40ccef46790e7c20e974baf572` — measurement-only direct-XCB input-region hashing, reproducible LD_PRELOAD tracer source, and post-sampling harness termination cleanup; no application behavior change.

A progressive-reader prototype was also implemented and measured but deliberately reverted. It reduced first-frame glyph/quad counts, yet list-first wall time did not improve meaningfully in paired probes and complete reader readiness moved to a second frame. The kept implementation therefore submits the correct full list/reader/sidebar chrome in the first frame rather than presenting a blank or misleading partial reader.

## First-visible-content measurements

The committed `scripts/profile_startup_events.py` alternated exact prior and exact current binaries for 30 paired runs at each fixture scale. It selected only the PID-owned X11 window, polled every 2 ms for window visibility, and used direct XCB `GetImage` bright-pixel counting in the first conversation-row region. Capture cost is normally about 1–3 ms rather than the older roughly 100 ms ImageMagick path, but the result remains an observable-capture upper bound with polling quantization rather than compositor frame-present timing.

| Fixture | Baseline content median/mean | Current content median/mean | Median reduction | Paired ratio median/mean | Improved pairs |
|---:|---:|---:|---:|---:|---:|
| 1k | 257.176 / 262.074 ms | 243.394 / 249.615 ms | 5.36% | 6.47 / 4.46% | 25/30 |
| 50k | 261.909 / 267.554 ms | 240.056 / 243.040 ms | 8.34% | 8.19 / 8.51% | 27/30 |
| 100k | 334.591 / 353.039 ms | 294.560 / 322.606 ms | 11.96% | 8.01 / 8.19% | 22/30 |

Raw noise is retained. In particular, one current 1k run reached 413.633 ms and one baseline 50k run reached 421.729 ms; they are not trimmed. Thus the improvement is real and consistent in paired medians, but the strict >=10% target is met only by the 100k median-of-medians calculation, not uniformly across all scales and statistics.

CPU/fault snapshots strengthen the attribution:

| Fixture | Baseline content user CPU median | Current content user CPU median | Final major faults |
|---:|---:|---:|---:|
| 1k | 53 ticks | 36 ticks | 0 median |
| 50k | 53 ticks | 36 ticks | 0 median |
| 100k | 61 ticks | 43 ticks | 0 median |

Window visibility itself uses about zero to two CPU ticks before the map/visibility point. The expensive work occurs after the X11 window is visible. Exact raw CSVs and analyses are in [`../evidence/2027-01-02-first-content/perf/`](../evidence/2027-01-02-first-content/perf/).

## Per-stage startup/render attribution

The reproducible `scripts/startup_stage_trace.c` LD_PRELOAD tracer attributes dynamic-library work using `/proc/self/stat` plus `CLOCK_MONOTONIC`. It is diagnostic tooling only and is never linked into the application. Representative exact paired logs are archived under [`../evidence/2027-01-02-first-content/perf/stage-trace/`](../evidence/2027-01-02-first-content/perf/stage-trace/).

Representative 1k timing:

| Stage | Baseline | Current | Interpretation |
|---|---:|---:|---|
| X11 connect | 12.137–12.544 ms | 11.894–12.026 ms | small fixed host setup |
| XKB keymap | 13.537–15.907 ms | 12.194–14.619 ms | required keyboard initialization |
| X11 map request | 17.345 ms | 16.610 ms | shell/window visibility precedes GPU work |
| wgpu instance creation | 43.791 ms duration | 41.671 ms duration | synchronous upstream GPU initialization |
| Fontconfig initialization | 3.365 ms duration | 3.520 ms duration | small compared with GPU/present |
| first render pipeline creation | 10.555 ms duration | 10.676 ms duration | first of six synchronous pipeline builds; all six span roughly 87→128 ms in the current 1k trace |
| first `wgpuSurfacePresent` | 62.597 ms duration, ending 258.055 ms | 43.775 ms duration, ending 223.766 ms | app-level overdraw removal reduces scene/present cost, but fixed initialization dominates total readiness |

Representative 100k timing shows the same ordering: instance creation about 45 ms in both builds, device acquisition about 12 ms, fontconfig about 4 ms, six pipeline creations spanning roughly 30–41 ms depending on run, first-frame shaping/rasterization roughly 20 ms wall-clock with about 7–8 ms aggregate FreeType rasterization for roughly 1.2k glyphs, then first present `73.481→43.214 ms`, ending `288.389→242.580 ms`. Large fixture construction is not the bottleneck: it overlaps the native initialization window for large fixtures, while direct serial fixture construction remains milliseconds rather than hundreds of milliseconds.

This is the evidence-backed blocker for the >=10% all-scale target. Further large first-content reductions require upstream support to defer/overlap GPU instance, adapter/device, font/pipeline initialization, or expose correlated frame-present timing. The application cannot do so through the currently used public Blood UI API without hiding input, weakening correctness, or presenting a blank/incomplete first state.

## Required paired shell startup/RSS harness

Thirty alternating paired runs per fixture used `scripts/measure_performance.sh` with the same host, display, fixture, and isolated config/state. The harness measures process-start-to-X11-window visibility, not first paint or frame-present timing. Because upstream maps the window before GPU initialization and the January 2 changes affect first-frame rendering after that point, startup deltas are expected noise rather than a causal render change. Raw noise is retained.

| Fixture | Build | Startup median/mean | RSS median | PSS median | Threads | Idle CPU median |
|---:|---|---:|---:|---:|---:|---:|
| 1k | baseline | 31 / 31.200 ms | 163566 KiB | 104524.5 KiB | 36 | 0.000% |
| 1k | current | 31 / 33.967 ms | 162878 KiB | 104203.5 KiB | 36 | 0.000% |
| 50k | baseline | 32 / 35.700 ms | 172744 KiB | 113642 KiB | 38 | 0.000% |
| 50k | current | 33.5 / 36.267 ms | 172248 KiB | 113559 KiB | 38 | 0.000% |
| 100k | baseline | 33 / 37.000 ms | 181812 KiB | 122779 KiB | 38 | 0.000% |
| 100k | current | 36.5 / 38.533 ms | 181352 KiB | 122613 KiB | 38 | 0.000% |

Paired startup deltas are centered near zero (`0.0/+0.5/+1.5 ms` medians) with wide negative and positive ranges at every scale. The nominal large-scale median shift is therefore disclosed, but not treated as a render regression because the measurement precedes the changed render path and the same harness has multi-millisecond quantization/scheduler noise. RSS improves by `688/496/460 KiB` at 1k/50k/100k and passes the prior ceilings `164668/173848/183316 KiB` with margins `1790/1600/1964 KiB`.

## Search/input latency

Focused sustained benches on the exact source:

| Benchmark | Median | p95 | Samples | Verdict |
|---|---:|---:|---:|---|
| broad scaled-prefix update 100k, local | 634459 ns | 672095 ns | 120 | PASS versus `<=940287 ns` |
| broad scaled-prefix update 100k, exact hosted CI | — | 648438 ns | CI samples | PASS versus `<=940287 ns` |
| realistic incremental update 100k, local first run | 23715 ns | 70729 ns | 60 | PASS versus `<=7.98 ms` |
| realistic incremental update 100k, local replication | 19493 ns | 28709 ns | 60 | PASS; first/replication spread retained as jitter |
| realistic incremental update 100k, exact hosted CI | 21685 ns | 30406 ns | CI samples | PASS versus `<=7.98 ms` |

The direct-XCB input harness types real X11 keystrokes into a realistic mixed Unicode/multi-account 100k fixture, with 12 warm final-byte samples per build. It measures the final byte of `owner-99998` until the list-region hash changes. Capture-control probes are stable and cost about 1.9 ms; they are context, not subtracted from the upper bound.

| Measurement | Baseline | Current | Result |
|---|---:|---:|---:|
| warm final-byte input-to-visible median | 84.928 ms | 58.365 ms | 31.3% lower, PASS improvement |
| warm final-byte mean / min / max | 84.474 / 71.981 / 93.057 ms | 60.146 / 57.397 / 72.790 ms | consistently lower |
| cold lazy-index third byte | 419.735 ms | 365.683 ms | single-run diagnostic, not a paired claim |
| no-input capture-control median | 1.914 ms | 1.898 ms | observer cost quantified |

This improvement is plausible because removing the invisible full-screen root quad reduces every full-window fragment pass, including search repaint, not only first paint. Exact frame-present timing remains unavailable; these are X11 observable-capture upper bounds.

## UX/static evidence

Fresh exact-native static captures were generated at 320/390/768/1280/1440/1920 in dark and light for both the exact prior baseline binary and exact current binary. All 12 before/after pairs are byte-identical. That is expected: 1280 px is outside the changed 900–1279 px folder-pane breakpoint, and the default static fixture thread has no attachment card. The identical pairs are still useful regression evidence that the root-overdraw removal did not alter final rendered pixels at the required widths/themes.

Personal inspection of exact final captures found the 320 px bottom navigation labels visible, controlled one-line scanlines, no clipped primary buttons, no overlapping rows, and the 1280 px three-pane hierarchy/read states readable. The deliberate attachment-card fix is covered by interaction captures rather than the default static fixture.

## Native physical matrix and soak

The exact final 114-row physical matrix completed with **111 PASS / 0 FAIL / 3 BLOCKED**. All 13 executable driver stages returned rc=0. The three BLOCKED rows are harness/platform limitations — true OS theme query, external AT-SPI tree inspection, and exact input-to-present decomposition — and are not counted as passes. All 93 interaction PNGs were regenerated after the run began; zero are stale. The matrix references 118 PNG paths and all resolve. Key reply, reply-all, forward, draft save/resume/local send, multi-account, search, archive/trash undo, settings/theme/accessibility, offline/failure/retry, narrow composer/discard, virtual scrolling, and realistic 100k search captures were personally inspected for hierarchy, clipping, truthful copy, and readable controls. One honest polish limitation remains visible in the exact captures: several compact multi-select action labels ellipsize in the narrow middle pane (for example Archive/Read/Trash/Clear). The bar, count, row state, and activation path are physically present, so the row-level functional case passes, but this is not claimed as ideal Outlook-like visual polish and is listed in the limitations below.

Raw row evidence is in [`../evidence/2027-01-02-first-content/native/physical/matrix.md`](../evidence/2027-01-02-first-content/native/physical/matrix.md); exact PNG hashes are in [`../evidence/2027-01-02-first-content/native/evidence/shots-sha256.txt`](../evidence/2027-01-02-first-content/native/evidence/shots-sha256.txt).

The exact 30-minute active+idle soak completed with runner rc=0. After the bounded real-X11-input half, post-active RSS was `173380 KiB` at 50k and `182608 KiB` at 100k, below the strict `173848/183316 KiB` ceilings by `468/708 KiB`. RSS then stayed exactly flat for the full 15-minute idle half at both scales; idle CPU median was `0.000%` (means `0.0033/0.0044%` after the transition boundary) and thread count stayed constant at 38. The active input half intentionally consumes CPU while keys are injected; it is not interpreted as idle CPU. Raw CSV, logs, and analyzers are in [`../evidence/2027-01-02-first-content/perf/soak-final-active/`](../evidence/2027-01-02-first-content/perf/soak-final-active/).

## TLS/security status

Production transport remains fail-closed. This round did not add TLS or weaken the prior audit. The first-party `tls`/`tls.io` boundary remains insufficient for production because the packages self-declare early pre-alpha/unaudited, OCSP/CRL revocation is absent, and independent cross-platform/root-store/constant-time assurance is unavailable. No custom crypto, certificate-verification bypass, real Gmail/IMAP/SMTP/OAuth endpoint, credential, account, user mail, delivery, deploy, merge, or external transfer was used. The exact final binary was also run under connect-syscall `strace`: 11 local AF_UNIX connects to X11/nscd plumbing and zero IPv4/IPv6 endpoint connection attempts; analysis is archived in [`../evidence/2027-01-02-first-content/native/evidence/strace-final-4b31dee-analysis.txt`](../evidence/2027-01-02-first-content/native/evidence/strace-final-4b31dee-analysis.txt). Exact requirements remain in [`transport-readiness-dec31.md`](transport-readiness-dec31.md) and [`tls-boundary-audit.md`](tls-boundary-audit.md).

## Honest limitations

- the >=10% first-observable-content target is not uniformly met across all scales/statistics; 100k median reduction passes, while 1k/50k and paired-ratio statistics remain below target;
- first content and input latency are X11 observable-capture upper bounds, not compositor frame-present timing;
- shell startup remains a coarse window-visibility proxy; nominal paired deltas are noisy and precede the changed render path;
- exact input-to-present timing remains unsupported without correlated input/frame-present timestamps;
- macOS/Windows runtime validation remains blocked without real authorized machines;
- live platform IME/Cyrillic committed input remains blocked in this Linux VNC harness;
- exact public render-node/allocation counters remain unsupported in Blood 0.0.26;
- OS theme query is unsupported in Blood 0.0.26;
- synthetic loopback readiness is not provider interoperability proof;
- real Gmail/IMAP/SMTP/OAuth/network/send remain disabled pending the exact upstream evidence in [`transport-readiness-dec31.md`](transport-readiness-dec31.md);
- compact multi-select action labels ellipsize in the narrow middle pane; functional activation is verified, but a future polish round should use icons, a compact overflow menu, or adaptive labels rather than claiming this as ideal.
