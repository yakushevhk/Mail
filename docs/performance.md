# Performance and validation evidence

This page records measured evidence for the deterministic native demo. It separates local model performance, native-process behavior, remote-display latency, and validation coverage. Numbers are not extrapolated beyond the machine and configuration described here.

## Environment

| Property | Value |
|---|---|
| Validation OS | Linux x86_64 |
| Display environment | VNC, physically 2560×1920; computer-tool capture scaled to 1024×768 |
| Blood | 0.0.26 (`#9278c48e`, store vintage `#33f2e756`) |
| Local Clang | Ubuntu Clang 19.1.7 |
| Release build | `blood build --release --opt 3 --lto thin` |
| Data | deterministic synthetic fixtures only |
| Baseline commit | `a6a283bea48be6b8a947b79ef54ae2bbae406e92` |
| Baseline release SHA256 | `528055eb184699a8884a154cb36b04ce4741bfe3ded395d480264609aaf4ee33` |
| Redesign paired baseline commit | `e03cbf74eb025825128cb612a4b0562be00c6714` |
| Redesign paired baseline SHA256 | `876347c5426f2587e2b1f3218855e489009a44385f91b15eee0ac4219eb0fb4e` |
| Current application-code commit | final PR head containing the renderer/content-surface fix |
| Measurement/evidence commit | final PR head containing this file |
| Interactive validation binary SHA256 | `56b62bab6a89bc43128e35993e64e8bb6a693f36605f1803cf2a82b9eb717635` |

macOS and Windows runtime validation remain blocked because no real macOS or Windows machine is available in this session. Cross-compilation is not treated as execution evidence.

## Automated and hosted gates

Current local validation:

```text
blood check  — pass
blood lint   — 0 findings
blood test   — 221/221 pass
blood bench  — 31 benchmark entry points pass
blood build  — pass
```

Hosted Linux regression CI is executable on the free GitHub-hosted `ubuntu-24.04` runner and has repeatedly run `check`, `test`, benchmarks, and release build on same-branch commits. Exact final-run links are recorded in the pull request and responsive validation report; no paid runner is used.

## January 2 exact calendar/design head round

Exact application commit `7b55991d3d2160b8ae7b506bd3d7d7276655625b`; exact validation binary SHA256 `b61fe9e37a6131fef1df469f03b9764734ac5d65f299fcfb0dd5516b6c8229e2`. Baseline: exact final10 binary SHA256 `d7652e352a7d6b65e0d8cbad9d3afe798a7fc0bbff38b299a2593ddc8b09615b`. Raw paired CSVs: `evidence/2027-01-02-calendar-design/perf/`. Exact GitHub CI run `53340908946` passed for the application head.

| Fixture / positive query | baseline median/p95 | exact current median/p95 | paired median delta | verdict |
|---|---:|---:|---:|---|
| realistic 100k / `owner-99998` | 45.663 / 67.188 ms | 25.687 / 32.761 ms | -21.553 ms | PASS ≤60 ms p95 |
| realistic 250k / `owner-249998` | 41.335 / 61.342 ms | 21.956 / 37.578 ms | -18.224 ms | PASS ≤60 ms p95 |

These are input-to-visible upper-bound X11 observable-capture timings, not exact compositor/frame-present timings. The 250k run has one positive paired outlier (`+33.6 ms`), so the median improvement is not extrapolated into a per-frame guarantee. A fresh 60-minute active+idle soak is still required before any release-candidate performance claim for this exact head.

## January 2 renderer-floor/content-surface round

Exact interactive validation binary SHA-256 `56b62bab6a89bc43128e35993e64e8bb6a693f36605f1803cf2a82b9eb717635`. Baseline: exact final10 binary `d7652e352a7d6b65e0d8cbad9d3afe798a7fc0bbff38b299a2593ddc8b09615b`. Full report: [`validation-render-floor-jan02-linux.md`](validation-render-floor-jan02-linux.md).

### Kept changes

- normal Linux/Windows titlebar, thread-list, and reader workspace surfaces reuse the host renderer's neutral opaque clear when startup theme polarity matches it, avoiding large rounded-rectangle fragment passes;
- high-contrast and macOS paths retain explicit fills, and runtime theme mismatches fall back to correct explicit fills;
- startup native theme follows the saved light/dark preference so the host clear and content polarity agree;
- the first visual-design slice adds a prominent sidebar compose action with a truthful plain-`N` shortcut and stronger sender/subject scan hierarchy.

### Exact input-to-visible upper-bound results

| Fixture | baseline median/p95 | current median/p95 | paired median delta | verdict |
|---|---:|---:|---:|---|
| realistic 100k | 36.545 / 50.756 ms | 19.889 / 41.369 ms | -16.538 ms | PASS ≤60 ms |
| realistic 250k | 41.555 / 58.521 ms | 21.414 / 42.311 ms | -18.113 ms | PASS ≤60 ms |

The initial 250k measurement was retained but invalidated as a gate because concurrent validation/build work was active. The clean rerun is the pass/fail row in the table. These are X11 observable-capture upper bounds, not exact compositor/frame-present timings.

## January 2 product-quality/capacity round

Exact application commit `6a5d367d118722f202e7e3777a875b5d8c7444e8`; exact interactive validation binary SHA-256 `d7652e352a7d6b65e0d8cbad9d3afe798a7fc0bbff38b299a2593ddc8b09615b`. Exact paired realistic-reader baseline commit `0bbc59dc57f099607ba59c805f3012bcb4fd316b` reproduced binary SHA-256 `3ddafcdcc5a9bb83bb8396f01421b148c754c5591febd2cb2510a54b8610e041`. Exact hosted application CI [run 53317222986](https://github.com/yakushevhk/Mail/actions/runs/53317222986) passed check, lint, 208/208 tests, all 31 benchmark entry points, and release build. Full report: [`validation-product-quality-jan02-linux.md`](validation-product-quality-jan02-linux.md).

### Kept changes

- visible thread and unread heading totals are projection metadata rather than repeated full-corpus scans;
- folder, account, and unified unread badges are fused into one exact corpus pass and cached behind explicit mail-data revision/account-shape keys;
- narrow deterministic-fixture disclosure moves into the fixed sidebar footer with deliberate non-overlapping copy;
- comfortable rows retain snippet bottom slack, recipient chips wrap into bounded rows, long search chips are ellipsized visually with full accessible names, and 250k realistic fixtures are supported;
- endpoint hostname validation fails closed on resolver-dependent, numeric, malformed, non-ASCII, or otherwise certificate-ambiguous host shapes;
- realistic `real-thr-*` lazy messages derive subject/snippet/participants/timestamp/mailbox/starred state from their resident thread projection, fixing the empty-reader defect without duplicating the heterogeneous generation formulas; only body/attachment representations are generated lazily.

### Exact results

| Measurement | Result | Target verdict |
|---|---:|---|
| Realistic 100k positive `owner-99998` warm final-byte input-to-visible proxy, paired n=20 | final8 46.980/65.991 → final10 48.982/63.815 ms median/p95 | MIXED/marginal miss: median passes, p95 misses <=60 ms by 3.815 ms; upper-bound X11 capture, not frame-present |
| Realistic 250k positive `owner-249998` warm final-byte input-to-visible proxy, paired n=20 | final8 44.874/69.518 → final10 43.013/57.012 ms median/p95 | PASS vs <=60 ms p95; upper-bound X11 capture, not frame-present |
| 100k input→present-start/end final10, n=20 | 2.176/3.942 ms start; 37.985/48.126 ms end median/p95 | PASS as present proxy; not scanout |
| 250k input→present-start/end final10, n=20 | 2.360/6.147 ms start; 41.834/65.423 ms end median/p95 | MIXED: median passes, end p95 misses <=60 ms by 5.423 ms; not scanout |
| Startup window visibility paired n=20 | final10 median/p95 23.343/29.354 ms at 100k; 25.029/60.476 ms at 250k | measured; visibility is not content paint |
| First observable content paired n=20 | final10 median/p95 250.837/313.530 ms at 100k; 278.829/469.395 ms at 250k | upstream GPU/font initialization dominates; no fake frame timing |
| Final RSS paired n=20 | final10 medians 198906/252334 KiB; paired median deltas +3310/+3392 KiB | measured explicit correct-reader rendering cost; not claimed as a regression win |
| Hosted broad scaled-prefix p95 | 663686 ns | PASS versus <=940287 ns |
| Hosted warm realistic incremental p95 | 30411 ns | PASS versus <=7.98 ms |
| Hosted realistic typed final update p95 | 14427 ns at 100k; 31078 ns at 250k | benchmark-only, not UI frame time |
| Exact physical matrix | 127 PASS / 0 FAIL / 4 BLOCKED across 131 rows; all 19 driver stages rc=0; 154 references/0 missing/0 black | PASS with blocked platform rows disclosed |
| 60-minute active+idle soak | realistic100k/250k idle RSS exactly flat `203072/259376 KiB` for the full 30-minute idle half; active post-warm drift `+1288/+4652 KiB`, last-10-minute active drift `+196/+248 KiB`; constant 38 threads, idle CPU median 0.000% | MIXED: no unbounded growth observed, but active use was not byte-flat |

Raw CSVs, frame traces, startup captures, static visual comparisons, physical matrix evidence, and security/platform logs are in [`../evidence/2027-01-02-product-quality/`](../evidence/2027-01-02-product-quality/). Direct-XCB capture and `wgpuSurfacePresent` are upper-bound proxies; neither is exact compositor scanout.

## January 2 UX/accessibility preservation round

Exact application commit `53f278231fc8ed9b087dd06c6531964e84c16fa8`; exact interactive validation binary SHA-256 `44504dd945cc819f8ba461956610cbf251e7647b1b6fd8dd3d7ee0c4cdbacdad`. Exact hosted application CI [run 53282026647](https://github.com/yakushevhk/Mail/actions/runs/53282026647) passed check, lint, 199/199 tests, all 29 benchmark entry points, and release build. Full report: [`validation-ux-accessibility-jan02-linux.md`](validation-ux-accessibility-jan02-linux.md).

### Kept changes

- compact multi-select bulk actions use the actual conversation-pane width and stack into two readable rows instead of ellipsizing `Archive`, `Read`, `Star`, `Trash`, and `Clear` into fragments;
- custom buttons, navigation rows, folder/account rows, section headers, and virtual conversation rows expose visible focus geometry;
- multi-pane Enter now activates the focused control instead of being preempted by the global open-selected shortcut, while the single-pane phone layout retains Enter as open-selected;
- folder/account/unified/thread rows expose selection/expansion state and explicit accessible names; thread names use the full model subject even when visual copy is ellipsized;
- passive empty "No attachments" reader chrome is omitted while real attachment sections remain intact;
- a headless Blood semantic-tree regression covers full thread/mailbox names, selected/checked state, and folder expansion;
- narrow empty-account explanatory copy wraps intentionally instead of clipping at 320 px, and failure/auth banner copy is concise enough to coexist with Reconnect.

### Exact results

| Measurement | Result | Target verdict |
|---|---:|---|
| First observable content, exact-final direct-XCB paired n=30 at 1k | 268.035→266.292 ms median | preserved within noise; paired-ratio median -3.45%, improved 12/30 |
| First observable content, exact-final direct-XCB paired n=30 at 50k | 306.770→292.182 ms median | preserved within noise; paired-ratio median 4.51%, improved 17/30 |
| First observable content, exact-final direct-XCB paired n=30 at 100k | 329.514→335.631 ms median | preserved within noise; paired-ratio median 1.15%, improved 16/30 |
| Content-time user CPU medians | 40.5→40.0 / 42.0→42.5 / 47.0→47.0 ticks at 1k/50k/100k | PASS; RSS slightly favorable; major faults zero except one 100k current fault |
| Realistic 100k positive `owner-99998` warm final-byte input-to-visible proxy, n=30 | 88.561→68.613 ms median | PASS/preserved within high retained host variance; upper-bound X11 capture, not frame-present |
| Hosted broad scaled-prefix p95 | 418931 ns | PASS versus <=940287 ns |
| Local sustained broad scaled-prefix p95, n=120 | 666795 ns | PASS versus <=940287 ns |
| Hosted warm incremental p95 | 29182 ns | PASS versus <=7.98 ms |
| Local sustained warm incremental p95, n=60 | 47039 ns | PASS versus <=7.98 ms |
| Required shell startup/RSS paired n=30 | current startup medians 31/34/31 ms vs baseline 34/31/32 ms; RSS medians 162774/172254/181284 KiB | RSS PASS versus 164668/173848/183316 KiB; startup noisy/preserved, visibility not frame-present |
| Exact physical matrix | 119 PASS / 0 FAIL / 3 BLOCKED across 122 rows; 16/16 driver stages rc=0 | PASS with blocked harness rows disclosed, never counted as passes |

The first-content wall distributions overlap heavily and are not a new startup-performance claim. They establish preservation for a UX-focused round within host noise; direct-XCB timing remains an observable-capture upper bound rather than compositor frame-present timing. Raw CSVs, input captures, benchmark output, static visual diffs, and matrix evidence are in [`../evidence/2027-01-02-ux-accessibility/`](../evidence/2027-01-02-ux-accessibility/).


## January 2 first-visible-content/input round

Exact application commit `4b31dee8d74f93f06a592ecbbaa63e3959dfa62d`; exact measurement-tooling commit `082e74fdf148ec40ccef46790e7c20e974baf572`; exact interactive validation binary SHA-256 `bfe2c74162372fd41d19bea392dc11f2a67a5e93c6bc7923189d1bd68a71bc79`. Exact hosted measurement-head CI [run 53213843782](https://github.com/yakushevhk/Mail/actions/runs/53213843782) passed check, lint, 193/193 tests, all 29 benchmark entry points, and release build. Full report: [`validation-first-content-jan02-linux.md`](validation-first-content-jan02-linux.md).

### Kept changes

- the root shell no longer paints an invisible full-screen quad underneath opaque panes that already tile the client area;
- transient startup toast overlays are not spent in the critical first paint when startup state is already visible in account/status chrome;
- responsive folder rows use a wider 900–1279 px pane so labels such as Operations remain readable, and folder names ellipsize deliberately;
- attachment filename width is measured from actual reader width and a redundant flexible spacer no longer halves the attachment copy column;
- measurement harnesses use direct XCB pixel counting/hashing instead of roughly 100 ms ImageMagick capture/PNG encoding; this improves observer fidelity but still does not provide frame-present timing;
- a reproducible LD_PRELOAD stage tracer is committed for diagnostic attribution only and is not linked into the application.

A progressive-reader prototype was measured and rejected: it reduced first-frame glyph/quad counts but did not meaningfully improve list-first wall time and delayed complete reader readiness to a second frame.

### Exact results

| Measurement | Result | Target verdict |
|---|---:|---|
| First observable content, direct-XCB paired n=30 at 1k | 257.176→243.394 ms median | improvement, below 10% target |
| First observable content, direct-XCB paired n=30 at 50k | 261.909→240.056 ms median | improvement, below 10% target |
| First observable content, direct-XCB paired n=30 at 100k | 334.591→294.560 ms median | 11.96% median-of-medians reduction; paired-ratio median 8.01%, so all-statistic target not claimed |
| Content-time user CPU medians | 53→36 / 53→36 / 61→43 ticks at 1k/50k/100k | PASS attribution improvement; major faults zero in final runs |
| Required shell startup proxy, paired n=30 | current medians 31/33.5/36.5 ms versus baseline 31/32/33 ms | noisy/non-causal because visibility precedes GPU/first-frame work; not hidden |
| Paired RSS medians | 162878/172248/181352 KiB | PASS versus 164668/173848/183316 KiB |
| Hosted broad scaled-prefix p95 | 648438 ns | PASS versus <=940287 ns |
| Local sustained broad scaled-prefix p95, n=120 | 672095 ns | PASS versus <=940287 ns |
| Hosted warm incremental p95 | 30406 ns | PASS versus <=7.98 ms |
| Local sustained warm incremental p95, n=60 | first 70729 ns; replication 28709 ns | PASS; spread retained as host jitter |
| Realistic 100k warm final-byte input-to-visible proxy | 84.928→58.365 ms median | 31.3% improvement; upper-bound X11 capture, not frame-present |
| Thirty-minute active+idle soak | post-active RSS exactly flat 173380/182608 KiB for 15 idle minutes | PASS versus 173848/183316 KiB; idle CPU median 0.000%, threads constant 38 |
| First `wgpuSurfacePresent` representative duration | 62.597→43.775 ms at 1k; 73.481→43.214 ms at 100k | app scene cost reduced; fixed GPU instance/device/pipeline/font initialization dominates remaining wall time |

The strict >=10% first-content target is not uniformly met across all scales/statistics even though paired medians improved at every scale and 25/30, 27/30, and 22/30 pairs improved. Raw CSVs, stage traces, paired data, benchmark logs, static visual diffs, input captures, and matrix evidence are in [`../evidence/2027-01-02-first-content/`](../evidence/2027-01-02-first-content/).

## January 1 startup/render/UX round

Exact application commit `225c29adfea1c60afaeb33e528e0cb9b415956bb`; exact interactive validation binary SHA-256 `be617d4db1946f2711c79c259bcb5f7849626fe8d1f287435fc6a624348a42bf`; exact hosted application CI [run 53179780744](https://github.com/yakushevhk/Mail/actions/runs/53179780744) passed check, lint, 193/193 tests, all 29 benchmark entry points, and release build. Full report: [`validation-startup-render-ux-jan01-linux.md`](validation-startup-render-ux-jan01-linux.md).

### Kept changes

- warm incremental indexing diffs unique sorted trigram/token key sets and uses binary-search plus in-place posting mutation instead of rebuild-style removal/insertion;
- token-prefix postings use adaptive sparse/dense logical-set representations; dense broad-token queries keep exact semantics through cardinality equality or merged oracle-verified candidates;
- identity-position corpora resolve warm updates in O(1) only after comparing authoritative source-vector ids; deleted/reordered corpora fall back to exact stable-slot resolution;
- a bounded one-entry row-projection cache is invalidated by row revision and all query/filter/account/sort/index keys;
- exact hot broad-token projection removes redundant per-row indirection only when unified-Inbox/Newest, unfiltered, duplicate-free, identity-position, and cardinality preconditions hold;
- independent startup state moves after the native window map request without painting before corpus installation; large-corpus construction again overlaps native window initialization after the map request to reduce measured mixing of transient corpus construction with the main render/input allocation stream; singleton reader conversation counting avoids materializing the same generated scaled message twice;
- visible thread-row regions and the reader pane are memoized with stamps covering content, theme, density, zoom, geometry, selection, expansion, attachments, and menus, reducing unchanged-frame redraw work without dropping event handlers;
- narrow rows use compact timestamps only where horizontal budget requires them, and bottom-navigation captions use more legible type without shrinking hit targets.

### Exact results

| Measurement | Result | Target verdict |
|---|---:|---|
| First-use scaled 100k index RSS delta | 38632→9712 KiB | PASS; 74.86% lower |
| First-use realistic mixed Unicode/multi-account 100k index RSS delta | 37312→17760 KiB | PASS; 52.40% lower |
| Hosted benchmark peak RSS, broad typed-prefix update 100k | 56.8→28.2 MiB | 50.4% lower |
| Hosted benchmark peak RSS, realistic indexed search 100k | 71.4→52.4 MiB | 26.6% lower |
| Hosted broad scaled-prefix p95 | 297287 ns | PASS vs <=940287 ns |
| Local sustained broad scaled-prefix p95, n=120 | 697967 ns | PASS vs <=940287 ns; margin 242320 ns |
| Hosted warm incremental p95 | 25101 ns | PASS vs <=7980000 ns |
| Local sustained warm incremental p95, n=60 | 41470 ns | PASS vs <=7980000 ns |
| Required shell startup proxy, paired n=30 | final medians 32/29/29.5 ms at 1k/50k/100k | MIXED/FAIL vs <=29 ms: only 50k meets it; baseline medians 31/30/30 ms |
| Paired RSS medians | 163420/172670/181870 KiB at 1k/50k/100k | PASS vs 164668/173848/183316 KiB |
| High-resolution window visibility | 18.875/18.743 ms medians at 1k/100k | diagnostic, not harness replacement |
| First observable content | 263.156/286.975 ms medians at 1k/100k | upstream GPU/font/render initialization dominates; paired content deltas -5.357/-3.684 ms medians, still capture upper bounds |
| Realistic 100k final-byte input-to-visible proxy | 98.860 ms median final vs 94.481 ms exact-baseline recheck | PASS vs <=111.739 ms, but no meaningful app improvement/regression claim because both are near the X11/VNC capture floor; upper bound not frame-present |
| Fully idle/post-active soak | exactly flat 173320/182260 KiB at 50k/100k for 15 idle minutes | PASS vs 173848/183316 KiB; idle CPU median 0.000%, threads constant 38 |

The strict all-scale startup failure is not hidden. High-resolution probes show zero median major page faults in final runs and almost no CPU before window visibility; one isolated baseline 100k major-fault outlier is retained in the raw table, while final 1k/100k runs had zero; first meaningful content occurs much later in the native GPU/font/render path. Because direct serial 100k fixture construction is only about 3.3 ms and large construction overlaps native initialization after the window map request, the remaining startup floor is not fixture or search-index work. Raw CSVs, strace phase archives, keystroke data, benchmark output, static visual diffs, and matrix evidence are in [`../evidence/2027-01-01-startup-render-ux/`](../evidence/2027-01-01-startup-render-ux/).

## January 1 posting-memory/startup round

Exact application commit `bec41946af332955ae52dd3413b3d3909f0e4f33`; exact interactive validation binary SHA-256 `85dfbbb6887ff7cb185161ce7c2a7e517182f4ef1b0ebc2cf314d9ebaf9a06ae`; exact hosted application CI [run 53143385686](https://github.com/yakushevhk/Mail/actions/runs/53143385686) passed check, lint, 189/189 tests, all 26 benchmark entry points, and release build on both attempts. Full report: [`validation-posting-memory-jan01-linux.md`](validation-posting-memory-jan01-linux.md).

### Kept changes

- adaptive sparse/dense trigram posting lists reduce first-use index memory without changing exact oracle semantics;
- token-prefix keys are packed collision-free into `u64`; broad token postings remain direct sorted sparse vectors because dense bitmap scanning was slower for hot broad queries;
- posting-map values are indexes into dense posting vectors, avoiding remove/reinsert churn;
- persistent slot-id strings were removed; stable slots use compact positions/alive metadata and exact source-vector id comparisons during rare mutations;
- exact interior-substring correctness is preserved by merged token/trigram candidate evaluation, with token-only fast paths guarded by exact cardinality equality;
- compact u32 flattened row entries replace u64 entries;
- compose/send source-vector order is append-stable while projection sorting owns visible ordering; rare physical MIME-import sorting invalidates the lazy index fail-closed.

### Exact results

| Measurement | Result | Target verdict |
|---|---:|---|
| First-use scaled 100k index RSS delta | 89764→38740 KiB | PASS; 56.84% lower, above >=25% |
| First-use realistic mixed Unicode/multi-account 100k index RSS delta | 81656→37372 KiB | PASS; 54.23% lower, above >=25% |
| Hosted benchmark peak RSS, realistic incremental update 100k | 116.1→73.7 MiB | 36.5% lower |
| Hosted benchmark peak RSS, broad typed-prefix update 100k | 107.3→56.8 MiB | 47.1% lower |
| Hosted benchmark peak RSS, realistic indexed search 100k | 114.7→71.4 MiB | 37.8% lower |
| Hosted broad scaled-prefix p95 | attempt 1 1015578 ns; attempt 2 897026 ns; local sustained n=120 p95 2073358 ns | MIXED vs <=940287 ns; hosted attempt 2 passes but jitter/sustained-local misses are explicit |
| Hosted warm incremental update p95 | 6278471 ns attempt 1; 4014793 ns attempt 2; local sustained n=40 p95 14182329 ns | MIXED: exact hosted CI passes <=7980000 ns, local sustained run misses |
| Paired shell startup proxy | 30/31.5/30 ms medians at 1k/50k/100k | FAIL vs <=29 ms; host/window startup floor remains a measured blocker |
| Paired RSS medians | 163592/172536/181634 KiB at 1k/50k/100k | PASS vs 164668/173848/183316 KiB |
| Realistic 100k positive UI query proxy | 99.3825 ms median input-to-visible capture | PASS vs <=111.739 ms; upper bound, not frame-present |
| 30-minute post-active flat-idle RSS | 172856/181504 KiB at 50k/100k | PASS vs 173848/183316 KiB; 50k margin only 992 KiB |
| Fully idle regression | RSS span exactly 0 KiB for 15 minutes; CPU mean 0.0056/0.0033%, median 0.000%; threads constant | PASS |

The startup failure is strict and not hidden: the required shell harness has a roughly 10 ms polling quantum, but all final medians remain above 29 ms. The first-use process probes are one process per build/workload, not paired medians; raw per-byte samples are archived in `evidence/2027-01-01-posting-memory/perf/index-memory/`. The input-to-visible proxy includes capture/encode/poll overhead and is not input-to-present latency.

## January 1 general-index/startup round

Exact application commit `108e5393d1259050e747eb6c81f513cc9c2b8cc8`; exact interactive validation binary SHA-256 `8a98658b6ce268c64e5ef5a2b588214f8de33d9e566e40180b1fcdd3ef437f94`; exact hosted application CI [run 53121529420](https://github.com/yakushevhk/Mail/actions/runs/53121529420) passed check, lint, 185/185 tests, all 24 benchmark entry points, and release build. Full report: [`validation-general-index-jan01-linux.md`](validation-general-index-jan01-linux.md).

### Kept changes

- exact lowercase ASCII byte trigrams and ASCII alphabetic token prefixes form one general incremental corpus index;
- stable slots map back to current vector positions after deletion/reordering and `alive` prevents stale rows;
- trigram candidates are oracle-verified, while pure token-prefix queries can use token postings authoritatively;
- the scaled-only decimal inverse fast path was removed, so scaled and realistic corpora share the general index;
- realistic fixtures mix multi-account mail, Unicode, duplicate subjects, and collision-heavy prefixes at distinct 1k/50k/100k sizes;
- incremental update/delete correctness is covered without rebuilding the corpus;
- the default native window/scene is smaller, and 100k corpus construction overlaps native window initialization while the complete corpus is still installed before the first event-loop draw.

### Exact results

| Measurement | Result | Target verdict |
|---|---:|---|
| Hosted realistic 100k positive indexed owner query | 0.0092596 ms median / 0.0092714 ms p95 | PASS |
| Hosted realistic 100k oracle full scan | 3.317329 ms median / 3.323693 ms p95 | comparison baseline; indexed is about 358× faster median |
| Hosted realistic 50k indexed/oracle | 0.0038330 ms vs 1.577705 ms median | PASS; about 412× faster median |
| Hosted realistic 1k indexed/oracle | 0.0004838 ms vs 0.033816 ms median | PASS; about 70× faster median |
| Hosted broad scaled-prefix p95 | 0.895512 ms | PASS vs <=2.283 ms |
| Quiet local broad scaled-prefix, two n=120 repeats | 1.226611 / 1.379173 ms p95 | PASS vs <=2.283 ms |
| Legacy shell paired startup proxy | 32/30/35 ms medians at 1k/50k/100k | FAIL vs <=29 ms; disclosed, not relabelled |
| Paired 100k startup proxy | 54 ms baseline → 35 ms final | shell FAIL absolute, PASS >=20% alternative; 35.2% median reduction |
| Supplemental startup visibility | 22.494/27.009/22.511 ms final medians at 1k/50k/100k | PASS vs <=29 ms; 100k baseline 42.063→22.511 ms, 46.5% reduction, still not frame-present |
| Paired 1k RSS | 163604 KiB median | PASS vs <=164668 KiB |
| Paired 50k RSS | 172684 KiB median | PASS vs <=173848 KiB |
| Paired 100k RSS | 181944 KiB median | PASS vs <=183316 KiB |
| Realistic positive owner UI query proxy | 111.739 ms median input-to-visible-capture | upper-bound end-to-end proxy, not frame-present |
| No-input list capture control | 37.048 ms median | harness-cost context only |

The realistic benchmark originally used `owner-99999`, but that fixture index is deliberately displaced by the Unicode-subject special case and therefore produced an empty probe. Final benchmarks use positive `owner-99998`; the rejected capture is archived separately. Warm incremental update remains costly at about 7.6 ms median for a forward+reverse subject-update pair because compact posting vectors require removal scans. The 100k startup overlap keeps two persistent worker threads (38 total rather than 36), an explicit tradeoff.

Supplemental exact-native probes also quantify why the search index is lazy. Scaled 100k RSS moved from 183380 KiB before typing to 272932 KiB after first index construction (+89552 KiB); realistic 100k moved from 197332 KiB to 278732 KiB (+81400 KiB). These measurements are single exploratory probes, not paired startup targets, and raw per-byte samples are archived in `evidence/2027-01-01-general-index/perf/index-memory/`. The paired startup/idle ceilings above still pass because no index is built until the user enters a query of at least three bytes; indexed-search memory remains an explicit limitation.

### Thirty-minute active+idle regression

Two exact-binary instances ran concurrently at 50k and 100k for 1800 seconds. The first half received real X11 key input every four seconds; the second half was left idle. Raw samples and analysis are in `evidence/2027-01-01-general-index/perf/soak-final/`.

| Scale | Active realization | Fully idle RSS | Fully idle CPU | Threads |
|---:|---|---|---|---|
| 50k | 176732→177628 KiB from 60s warm active to last active (+896 KiB) | exactly flat 177632 KiB for 15 minutes | mean 0.004%, median 0.000%, max interval 0.067% | exactly 36 after startup |
| 100k | 183916→184216 KiB from 60s warm active to last active (+300 KiB) | exactly flat 184236 KiB for 15 minutes | mean 0.004%, median 0.000%, max interval 0.033% | exactly 38 after startup |

Flat-idle regression, thread-count stability, and the <=0.2% idle-CPU target pass. A strict post-active interpretation of the paired RSS ceilings does not pass: final idle RSS is 3784 KiB above 173848 KiB at 50k and 920 KiB above 183316 KiB at 100k. This is active-input realization cost, not a continuing idle leak; it is disclosed rather than relabelled as whole-run flat RSS.

## December 31 next-performance round

Exact application commit `37f4d45994eeb56ea36d1d5c79729d33d8fc46c6`; exact interactive validation binary SHA-256 `71211ba6cb0a6638b3c5c956fabebe2349f09013fe723d0f1d37094f22661b13`; exact hosted application CI [run 53011957450](https://github.com/yakushevhk/Mail/actions/runs/53011957450) passed check, lint, 180/180 tests, all 17 benchmark entry points, and release build. Full report: [`validation-next-performance-dec31-linux.md`](validation-next-performance-dec31-linux.md).

### Kept optimizations

- fixed-height virtual row tags are packed into one `u64` per row instead of parallel height/header arrays;
- the mail list uses a compact fixed-row virtual index rather than multi-MiB general Fenwick trees;
- no-search/Newest rows are constructed directly in one source pass;
- row realization uses a conservative viewport estimate instead of realizing up to 2000 pt;
- trailing overscan is zero after regression-testing the synchronous scroll/draw invariant, while leading overscan remains;
- exact generated-subject search uses a decimal-prefix-aware inverse index for unmodified scaled fixtures and falls back to a full scan once non-generated threads exist.

### Exact results

| Measurement | Result | Target verdict |
|---|---:|---|
| Local 100k exact typed search, focused n=80 | 0.000387 ms median / 0.000452 ms p95 | PASS vs <=2.90 ms p95 |
| Hosted 100k exact typed search | 0.000409 ms median / 0.000410 ms p95 | PASS |
| Local 100k broad prefix, focused n=80 | 1.529115 ms median / 2.283128 ms p95 | PASS vs <=2.70 ms p95 |
| Hosted 100k broad prefix | 1.161721 ms median / 1.172673 ms p95 | PASS |
| Paired 1k startup proxy | 33 ms median | FAIL vs <=29 ms; no same-feature improvement |
| Paired 50k startup proxy | 31 ms median | FAIL vs <=29 ms and no >=20% improvement |
| Paired 100k startup proxy | 49 ms median | FAIL vs <=29 ms and no >=20% improvement |
| Paired 1k RSS | 164692 KiB median | FAIL vs <=164668 KiB by 24 KiB |
| Paired 50k RSS | 173848 KiB median | PASS vs <=180904 KiB |
| Paired 100k RSS | 183316 KiB median | PASS vs <=192748 KiB |
| Final 50k active+idle soak | 178360 KiB exactly flat across all fully idle samples; threads exactly 36 | PASS vs <=180904 KiB |
| Final 100k active+idle soak | 188004 KiB exactly flat across all fully idle samples; threads exactly 36 | PASS vs <=192748 KiB |
| Fully idle soak CPU | mean 0.004% at both scales, median 0.000%, max interval 0.033% | PASS vs <=0.2% |

The exact-search fast path is specific to the deterministic scaled corpus and is documented as indexed-cache architecture evidence, not real-provider search performance proof. Startup remains dominated by native window/runtime visibility noise; earlier intermediate batches showed larger apparent improvements, but exact final paired evidence does not support claiming the startup target. Raw paired CSVs, analyses, focused benchmark output, CI artifacts, and target evaluation are in [`../evidence/2026-12-31-next-performance/perf/`](../evidence/2026-12-31-next-performance/perf/). The 1800-second concurrent active+idle soak ended with exactly flat fully idle RSS (178360/188004 KiB), mean fully idle CPU 0.004%, median 0.000%, and exactly 36 threads at both scales. Active input realization produced bounded warm increases (+660/+260 KiB) before the idle phase; this is documented rather than relabeled as whole-window flat RSS.

## December 31 transport-readiness performance round

Exact application commit `27d446a7eaf9f5f4c2400087321125701b0fe2f7`; exact interactive validation binary SHA-256 `3d5efed7173d44ad6c86e219e807f034de409aedcd617061f9b186d4464f2c15`; exact hosted application CI [run 52935573535](https://github.com/yakushevhk/Mail/actions/runs/52935573535) passed. Full report: [`validation-transport-readiness-dec31-linux.md`](validation-transport-readiness-dec31-linux.md).

### Kept transport-round optimizations

- exact scaled-subject queries use a bounded deterministic numeric index rather than scanning/generated-string matching;
- broad scaled-subject queries use fixed-text possibility checks before row work;
- newest-mode date-section flattening is a single pass when ordering is already timestamp-monotonic;
- visible virtual-list rebuilds pre-size height/head vectors and avoid an extra entries clone;
- scalable fixture generation pre-sizes its thread vector;
- idle window polling uses a 2000 ms timeout because the Linux host already shortens the wait for animation/display ticks while input wakes immediately.

### Exact results

| Measurement | Result | Target verdict |
|---|---:|---|
| Local 100k exact typed search, focused quiet n=80 | 2.740897 ms median / 2.902474 ms p95 | PASS vs <=3.169 ms p95 |
| Local 100k broad typed prefix, focused quiet n=80 | 2.471697 ms median / 2.696937 ms p95 | PASS vs <=3.732 ms median |
| Hosted 100k exact typed search | 2.238376 ms median / 2.262229 ms p95 | PASS vs <=5 ms p95 |
| Hosted 100k broad typed prefix | 2.259680 ms median / 2.266234 ms p95 | PASS vs <=5 ms p95 |
| Paired 1k startup proxy | 34 ms median | FAIL vs <=29 ms |
| Paired 50k startup proxy | 46 ms median | FAIL if <=29 ms is applied to large fixtures |
| Paired 100k startup proxy | 71 ms median | FAIL if <=29 ms is applied to large fixtures |
| Paired 1k RSS | 165972 KiB median | FAIL vs <=164668 KiB |
| Final 50k active+idle soak RSS | exactly 181104 KiB idle, span 0 KiB | FAIL vs <=180904 KiB by 200 KiB |
| Final 100k active+idle soak RSS | exactly 192724 KiB idle, span 0 KiB | PASS vs <=192748 KiB by 24 KiB |
| Fully idle 30-minute soak CPU | mean 0.054% 50k / 0.119% 100k, median 0.000% both | PASS vs <=0.2% |

Active keyboard input produced bounded RSS steps (+512 KiB at 50k, +676 KiB at 100k) before the idle phase; idle RSS then stayed exactly flat and threads stayed exactly 36. The positive whole-soak linear slope spans that active-input step and is not continuing idle growth. Raw paired CSVs, soak data, analysis, allocation profiles, CI output, memory-map evidence, and the exact target evaluation are in [`../evidence/2026-12-31-transport-readiness/perf/`](../evidence/2026-12-31-transport-readiness/perf/). Linux `perf` CPU sampling is blocked by kernel/capability configuration; no sudo or host security setting was changed. Window-visible startup remains a proxy rather than frame-present timing.

## December 31 polish/performance round

Exact application commit `6e43d0c39f164dc4bf4693e04a9fc9c91278d091`; exact local interactive/performance binary SHA-256 `597b968d848aa89e62f3bfda3a2f62b121e8332c851affd2ee5cbbd5cd203fa3` (default `blood build`, matching the baseline harness); exact hosted CI [run 52881134011](https://github.com/yakushevhk/Mail/actions/runs/52881134011) passed. Full validation report: [`validation-polish-dec31-linux.md`](validation-polish-dec31-linux.md). The exact-final comprehensive physical control/state matrix is 101 PASS / 0 FAIL / 2 BLOCKED across 103 rows; the two BLOCKED rows are OS-theme/API harness limits rather than app failures.

### Kept optimizations

- redraw/list selection avoids a second full `visible_thread_indices` filter/search scan for heading counts;
- visible rows and sidebar account rows are read-borrowed instead of cloned;
- memo stamps encode deterministic subject/snippet identity without allocating generated text;
- query-invariant fixed-text possibility checks run once per search rather than once per row;
- deterministic scaled subjects/snippets are lazy while search uses virtual non-allocating matchers;
- virtual row memo keys are bounded to 32 slots while stamps include thread identity and action-relevant inputs;
- scaled custom-label membership is virtual until a row is locally edited, preserving removal/reapply/undo semantics without resident label vectors for unmodified rows.

### Search results

| Workload | Baseline local median/p95 | Final local median/p95 | Final exact CI median/p95 |
|---|---:|---:|---:|
| 100k exact typed search update | 18.161 / 18.834 ms | 3.135 / 3.169 ms | 2.921 / 2.949 ms |
| 100k direct virtual search | 18.453 / 19.717 ms | 3.074 / 3.094 ms | 2.901 / 2.911 ms |
| 100k broad prefix typed search | 3.732 / 13.808 ms | 4.579 / 4.747 ms | 4.956 / 5.034 ms |
| 50k exact typed search update | not present in baseline benchmark | 1.515 / 1.531 ms | 1.406 / 1.416 ms |

The exact CI p95 target `<=25 ms` is met. The local exact-search improvement is roughly 83% median/p95; against the exact redesign hosted baseline it is roughly 88%. Exact-search benchmark peak RSS falls from 36.6 MiB baseline to 26.5 MiB final. The broad-prefix local median is not claimed as an improvement and is reported in the validation report.

### Paired n=15 process comparison

| Build | Window-visible median | Window-visible mean | RSS median | PSS median | Threads | Idle CPU median |
|---|---:|---:|---:|---:|---:|---:|
| Baseline `3aedb9a` | 27 ms | 27.867 ms | 164668 KiB | 106446 KiB | 36 | 0.000% |
| Final `6e43d0c` | 27 ms | 27.667 ms | 165676 KiB | 106797 KiB | 36 | 0.333% |

The startup target `<=29 ms` median is met. Paired deltas have median `+1.0 ms` but mean `−0.200 ms` within the polling quantum, so no startup regression is claimed. True cold-cache visibility medians are baseline `46.589 ms` and final `45.520 ms` after successful cache drops. The 1k RSS cost is `+1008 KiB`, reported as a miss rather than hidden. Controlled large-fixture probes after 220 keydowns measure final RSS `180680 KiB` at 50k and `192380 KiB` at 100k. In the authoritative concurrent active+idle 30-minute soak, final RSS is `180904 KiB` at 50k and `192748 KiB` at 100k, both below the required `181128/198060 KiB` ceilings. Threads remain exactly 36, post-transition idle CPU mean/median is 0.197/0.200% at 50k and 0.198/0.200% at 100k, and both RSS series are exactly flat for the final 870 sampled seconds after one small boundary page-residency step.

### Input proxy caveat

Input-to-ImageMagick-capture combined medians are baseline `125.868 ms` (n=15) and final `127.852 ms` (n=30). This proxy includes capture/encode time and is not frame-present latency; it is not interpreted as exact user-visible latency. One final run had a 190.884 ms capture outlier and is retained in the raw evidence. True input-to-present remains blocked without correlated frame timestamps.

## December 30 Outlook-inspired redesign performance

This is the current redesign evidence at application SHA `3aedb9a75ee673038ccdf53deb2e9cf86eddc2f4`. Exact application CI is [run 52847380996](https://github.com/yakushevhk/Mail/actions/runs/52847380996), which passed check, lint, 165/165 tests, all 16 benchmark entry points, and release build on the free Ubuntu runner.

### Search after reusable query plans and lazy snippets

The redesign first retained the prior exact-search envelope, then two additional measured optimizations were kept:

1. ASCII case-insensitive matching builds one reusable Boyer-Moore-Horspool-style query plan per visible search instead of restarting a byte-at-a-time scan independently for every row.
2. deterministic scaled snippets are materialized only for visible rows and matched lazily for search instead of being resident for every thread.

| 100k exact query | Local median | Local p95 | Hosted CI median | Hosted CI p95 |
|---|---:|---:|---:|---:|
| typed update `Scaled conversation 99999` | 17.950 ms | 19.454 ms | 23.776 ms | 24.001 ms |
| direct virtual search projection | 17.629 ms | 18.440 ms | 23.751 ms | 24.992 ms |

The redesign target p95 <=25 ms is met locally and in exact hosted CI. Local raw output: [`../evidence/2026-12-30-redesign/perf/bench-redesign-3aedb9a.txt`](../evidence/2026-12-30-redesign/perf/bench-redesign-3aedb9a.txt); CI key lines: [`../evidence/2026-12-30-redesign/perf/ci-52847380996-key-lines.txt`](../evidence/2026-12-30-redesign/perf/ci-52847380996-key-lines.txt). These remain reducer/model measurements, not input-to-present latency.

### Exact paired baseline/redesign process comparison

The paired comparison alternated exact baseline `e03cbf7` and final redesign `3aedb9a` for 12 runs each with the same 1k fixture, host, display, and script. Raw CSV: [`../evidence/2026-12-30-redesign/perf/paired-e03cbf7-redesign-n12.csv`](../evidence/2026-12-30-redesign/perf/paired-e03cbf7-redesign-n12.csv); analysis: [`../evidence/2026-12-30-redesign/perf/paired-analysis.txt`](../evidence/2026-12-30-redesign/perf/paired-analysis.txt).

| Build | Window-visible median | Window-visible mean | RSS median | PSS median | Threads | Idle CPU median |
|---|---:|---:|---:|---:|---:|---:|
| Baseline `e03cbf7` | 27.5 ms | 27.750 ms | 162642 KiB | 105772 KiB | 36 | 0.333% |
| Redesign `3aedb9a` | 29.0 ms | 28.667 ms | 164934 KiB | 106467 KiB | 36 | 0.333% |

Paired startup-proxy deltas have median `+1.0 ms`, mean `+0.917 ms`, range `−1..+3 ms`, with eight positive and three negative pairs. This is a small measured cost, not a major startup regression, subject to the same polling-quantum caveat. The redesign carries about 2.3 MiB additional 1k RSS; at 50k/100k the lazy-snippet optimization more than paid for the richer chrome.

### Lazy snippet memory proof

The first final-candidate 50k measurement was `186136 KiB` RSS, slightly above the required `185000 KiB` ceiling. Storing deterministic generated snippets for every scaled thread was the avoidable resident cost. After lazy snippet materialization, a direct one-shot before/after probe at the same 50k workload measured `185792 KiB` before and `180140 KiB` after. That probe is optimization evidence; the authoritative flatness/ceiling evidence is the exact concurrent thirty-minute soak below.

### Exact concurrent thirty-minute 50k/100k soak

| Fixture scale | Duration | Warm RSS first | Warm RSS last | Warm RSS growth | Threads | Post-600s CPU median |
|---|---:|---:|---:|---:|---:|---:|
| 50k | 1803 s | 181128 KiB | 181128 KiB | 0 KiB | exactly 36 | 0.267% |
| 100k | 1803 s | 197888 KiB | 198060 KiB | 172 KiB | exactly 36 | 0.233% |

Both scale ceilings are met: 50k `181128 <= 185000 KiB`; 100k `198060 <= 210000 KiB`. The 100k series has one early +172 KiB allocator/page-residency step during warm-up and then remains exactly flat for the remainder; there is no sustained memory or thread growth. Early CPU samples include initialization plus concurrent physical screenshot validation on the same display, so the stable idle figure is reported after 600 s: 50k mean 0.269% / median 0.267% / range 0.200–0.419%; 100k mean 0.263% / median 0.233% / range 0.167–0.419%. Raw CSV: [`../evidence/2026-12-30-redesign/perf/concurrent-soak-3aedb9a.csv`](../evidence/2026-12-30-redesign/perf/concurrent-soak-3aedb9a.csv); analyses: [`concurrent-soak-analysis.txt`](../evidence/2026-12-30-redesign/perf/concurrent-soak-analysis.txt), [`concurrent-soak-post600-analysis.txt`](../evidence/2026-12-30-redesign/perf/concurrent-soak-post600-analysis.txt).


## Model/projection benchmarks

The cold-runner CI medians below are from exact final application commit `7d2efe64c2ad63b9b29e88157c55a7cfc76c6a40` in [run 52746282564](https://github.com/yakushevhk/Mail/actions/runs/52746282564); raw CI output is committed. CI command: `blood bench --frozen --samples 5`.

| Benchmark | Median | p95 | Peak RSS |
|---|---:|---:|---:|
| Build 1k fixture | 139.812 µs | 143.017 µs | 2.4 MiB |
| Build 10k fixture | 1.519 ms | 1.613 ms | 6.7 MiB |
| Visible projection, 1k | 73.643 µs | 79.208 µs | 3.3 MiB |
| Visible projection, 10k | 946.095 µs | 1.017 ms | 15.1 MiB |
| Search projection, 10k | 2.968 ms | 3.009 ms | 17.1 MiB |
| Thread row memo stamp | 41.88 ns | 42.33 ns | 3.3 MiB |
| Virtual search projection, 50k | 12.835 ms | 13.091 ms | 71.1 MiB |
| Virtual search projection, 100k | 25.212 ms | 26.770 ms | 141.5 MiB |
| Virtual entry flattening, 50k | 429.175 µs | 442.782 µs | 71.5 MiB |
| Virtual rebuild, 50k | 6.620 ms | 6.702 ms | 78.8 MiB |
| 100 model-level virtual scroll steps, 50k | 85.982 µs | 88.812 µs | 71.0 MiB |
| 100 model-level virtual scroll steps, 100k | 205.818 µs | 208.545 µs | 141.5 MiB |

These are model/projection measurements, not full render-time measurements. The 100k scroll benchmark is a model-level virtual-window operation; native wheel/keyboard scrolling at 1k/50k/100k was also verified in the live-window matrix.



## December 30 product/security milestone evidence

This subsection is the current application evidence at `e03cbf74eb025825128cb612a4b0562be00c6714`; older subsections remain as historical proofs for individual optimizations. Exact application CI is [run 52806071942](https://github.com/yakushevhk/Mail/actions/runs/52806071942), which passed check, lint, 155/155 tests, all benchmark entry points, and release build on the free Ubuntu runner. Raw key lines: [`../evidence/2026-12-30-milestone1940/perf/ci-52806071942-key-lines.txt`](../evidence/2026-12-30-milestone1940/perf/ci-52806071942-key-lines.txt).

### Search and virtual projection

Two measured search optimizations were kept because they preserved semantics and improved both local and hosted exact-query evidence:

1. ASCII case-insensitive matching no longer allocates lowercase copies for every subject/participant/snippet/body scan. Non-ASCII bytes retain exact-byte semantics; Unicode case folding is not claimed.
2. Lazy generated-message fallback no longer rescans subject/snippet fields already searched on the resident `ThreadSummary`; it searches only sender/body/attachment/MIME fields not present in that summary.

| 100k workload | Local median | Local p95 | Hosted CI median | Hosted CI p95 |
|---|---:|---:|---:|---:|
| exact typed update `Scaled conversation 99999` | 19.423 ms | 21.439 ms | 24.132 ms | 24.291 ms |
| exact virtual search projection | 19.085 ms | 20.097 ms | 23.909 ms | 25.193 ms |
| broad typed prefix `Scaled` | 3.815 ms | 4.062 ms | 3.952 ms | 4.040 ms |

The exact-query p95 target of <=30 ms is met locally and on hosted CI. Local raw output: [`../evidence/2026-12-30-milestone1940/perf/bench-e03cbf7-samples20.txt`](../evidence/2026-12-30-milestone1940/perf/bench-e03cbf7-samples20.txt). These are reducer/model measurements, not input-to-present latency.

### Source-index virtual projection and RSS

The hot virtual-list path no longer clones a `Vec<ThreadSummary>` for every redraw/search/rebuild. It projects source indices into the resident thread index; virtual entries store source indices, row rendering reads resident summaries, and stable anchors resolve ids only during rebuilds. The duplicate per-row thread-entry-id vector was removed.

### Paired final process measurement

The paired comparison uses exact previous application binary `20d4ee8` versus exact final `e03cbf7`, 20 alternating runs each, same 1k deterministic fixture, host, display, and script. Raw CSV/analysis: [`../evidence/2026-12-30-milestone1940/perf/paired-e03cbf7-n20.csv`](../evidence/2026-12-30-milestone1940/perf/paired-e03cbf7-n20.csv), [`../evidence/2026-12-30-milestone1940/perf/paired-e03cbf7-n20-analysis.txt`](../evidence/2026-12-30-milestone1940/perf/paired-e03cbf7-n20-analysis.txt).

| Build | Window-visible median | Window-visible mean | RSS median | PSS median | Threads | Idle CPU median |
|---|---:|---:|---:|---:|---:|---:|
| Previous `20d4ee8` | 28.0 ms | 30.50 ms | 162870 KiB | 91430.5 KiB | 36 | 0.333% |
| Final `e03cbf7` | 27.0 ms | 29.25 ms | 162578 KiB | 90258.5 KiB | 36 | 0.333% |

Paired startup-proxy deltas (final minus previous) have median `-1.0 ms`, mean `-1.25 ms`, range `-15..+13 ms`, with 3 positive and 12 negative pairs. The roughly 10 ms polling quantum still prevents a precise first-presented-frame claim, but there is no startup regression and the final median is below the <=35.5 ms target envelope.

### Exact concurrent 50k/100k thirty-minute soaks

Two exact final release processes ran concurrently for 1803 seconds, one with the deterministic 50k fixture and one with the deterministic 100k fixture, using isolated config/state files. The raw CSV and logs are in [`../evidence/2026-12-30-milestone1940/perf/soak-concurrent-e03cbf7.csv`](../evidence/2026-12-30-milestone1940/perf/soak-concurrent-e03cbf7.csv) and [`../evidence/2026-12-30-milestone1940/perf/soak-logs/`](../evidence/2026-12-30-milestone1940/perf/soak-logs/); analysis is in [`../evidence/2026-12-30-milestone1940/perf/soak-concurrent-e03cbf7-analysis.txt`](../evidence/2026-12-30-milestone1940/perf/soak-concurrent-e03cbf7-analysis.txt).

| Scale | Warm RSS | Final RSS | RSS behavior | Threads | Post-60s CPU median | Post-60s CPU mean/range |
|---|---:|---:|---|---:|---:|---:|
| 50k concurrent process | 184384 KiB | 184384 KiB | exactly flat after warm-up | 36 throughout | 0.233% | mean 0.241%, range 0.167–0.333% |
| 100k concurrent process | 206572 KiB | 206692 KiB | one early +120 KiB page-residency/allocator step at 390 s, then exactly flat for the final 1413 s | 36 throughout | 0.233% | mean 0.266%, range 0.167–1.700% |

This is honest evidence of no sustained memory/thread growth, not a claim of byte-identical RSS for the 100k process from the first warm sample. The isolated CPU maxima coincide with concurrent process/system scheduling and the medians remain well below 0.5%. Against the previous exact baselines, final RSS is down 31208 KiB (14.5%) at 50k and 54236 KiB (20.8%) at 100k. Final memory also satisfies the milestone ceilings: 50k `184384 <= 205000 KiB`; 100k `206692 <= 235000 KiB`.


## December 30 product-polish process evidence

This subsection is historical product-polish application evidence at `20d4ee84591b11a00eea3deed517f5f213d4ef61`; it is superseded as current evidence by the product/security subsection above.

Local `blood bench --samples 20` exact-final output is committed as [`../evidence/2026-12-30-product/perf/bench-final.txt`](../evidence/2026-12-30-product/perf/bench-final.txt). The two requested typed-update workloads remain below the 35 ms p95 requirement on both the local host and exact hosted CI:

| 100k typed update | Local median | Local p95 | Hosted CI median | Hosted CI p95 |
|---|---:|---:|---:|---:|
| exact query `Scaled conversation 99999` | 24.409 ms | 25.212 ms | 25.464 ms | 25.764 ms |
| broad prefix `Scaled` | 14.355 ms | 17.909 ms | 14.816 ms | 15.472 ms |

Exact application CI: [run 52775923783](https://github.com/yakushevhk/Mail/actions/runs/52775923783). CI also ran check, lint, 136/136 tests, all 16 benchmark entry points, and release build successfully on the free Ubuntu runner.

### Lazy large-message materialization

The largest controllable application-side RSS cost was duplicate eager storage of full 50k/100k message records beside the resident thread projection. The interactive shell now keeps the full thread index resident but materializes complete scaled message records only for selected/opened or locally modified conversations. Targeted undo capture materializes only affected rows before recording prior state. Search preserves metadata/body/attachment semantics through deterministic generated-message matching rather than eagerly constructing the whole corpus.

Process-map evidence is committed in [`../evidence/2026-12-30-product/perf/memory-map-analysis.txt`](../evidence/2026-12-30-product/perf/memory-map-analysis.txt). In this Linux VNC/software-rendering environment each process carries a large fixed renderer/platform floor: approximately 56.7 MiB LLVM file-backed mappings, 12.7 MiB Vulkan file-backed mappings, and 37 MiB other file-backed libraries/fonts. The heap scales with the resident synthetic thread corpus. Public Blood 0.0.26 diagnostics do not expose exact render-node/allocation counters, so no finer ownership claim is made.

### Paired final process measurement

The paired comparison uses exact previous application binary `7d2efe6` versus exact final `20d4ee8`, 20 alternating runs each, same 1k deterministic fixture, host, display, and script. Because passive soak windows can coexist with measurement runs, `scripts/measure_performance.sh` now waits for a newly created BloodMail window id rather than any existing BloodMail window. The workloads were alternating under the same concurrent conditions, so the comparison remains paired rather than one-sided. Raw CSV/analysis: [`../evidence/2026-12-30-product/perf/paired-final-n20.csv`](../evidence/2026-12-30-product/perf/paired-final-n20.csv), [`../evidence/2026-12-30-product/perf/paired-final-n20-analysis.txt`](../evidence/2026-12-30-product/perf/paired-final-n20-analysis.txt).

| Build | Window-visible median | Window-visible mean | RSS median | PSS median | Threads | Idle CPU median |
|---|---:|---:|---:|---:|---:|---:|
| Previous `7d2efe6` | 27.5 ms | 30.40 ms | 163162 KiB | 82013 KiB | 36 | 0.333% |
| Final `20d4ee8` | 27.0 ms | 29.05 ms | 162840 KiB | 80370.5 KiB | 36 | 0.333% |

Paired startup-proxy deltas (final minus previous) have median `-0.5 ms`, mean `-1.35 ms`, range `-15..+13 ms`, with 6 positive and 10 negative pairs. There is no startup regression in this measurement, though the roughly 10 ms polling quantum still prevents a precise first-presented-frame claim. Final 1k RSS is about 322 KiB lower and PSS about 1.6 MiB lower in median; idle CPU and thread count are unchanged.

### Exact concurrent 50k/100k thirty-minute soaks

### Exact concurrent 30-minute fixture-scale soaks

Two independent instances of the exact `20d4ee8` binary ran concurrently for 1801 seconds each with isolated config/state files. The 50k and 100k processes were passive after deterministic fixture startup and are not throughput claims.

| Fixture | Samples | Duration | RSS after warm-up | Threads | Post-60s idle CPU |
|---|---:|---:|---|---:|---|
| 50k | 61 | 1801 s | exactly 215592 KiB start/end/min/max | exactly 36 | mean 0.234%, median 0.233%, range 0.167–0.433% |
| 100k | 61 | 1801 s | exactly 260928 KiB start/end/min/max | exactly 36 | mean 0.236%, median 0.233%, range 0.167–0.433% |

Both analyses report zero RSS and zero thread-count growth. Raw CSVs, analyses, and app stdout/stderr are committed in [`../evidence/2026-12-30-product/perf/`](../evidence/2026-12-30-product/perf/). The stderr logs repeat the harness `XDG_RUNTIME_DIR not set` environment warning; they do not show an application panic or crash.


## Typed-search update optimization proof

The responsive milestone initially called the full visible projection twice for every typed-search update: once to repair selection and once to rebuild the visible virtual list. A benchmark-only reproduction at 100k rows measured:

| 100k typed update | Before median | Before p95 | After median | After p95 |
|---|---:|---:|---:|---:|
| exact query `Scaled conversation 99999` | 73.590 ms | 103.240 ms | 25.539 ms | 27.415 ms |
| broad prefix `Scaled` | 86.076 ms | 101.701 ms | 25.711 ms | 34.488 ms |

The optimization computes the visible projection once, repairs selection against it, and passes the same vector into the virtual-list rebuild. It preserves search semantics while removing the duplicate full-corpus scan. Exact before/after raw output is committed as [`../evidence/2026-12-30-responsive/typed-search-before.txt`](../evidence/2026-12-30-responsive/typed-search-before.txt) and [`../evidence/2026-12-30-responsive/typed-search-after.txt`](../evidence/2026-12-30-responsive/typed-search-after.txt). These are in-process update-path benchmarks, not input-to-present render latency.

## Undo memory optimization proof

Undo previously cloned the complete thread and message vectors for every local action. The current implementation captures only affected per-thread/per-message prior state. The comparison benchmark intentionally keeps the old algorithm as a benchmark-only measurement so the tradeoff remains reproducible:

| 100k undo strategy | Median | p95 | Peak RSS |
|---|---:|---:|---:|
| Legacy full mailbox snapshot — local host | 46.151 ms | 48.287 ms | 197.7 MiB |
| Current targeted capture — local host | 1.044 ms | 11.117 ms | 141.4 MiB |
| Legacy full mailbox snapshot — hosted CI cross-check | 29.739 ms | 30.213 ms | 197.9 MiB |
| Current targeted capture — hosted CI cross-check | 0.983 ms | 1.016 ms | 141.5 MiB |

The local targeted-capture p95 is noisy because benchmark process memory/page-cache behavior is not isolated; the hosted CI cross-check is included so the comparison is not dependent on one host. Both environments show the same order-of-magnitude reduction in snapshot work and about 56 MiB lower peak RSS.

The native 100k addendum also sampled the real app process around a visible-row star/undo action: 349076 KiB before, 349132 KiB while Undo was visible, 349092 KiB after Undo, and 349088 KiB after expiry. The transient +56 KiB is allocator-noise scale and does not show full-corpus snapshot growth. Raw evidence: [`../evidence/2026-12-30-polish/native/undo-addendum/`](../evidence/2026-12-30-polish/native/undo-addendum/) and [`../evidence/2026-12-30-polish/bench-undo-targeted-proof.txt`](../evidence/2026-12-30-polish/bench-undo-targeted-proof.txt).

## Historical paired native-process measurements through `7d2efe6`

Window-visible timing is a proxy measured by launching the process and polling `xdotool` until a new BloodMail window appeared. It is not a precise first-presented-frame metric. The comparison uses exact baseline `a6a283bea48be6b8a947b79ef54ae2bbae406e92` and the current branch release, **20 alternating paired runs each**, same 1k deterministic fixture, host, display, and measurement script. Collection is reproducible with `scripts/measure_performance.sh`; summary statistics are reproducible with `scripts/analyze_paired_performance.py`. Raw CSV: [`../evidence/2026-12-30-responsive/perf/paired-final-n20.csv`](../evidence/2026-12-30-responsive/perf/paired-final-n20.csv).

| Build | Window-visible median | Window-visible mean | RSS median | PSS median | Threads | Idle CPU median |
|---|---:|---:|---:|---:|---:|---:|
| Baseline `a6a283b` | 27.5 ms | 29.95 ms | 160152 KiB | 103778.5 KiB | 36 | 0.333% |
| Current `7d2efe6` | 26.5 ms | 28.35 ms | 163036 KiB | 106386 KiB | 36 | 0.333% |

Paired per-run startup deltas (current minus baseline) have median `-0.5 ms`, mean `-1.60 ms`, range `-25..+13 ms`, with 8 positive and 10 negative pairs. The earlier `35.5→43.5 ms` measurement therefore did not reproduce as a stable regression in the exact final paired run; the measured proxy is within the target envelope and does not support keeping any speculative startup change. This does not prove zero cost, because the polling quantum is roughly 10 ms, but there is no reproducible regression in the measured proxy.

The current branch carries about 2.82 MiB additional median RSS and 2.55 MiB additional median PSS at the 1k process workload. The extra memory is reported rather than hidden; this measurement does not decompose it precisely into renderer, heap, font, or fixture allocations. An exploratory `--opt z --lto full` binary saved only about 0.54 MiB median RSS in five paired samples and was not kept because there was no evidence that size-optimized code preserved the 50k/100k interaction envelope; the proven `-O3` build remains the release configuration. Raw note: [`../evidence/2026-12-30-polish/perf/OPTZ_DECISION.txt`](../evidence/2026-12-30-polish/perf/OPTZ_DECISION.txt).

## Historical thirty-minute 1k soak through `7d2efe6`

Collection is reproducible with `scripts/soak_process.sh`; summary statistics are reproducible with `scripts/analyze_soak.py`.

The final exact-binary soak ran for 1801 seconds (61 samples at 30-second intervals) with the release binary whose SHA256 is listed above. After the one-minute renderer/font/fixture warm-up, RSS stayed exactly `162948 KiB` at every sample, threads stayed exactly `36`, and idle CPU after warm-up was mean `0.265%`, median `0.267%`, range `0.167–0.433%` of one CPU. There was no measured memory or thread growth. Raw evidence: [`../evidence/2026-12-30-responsive/perf/soak-final-30min.csv`](../evidence/2026-12-30-responsive/perf/soak-final-30min.csv) and [`../evidence/2026-12-30-responsive/perf/soak-final-30min-analysis.txt`](../evidence/2026-12-30-responsive/perf/soak-final-30min-analysis.txt).

## Input-to-paint latency

The VNC environment shows visible input/repaint lag, sometimes around 1–2 seconds and occasionally longer in isolated computer-use round trips. The current instrumentation cannot honestly separate input delivery, application handling, layout/encode, GPU present, and VNC transport. No precise click-to-paint p50/p95 is claimed. Automated reducer/model work is fast enough that it is unlikely to explain multi-second lag, but that remains an inference rather than a measured decomposition. Exact interaction-latency comparison therefore remains **BLOCKED** pending upstream/frame-present instrumentation.

## Known performance limitations

- no precise first-presented-frame instrumentation
- no input-to-paint decomposition or exact interaction-latency p50/p95
- no exact public render-node/allocation counters exposed by Blood 0.0.26 to application code
- no real macOS or Windows runtime numbers
- no real provider/network numbers
- VNC/software-display latency is not evidence of native hardware performance

## Reproducing the measurements

```sh
# automated correctness
BLOOD_CC=/usr/bin/clang-19 blood check
BLOOD_CC=/usr/bin/clang-19 blood lint
BLOOD_CC=/usr/bin/clang-19 blood test

# model/projection benchmarks
BLOOD_CC=/usr/bin/clang-19 blood bench --samples 20

# release binary used for process measurements
BLOOD_CC=/usr/bin/clang-19 blood build --release --opt 3 --lto thin -o bloodmail-release

# alternating baseline/current process measurements
./scripts/measure_performance.sh /tmp/bloodmail-baseline-release /tmp/bloodmail-current-release 20

# thirty-minute passive RSS/thread/CPU soak
./scripts/soak_process.sh /tmp/bloodmail-current-release 30
```

Fixture size, sync state, theme, high contrast, text zoom, and density can be changed from Settings inside the deterministic demo.
