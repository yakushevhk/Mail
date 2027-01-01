# Linux validation — January 1 startup scheduling, render, search latency, and UX evidence

**Exact application commit:** `225c29adfea1c60afaeb33e528e0cb9b415956bb`  
**Evidence/documentation commit:** the final PR head containing this file; a commit cannot embed its own hash.  
**Exact tested binary SHA-256:** `be617d4db1946f2711c79c259bcb5f7849626fe8d1f287435fc6a624348a42bf`  
**Environment:** Linux X11/VNC session VM, Blood `0.0.26`, Clang 19, deterministic synthetic fixtures only.

This round did not connect Gmail, IMAP, SMTP, OAuth, or any mail endpoint. No real account, credential, key, certificate, user mail, production setting, paid runner, external transfer, merge, or deployment was used.

## Verdict summary

| Area | Verdict | Exact result |
|---|---|---|
| Automated correctness | **PASS** | `blood check` pass, `blood lint` 0 findings, `blood test` 193/193, `blood bench` 29/29 entry points, release build pass |
| Exact application CI | **PASS** | [run 53179780744](https://github.com/yakushevhk/Mail/actions/runs/53179780744), commit `225c29a`, success |
| Exact oracle semantics | **PASS** | indexed-vs-oracle tests cover realistic 1k/50k/100k, Unicode, duplicate subjects, collisions, arbitrary substring/prefix, negative queries, multi-account filtering, update, delete, and compose maintenance |
| First-use index memory | **PASS** | scaled 100k first-use RSS delta reduced 74.86%; realistic mixed Unicode/multi-account 100k delta reduced 52.40% |
| Broad scaled-prefix sustained p95 | **PASS** | exact local n=120 p95 `697967 ns` versus `<=940287 ns`; exact hosted CI p95 `297287 ns` |
| Warm incremental sustained p95 | **PASS** | exact local n=60 p95 `41470 ns` versus `<=7980000 ns`; exact hosted CI p95 `25101 ns` |
| Required shell startup harness | **MIXED/FAIL** | paired final medians `32/29/29.5 ms` versus `<=29 ms`; baseline medians `31/30/30 ms`; only 50k meets the strict threshold, so the all-scale startup target is not claimed |
| Paired warm RSS | **PASS** | medians `163420/172670/181870 KiB` at 1k/50k/100k versus ceilings `164668/173848/183316 KiB` |
| Initial paint/render startup | **BLOCKED as an app-level optimization target** | first observable content medians are `263.156/286.975 ms` at 1k/100k; paired deltas are small negative medians (`-5.357/-3.684 ms`) but remain capture/scheduler upper bounds and timestamps still isolate the cost after X11 window visibility in native GPU/font/render initialization rather than fixture/query logic |
| Realistic input-to-visible proxy | **BLOCKED as app-level latency evidence** | final-byte median `98.860 ms` versus exact-baseline recheck `94.481 ms`; all-key medians `103.269/99.594 ms`; both are close to the capture floor, so neither improvement nor regression is claimed even though the <=111.739 ms proxy target passes |
| Native physical matrix | **PASS with harness BLOCKED rows** | 111 PASS / 0 FAIL / 3 BLOCKED across 114 rows; blocked harness rows are never counted as passes |
| Post-active soak | **PASS** | post-active RSS exactly flat at `173320/182260 KiB` for 15 fully idle minutes versus ceilings `173848/183316 KiB`; idle CPU median `0.000%`, threads constant |
| Production Gmail/IMAP/OAuth transport | **BLOCKED** | reviewed/audited mail-grade TLS assurance remains unavailable; transport stays fail-closed |

## Application changes measured here

The application sequence after the January 1 posting-memory baseline `bec41946af332955ae52dd3413b3d3909f0e4f33` is:

1. `477fe77782bc174c2182149228cb580522615b51` — diff-aware warm posting mutation, bounded one-entry row-projection reuse, cold-query benchmarks, startup phase probing, compact narrow timestamps, and readable disabled-button contrast.
2. `a1864ffab5e94364be6a6b0a2f37e89ef6aca9b3` — exact hot broad-token projection uses identity-position metadata to remove redundant stable-slot/liveness/dedupe work only when the full exactness preconditions hold.
3. `555a49882fae2a39dfccf5f9e778e6a648329090` — moves independent app-local initialization after the X11 window map request where behavior is unchanged.
4. `e5c77a69d0f4e06f9c194b2abae20110d51fee36` — memoizes the expensive reader pane with an explicit input stamp rather than redrawing unchanged message content every frame.
5. `b22b516361a095cbc30d528fee6bdffaa5b2b631` — increases narrow bottom-navigation caption legibility while preserving hit targets.
6. `06e8e16234ab1a7964c7f156ef5af5e67e3f7e87` — adds actual-X11-keystroke query profiling evidence tooling.
7. `07b4518b9acee47a65393e1feb52ce8a099735fe` — includes density in the reader memo stamp and adds startup phase strace profiling.
8. `97d0b9c8e0f1a682e485032d351fc94f1af1d553` — adaptive token postings, exact dense/sparse logical-set evaluation, direct hot dense-token projection, and an O(1) identity-position warm-update fast path verified against authoritative source-vector ids.
9. `9fc28e905206fe87ff867ccba5d21974525911b4` — serial deterministic corpus construction after native window creation plus a direct 100k fixture-build benchmark, reducing worker-thread retention and allocator-arena RSS variability.
10. `225c29adfea1c60afaeb33e528e0cb9b415956bb` — avoids duplicate scaled-reader materialization for singleton conversations and restores concurrent large-corpus construction after the X11 map request to reduce measured mixing between transient corpus construction and the main render/input allocation stream.

These are behavioral/render/data-structure changes plus deliberate narrow-layout typography changes. Static before/after captures are therefore expected to differ only in compact timestamp/bottom-navigation text regions.

## Search correctness and render-invalidation design

The exact general index remains oracle-compatible. Token-prefix posting lists can now adapt to dense bitmaps when that representation is smaller, but externally they remain logical sorted slot sets. A direct hot query may use token postings authoritatively only when the logical cardinalities prove equality with the selected trigram set. Arbitrary interior substrings still use merged exact token/trigram candidates and oracle verification. Dense bitmap iteration preserves ascending slot order; timestamp inversion declines the direct path rather than changing ordering.

The one-entry query projection cache is bounded and keyed by the complete query/projection state. Any thread mutation, compose/draft mutation, undo operation, folder/account state change, or fixture replacement invalidates it through the row revision. The lazy search index is separately invalidated fail-closed when physical source order can change, such as rare MIME-import sorting. Reader memoization uses a stamp covering palette, density, width, selection, expansion, attachment/export state, and message content-relevant inputs; it avoids unchanged-frame redraw work without dropping action handlers because upstream memo replay preserves them.

## Performance evidence

### Exact hosted CI

Exact application CI [run 53179780744](https://github.com/yakushevhk/Mail/actions/runs/53179780744) for `225c29a` passed check, lint, 193/193 tests, all 29 benchmark entry points, and release build. CI release SHA-256: `7589367e5f811e2bb1b69cf6050fce312f4dbfa56a0e0f11a386b892bea50526`.

| Benchmark | Exact hosted median/p95 / peak | Target verdict |
|---|---:|---|
| broad scaled-prefix update 100k | `286661 / 297287 ns / 28.2 MiB` | PASS versus `<=940287 ns` |
| realistic incremental update 100k | `17597 / 25101 ns / 71.8 MiB` | PASS versus `<=7980000 ns` |
| realistic indexed search 100k | `9148.0 / 9175.0 ns / 52.4 MiB` | positive indexed-query comparison evidence |

Exact hosted benchmark peak-RSS comparison between prior application CI 53143385686 at `bec4194` and final application CI 53179780744 at `225c29a`:

| Workload | Prior peak | Final peak | Reduction |
|---|---:|---:|---:|
| broad typed-prefix update 100k | 56.8 MiB | 28.2 MiB | 50.4% |
| realistic incremental update 100k | 73.7 MiB | 71.8 MiB | 2.6% |
| realistic indexed search 100k | 71.4 MiB | 52.4 MiB | 26.6% |

These are benchmark high-water marks affected by allocator retention, complementing the process first-use probes below rather than replacing them.

Raw logs and key-line extracts are in [`../evidence/2027-01-01-startup-render-ux/perf/`](../evidence/2027-01-01-startup-render-ux/perf/).

### Local focused sustained latency

| Benchmark | Local median/p95 | Samples | Target verdict |
|---|---:|---:|---|
| broad scaled-prefix update 100k | `555470 / 697967 ns` | 120 | PASS versus `<=940287 ns` |
| realistic incremental update 100k | `22422 / 41470 ns` | 60 | PASS versus `<=7980000 ns` |

The exact focused sustained run therefore passes both strict targets locally. The broad margin is `242320 ns`; this shared-VM timing should still not be overgeneralized beyond the archived run.

### First-use index memory process probes

Single exact-native probes measured RSS immediately before typing and after the first lazy query index was built. They are one process per build/workload rather than paired medians, but use the same window geometry, fixture, query, and host.

| Workload | Baseline before→after / delta | Final before→after / delta | First-use index RSS reduction | Verdict |
|---|---:|---:|---:|---|
| scaled 100k, query `Scaled conversation 99999` | 182996→221628 KiB, +38632 KiB | 183092→192804 KiB, +9712 KiB | 74.86% lower | PASS |
| realistic mixed Unicode/multi-account 100k, query `owner-99998` | 197444→234756 KiB, +37312 KiB | 197656→215416 KiB, +17760 KiB | 52.40% lower | PASS |

Raw per-sample output is in [`../evidence/2027-01-01-startup-render-ux/perf/index-memory/`](../evidence/2027-01-01-startup-render-ux/perf/index-memory/). The remaining first-use cost is still disclosed rather than hidden.

### Paired n=30 shell-harness process measurements

Baseline is exact prior application binary for `bec41946af332955ae52dd3413b3d3909f0e4f33` (`85dfbbb6887ff7cb185161ce7c2a7e517182f4ef1b0ebc2cf314d9ebaf9a06ae`); current is the exact validation binary for `225c29adfea1c60afaeb33e528e0cb9b415956bb` (`be617d4db1946f2711c79c259bcb5f7849626fe8d1f287435fc6a624348a42bf`). Thirty alternating paired runs per fixture used the same host, display, config/state isolation, and the required shell measurement harness. Window-visible startup is a proxy, not frame-present timing, and the harness has a coarse external-process polling/scheduling floor.

| Fixture | Build | Startup median/mean | RSS median | PSS median | Threads | Idle CPU median |
|---:|---|---:|---:|---:|---:|---:|
| 1k | baseline | 31 ms / 36.867 ms | 163572 KiB | 104540 KiB | 36 | 0.000% |
| 1k | final | 32 ms / 33.533 ms | 163420 KiB | 104402 KiB | 36 | 0.000% |
| 50k | baseline | 30 ms / 31.733 ms | 172564 KiB | 113515.5 KiB | 38 | 0.000% |
| 50k | final | 29 ms / 29.467 ms | 172670 KiB | 113674.5 KiB | 38 | 0.000% |
| 100k | baseline | 30 ms / 33.100 ms | 181694 KiB | 122616 KiB | 38 | 0.000% |
| 100k | final | 29.5 ms / 30.500 ms | 181870 KiB | 122836 KiB | 38 | 0.000% |

Strict verdict: the all-scale `<=29 ms` target still fails because final medians are `32/29/29.5 ms`; only 50k meets it exactly. Baseline medians are `31/30/30 ms`, so there is a small same-feature improvement at 50k/100k but not enough to claim the target. RSS ceilings pass at all scales: final margins are `1248/1178/1446 KiB` at 1k/50k/100k. Final paired RSS medians differ from the exact prior binary by `-152/+106/+176 KiB`; the large-scale increases are small allocator/host variance around the same 38-thread parallel-startup architecture and are disclosed rather than hidden.

Raw CSVs and analyses are in [`../evidence/2027-01-01-startup-render-ux/perf/`](../evidence/2027-01-01-startup-render-ux/perf/).

### Fault-aware high-resolution startup phase measurements

A separate Python probe alternated baseline/final processes for 30 paired runs at 1k and 100k. It selected only the PID-owned X11 window, polled every 2 ms for window visibility, and separately captured the first crop containing non-black pixels. It also snapshotted user/system CPU ticks and minor/major faults at those points. Content time remains an observable-capture upper bound, not compositor frame-present timing.

| Fixture | Build | Window median | First-content median | Window user CPU median | Content user CPU median | Major faults |
|---:|---|---:|---:|---:|---:|---:|
| 1k | baseline | 19.179 ms | 271.638 ms | 0 ticks | 69 ticks | 0 |
| 1k | final | 18.875 ms | 263.156 ms | 0 ticks | 67.5 ticks | 0 |
| 100k | baseline | 18.755 ms | 286.543 ms | 1 tick | 56.5 ticks | 0 median (one baseline-process outlier run had 1) |
| 100k | final | 18.743 ms | 286.975 ms | 1 tick | 53 ticks | 0 |

This isolates two different measurements that the shell harness conflates:

- X11 window visibility is about 18.7–19.2 ms in this exact run and uses almost no process CPU before visibility;
- first observable content is about 263–287 ms and follows native GPU/font/render initialization. Paired content deltas are small negative medians (`-5.357/-3.684 ms`), but individual paired ranges remain wide; this is retained as capture/scheduler jitter rather than a startup-target claim.

A single paired exact strace phase sample at 1k shows the same ordering: Compose/X11/XKB/window-title writes occur in the first tens of milliseconds, GPU/DRI3 initialization occurs around 151/190 ms in baseline/final, and the first conservative non-black large X write occurs around 510/477 ms under strace overhead. The strace archive is [`../evidence/2027-01-01-startup-render-ux/perf/startup-strace-final.tar.gz`](../evidence/2027-01-01-startup-render-ux/perf/startup-strace-final.tar.gz).

Large fixture construction overlaps native initialization after the window map request in the final build. A direct serial 100k benchmark measures about 3.3 ms median, while first meaningful content remains two orders of magnitude later. Therefore the remaining initial-paint cost is not dominated by fixture construction, search indexing, or query evaluation. It is the upstream Linux GPU/font/render path in this X11/VNC software-rendered environment. Lowering it requires upstream render initialization/pipeline evidence or API support rather than application fixture special-casing. The exact upstream evidence/API request is: correlated input/frame-present timestamps, a supported partial-damage or dirty-region redraw path, and a way to defer or overlap keyboard/XKB/render-pipeline initialization after the X11 map request without losing correct keyboard input. `UI_WINDOW_NO_KEY` is not acceptable for the main mail window because it disables required input rather than deferring initialization.

### Actual search keystrokes

The real UI measurement typed `owner-99998` into a realistic mixed Unicode/multi-account 100k corpus through actual X11 keystrokes for five complete runs. It polled cropped X11 captures until pixels changed. This includes input delivery, application processing, rendering, capture, PNG encode, pixel comparison, and polling; it is an upper bound, not frame-present latency.

| Measurement | Result |
|---|---:|
| final-byte list-visible median, final | **98.860 ms** |
| final-byte list-visible median, exact prior baseline recheck | **94.481 ms** |
| warm keys 4–11 list-visible median, final / baseline recheck | 101.572 / 97.665 ms |
| all-key list-visible median, final / baseline recheck | 103.269 / 99.594 ms |
| all-key search-field-visible median, final / baseline recheck | 128.674 / 125.179 ms |

The same exact prior baseline binary now measures the same order of magnitude in a back-to-back recheck, while earlier runs in more contended host states measured much higher values and are retained in the raw evidence history. The final/baseline medians are both close to the approximately 90–100 ms observable capture floor, so this harness cannot support a meaningful application regression or improvement claim. It does show the exact final realistic input-to-visible proxy passing the <=111.739 ms requirement. Raw CSVs and per-key analyses are in [`../evidence/2027-01-01-startup-render-ux/perf/query-keystrokes-final.csv`](../evidence/2027-01-01-startup-render-ux/perf/query-keystrokes-final.csv) and [`../evidence/2027-01-01-startup-render-ux/perf/query-keystrokes-baseline-recheck.csv`](../evidence/2027-01-01-startup-render-ux/perf/query-keystrokes-baseline-recheck.csv).

### Thirty-minute active+idle soak

Two exact-final instances ran concurrently at 50k and 100k for 1800 seconds. The first half received real X11 navigation keys every four seconds; the second half was left idle. Raw samples, application logs, and analysis are in [`../evidence/2027-01-01-startup-render-ux/perf/soak-final-active/`](../evidence/2027-01-01-startup-render-ux/perf/soak-final-active/).

| Scale | Warm active realization | Post-active/fully idle RSS | Fully idle CPU | Threads |
|---:|---|---|---|---|
| 50k | 173092→173308 KiB from the first 60-second warm active sample to the last active sample (+216 KiB) | exactly flat `173320 KiB` for 15 minutes; PASS versus `173848 KiB` by 528 KiB | mean 0.0033%, median 0.000%, max interval 0.033% | exactly 38 after startup |
| 100k | 182052→182256 KiB from the first 60-second warm active sample to the last active sample (+204 KiB) | exactly flat `182260 KiB` for 15 minutes; PASS versus `183316 KiB` by 1056 KiB | mean 0.0044%, median 0.000%, max interval 0.033% | exactly 38 after startup |

The strict post-active ceilings therefore pass on the exact final binary. Active input still has bounded realization cost and the worker-pool thread count is 38 rather than 36 because large corpus construction overlaps native initialization; both facts are disclosed rather than hidden. In this exact final configuration, the 50k series no longer crosses `173848 KiB`; the serial-construction probe that did cross it remains archived as rejected evidence rather than counted as a pass.

## UX evidence

Fresh exact-native static captures were generated at 320/390/768/1280/1440/1920 in dark and light for both the prior baseline binary and the final binary. Personal inspection of the exact 320px capture found the bottom navigation labels visible, no cropped primary buttons, controlled row hierarchy, readable selected state, and no overlapping scanlines. Personal inspection of the exact 1280px capture found readable three-pane hierarchy, compact but controlled list timestamps, accessible reader actions, and no clipped primary toolbar buttons.

ImageMagick/PIL comparison shows:

- 320/390 differences localized to timestamp rows and bottom-navigation typography, as intentionally changed;
- 768 pairs byte-identical;
- 1280/1440/1920 differences localized to the compact list timestamp column;
- no evidence of unintended overlap or clipping in the inspected final images.

Exact per-pair pixel counts and bounding boxes are in [`../evidence/2027-01-01-startup-render-ux/native/evidence/static-diff-summary.txt`](../evidence/2027-01-01-startup-render-ux/native/evidence/static-diff-summary.txt). The exact final physical interaction matrix is 111 PASS / 0 FAIL / 3 BLOCKED across 114 rows. Ninety-three fresh interaction PNGs were regenerated on the exact binary; 118 matrix PNG references resolve with 103 unique files and zero missing files. Row-level evidence is in [`../evidence/2027-01-01-startup-render-ux/native/physical/matrix.md`](../evidence/2027-01-01-startup-render-ux/native/physical/matrix.md). Personal inspection covered desktop hierarchy, narrow composer/discard/Drafts lifecycle, realistic positive indexed search, settings/accessibility, attachment preview/export, local mock send/Sent projection, responsive 320/1280 layouts, and offline/failure states.

## TLS/security status

Production transport remains fail-closed. This round did not add TLS or weaken the prior audit. The first-party `tls`/`tls.io` boundary remains insufficient for production because the packages self-declare early pre-alpha/unaudited, OCSP/CRL revocation is absent, and independent cross-platform/root-store/constant-time assurance is unavailable. No custom crypto, certificate-verification bypass, real Gmail/IMAP/SMTP/OAuth endpoint, credential, account, user mail, delivery, deploy, merge, or external transfer was used. Exact requirements remain in [`transport-readiness-dec31.md`](transport-readiness-dec31.md) and [`tls-boundary-audit.md`](tls-boundary-audit.md).

## Honest limitations

- the required shell startup harness still fails the all-scale `<=29 ms` target (`32/29/29.5 ms`); only the 50k median meets it exactly, so startup remains a partial blocker;
- startup remains a window-visibility proxy rather than frame-present timing;
- first meaningful content is dominated by upstream Linux GPU/font/render initialization in this X11/VNC software-rendered host; application fixture/search work is not the measured bottleneck;
- exact input-to-present timing remains unsupported without correlated input/frame-present timestamps;
- broad-prefix latency passes the exact focused sustained n=120 and hosted CI targets, but shared-host jitter still makes this evidence machine-specific;
- macOS/Windows runtime validation remains blocked without real authorized machines;
- live platform IME/Cyrillic committed input remains blocked in this Linux VNC harness;
- exact public render-node/allocation counters remain unsupported in Blood 0.0.26;
- OS theme query is unsupported in Blood 0.0.26;
- synthetic loopback readiness is not provider interoperability proof;
- real Gmail/IMAP/SMTP/OAuth/network/send remain disabled pending the exact upstream evidence in [`transport-readiness-dec31.md`](transport-readiness-dec31.md).
