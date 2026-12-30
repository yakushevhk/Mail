# Responsive offline validation — Linux, 2026-12-30

This is the current point-in-time validation report for the responsive offline-workflow and fixture-transport milestone. It supersedes the responsive portions of earlier December 30 reports; earlier documents remain useful history for MIME, corruption recovery, undo, and large-corpus virtualization evidence.

## Exact revisions and binaries

| Item | Value |
|---|---|
| Pull request | [#1](https://github.com/yakushevhk/Mail/pull/1) |
| Branch | `devin/20261229-virtualization-offline-core` |
| Final application-code commit | `7d2efe64c2ad63b9b29e88157c55a7cfc76c6a40` |
| Final release binary SHA256 | `7c78473935c9256f4b3a15094cb536cf92dce978cf71e5c3c68b746b15b6bbec` |
| Baseline process commit | `a6a283bea48be6b8a947b79ef54ae2bbae406e92` |
| Baseline release SHA256 | `528055eb184699a8884a154cb36b04ce4741bfe3ded395d480264609aaf4ee33` |

The main 43-row responsive matrix was captured at `438ca69ccdb734d3fddf138f74e03ab6aff57360`; the narrow-titlebar delta was then captured in a focused 14-row matrix at `de5a4a85a007712fce3d5dd620834ac1a78d8a9b`; the final typed-search delta was captured in a focused 13-row matrix at the exact final application-code commit above. This staged evidence is intentional and transparent: visual responsive behavior was frozen before the final search-only optimization, and the final matrix revalidated search at 100k plus narrow/wide search behavior.

## Safety scope

All windows used deterministic synthetic fixture data. No real mailbox, account login, OAuth token, credential, personal message, external HTML asset, network mail operation, or real send was used. The tested IMAP/SMTP behavior is a local fixture contract, not network interoperability.

## Gates

Current local gate at the final application-code commit:

```text
blood check  — pass
blood lint   — 0 findings
blood test   — 129/129 pass
blood bench  — benchmark entry points pass, including typed-search update workloads
blood build  — release build pass
```

Raw final native gate evidence is committed in [`../evidence/2026-12-30-responsive/native/`](../evidence/2026-12-30-responsive/). Hosted free Linux CI for exact `7d2efe64c2ad63b9b29e88157c55a7cfc76c6a40` completed successfully in [run 52746282564](https://github.com/yakushevhk/Mail/actions/runs/52746282564): check, lint, 129/129 tests, benchmark entry points, and release build in one free `ubuntu-24.04` job. Earlier same-branch CI runs `52739218021` (`778a2e1`), `52739521836` (`438ca69`), and `52743684360` (`de5a4a8`) completed successfully. CI uses the free GitHub-hosted Ubuntu runner only; exact JSON evidence is [`../evidence/2026-12-30-responsive/ci-final-52746282564.json`](../evidence/2026-12-30-responsive/ci-final-52746282564.json).

## Native interaction matrices

| Matrix | Commit | Result | Evidence |
|---|---|---:|---|
| Responsive core matrix | `438ca69` | 43 PASS / 0 FAIL / 0 BLOCKED / 0 UNSUPPORTED | [`../evidence/2026-12-30-responsive/native/NEXT_NATIVE_MATRIX.md`](../evidence/2026-12-30-responsive/native/NEXT_NATIVE_MATRIX.md) |
| Narrow-titlebar addendum | `de5a4a8` | 14 PASS / 0 FAIL / 0 BLOCKED | [`../evidence/2026-12-30-responsive/native/focused-de5a4a8/FOCUSED_DE5A4A8_MATRIX.md`](../evidence/2026-12-30-responsive/native/focused-de5a4a8/FOCUSED_DE5A4A8_MATRIX.md) |
| Final typed-search addendum | `7d2efe6` | 13 PASS / 0 FAIL / 0 BLOCKED | [`../evidence/2026-12-30-responsive/native/focused-7d2efe6/FOCUSED_7D2EFE6_MATRIX.md`](../evidence/2026-12-30-responsive/native/focused-7d2efe6/FOCUSED_7D2EFE6_MATRIX.md) |

Exact X11 geometry was achieved at `1280x1100`, `768x1100`, and `320x1100`. Geometry files are committed beside each matrix. Committed screenshots are cropped/enlarged readability derivatives of real native captures; processing is disclosed in [`../evidence/2026-12-30-responsive/native/SCREENSHOT_PROCESSING.txt`](../evidence/2026-12-30-responsive/native/SCREENSHOT_PROCESSING.txt).

Key native evidence:

| 1280 three-pane | 768 compact | 320 icon rail/list |
|---|---|---|
| ![1280 three-pane](../evidence/2026-12-30-responsive/native/focused-de5a4a8/shots/1280_001_wide_chrome_regression_crop2x.png) | ![768 compact](../evidence/2026-12-30-responsive/native/shots/768_002_sidebar_list_adapted_crop2x.png) | ![320 list](../evidence/2026-12-30-responsive/native/focused-de5a4a8/shots/320_001_two_row_chrome_crop4x.png) |

| 320 reader | 320 composer | 100k exact search |
|---|---|---|
| ![320 reader](../evidence/2026-12-30-responsive/native/shots/320_002_reader_open_two_row_actions_crop4x.png) | ![320 composer](../evidence/2026-12-30-responsive/native/focused-de5a4a8/shots/320_004_composer_no_overlap_crop4x.png) | ![100k exact search](../evidence/2026-12-30-responsive/native/focused-7d2efe6/shots/1280_007_specific_exact_settled_crop2x.png) |

## Responsive behavior validated

- 1280 three-panel hierarchy, readable sender/subject/snippet columns, search, empty state, keyboard navigation, multiselect, explicit clear, bulk archive, visible undo, reader actions, real More menu, compose autofocus, reply body focus, draft autosave/recovery evidence, settings, light theme, and dark theme.
- 768 compact sidebar+list adaptation, full reader/back navigation, reader toolbar, composer fit, settings fit, search empty/clear, and failure-state Reconnect without fake completion.
- 320 automatic icon rail without text spill, usable narrow rows, two-row full-width search chrome, two-row reader actions, wrapped subject/sender, stacked timestamp, non-overflowing composer and settings, split bulk actions, compact compose glyph, offline/authentication Reconnect banners, and Back navigation.
- final 100k typed-search behavior: broad `scaled` query, exact `Scaled conversation 98765` query, empty state, clear restoration, continuous post-clear scrolling, and 320/1280 search chrome regression.

The testing agent observed that very fast typing at 100k can transiently show partial query text while input/search work catches up; the settled state preserves the full query and exact result. This is disclosed rather than hidden. Precise input-to-present latency remains blocked as described below.

## Fixture transport contract coverage

New deterministic contract and application-level tests cover:

- UIDVALIDITY initial sync, incremental resume, generation-change resync, wrong-account checkpoint rejection, and zero server generation rejection
- exact cursor coverage across page boundaries without missing sequences
- duplicate message-id suppression after replay/reconnect
- equal-sequence divergent mutation classification as `ConflictRequiresResync` instead of silent merging
- application refresh checkpoint advancement from cursor 50 to 100 without false duplicate suppression
- application cache/ledger invalidation before generation-change resync
- existing offline backoff, reconnect cursor preservation, SMTP completion-ledger retry/idempotency, duplicate/out-of-order fixture event handling, and reversible tombstones

These are fixture contracts only. They do not claim real IMAP/SMTP server compatibility.

## Performance evidence

Detailed methodology and historical context are in [`performance.md`](performance.md). Current final evidence summary:

### 100k typed-search update target

The exact measured regression was in the application update path, not render/present latency. Before the fix, each typed update scanned/projected the full corpus twice. Exact paired benchmark-only evidence:

| Workload | Before median/p95 | Final median/p95 | Result |
|---|---:|---:|---|
| exact query `Scaled conversation 99999` at 100k | 73.590 ms / 103.240 ms | 25.539 ms / 27.415 ms | 65.3% median improvement; p95 below 100 ms |
| broad prefix `Scaled` at 100k | 86.076 ms / 101.701 ms | 25.711 ms / 34.488 ms | 70.1% median improvement; p95 below 100 ms |

Raw output: [`../evidence/2026-12-30-responsive/typed-search-before.txt`](../evidence/2026-12-30-responsive/typed-search-before.txt), [`../evidence/2026-12-30-responsive/typed-search-after.txt`](../evidence/2026-12-30-responsive/typed-search-after.txt). Hosted CI cross-check on exact final commit measured 26.180/26.370 ms and 22.820/24.714 ms median/p95 respectively.

### Paired native-process measurement, n=20

Exact baseline/current alternating runs used the same 1k deterministic fixture, host, display, and measurement script. Raw CSV and analysis are committed in [`../evidence/2026-12-30-responsive/perf/`](../evidence/2026-12-30-responsive/perf/).

| Build | Window-visible median/mean | RSS median | PSS median | Threads | Idle CPU median |
|---|---:|---:|---:|---:|---:|
| Baseline `a6a283b` | 27.5 / 29.95 ms | 160152 KiB | 103778.5 KiB | 36 | 0.333% |
| Final `7d2efe6` | 26.5 / 28.35 ms | 163036 KiB | 106386 KiB | 36 | 0.333% |

Paired deltas: median `-0.5 ms`, mean `-1.60 ms`, range `-25..+13 ms`, 8 positive and 10 negative pairs. This supersedes the earlier noisy `35.5→43.5 ms` startup observation and satisfies the requested direction toward `<=35.5 ms` in the measured proxy. The method still has a roughly 10 ms polling quantum and is not a precise first-presented-frame measurement. The final branch retains about 2.82 MiB higher median RSS and 2.55 MiB higher median PSS; that cost is disclosed rather than hidden.

### Thirty-minute passive soak

The exact final binary ran for 1801 seconds (61 samples). After warm-up, RSS stayed exactly `162948 KiB`, threads stayed exactly `36`, and idle CPU was mean `0.265%`, median `0.267%`, range `0.167–0.433%` of one CPU. There was no measured memory or thread growth. Raw CSV and analysis are committed in [`../evidence/2026-12-30-responsive/perf/`](../evidence/2026-12-30-responsive/perf/).


## Honest BLOCKED / unsupported items

- exact input-to-present/click-to-paint p50/p95 decomposition: **BLOCKED** because this VNC/computer-use environment has no correlated host-input and frame-present timestamps
- live IME composition on a real platform input method: **BLOCKED** in this Linux VNC environment; deterministic model/preedit tests exist, but live IME is not claimed
- macOS runtime: **BLOCKED** because no macOS machine is available
- Windows runtime: **BLOCKED** because no Windows machine is available
- exact public render-node/allocation counters: **UNSUPPORTED** by Blood 0.0.26 application-facing diagnostics
- system theme query: **UNSUPPORTED** by Blood 0.0.26; System mode honestly falls back to Dark
- real Gmail/IMAP/OAuth/network/send validation: intentionally disabled pending audited upstream TLS/cryptography and a separate approved provider implementation

## Repository evidence map

- responsive matrix, geometry, screenshots, local gate, CI metadata: [`../evidence/2026-12-30-responsive/native/`](../evidence/2026-12-30-responsive/native/)
- narrow-titlebar final evidence: [`../evidence/2026-12-30-responsive/native/focused-de5a4a8/`](../evidence/2026-12-30-responsive/native/focused-de5a4a8/)
- final typed-search evidence: [`../evidence/2026-12-30-responsive/native/focused-7d2efe6/`](../evidence/2026-12-30-responsive/native/focused-7d2efe6/)
- typed-search before/after benchmark raw output: `typed-search-before.txt`, `typed-search-after.txt` in [`../evidence/2026-12-30-responsive/`](../evidence/2026-12-30-responsive/)
- paired process CSV/analysis and soak CSV/analysis: [`../evidence/2026-12-30-responsive/perf/`](../evidence/2026-12-30-responsive/perf/)
- final secret-pattern scan: [`../evidence/2026-12-30-responsive/secret-scan-final.txt`](../evidence/2026-12-30-responsive/secret-scan-final.txt) (zero matches)
