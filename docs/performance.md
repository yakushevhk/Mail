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
| Current application-code commit | `7d2efe64c2ad63b9b29e88157c55a7cfc76c6a40` |
| Current release SHA256 | `7c78473935c9256f4b3a15094cb536cf92dce978cf71e5c3c68b746b15b6bbec` |
| Interactive validation binary SHA256 | `7c78473935c9256f4b3a15094cb536cf92dce978cf71e5c3c68b746b15b6bbec` |

macOS and Windows runtime validation remain blocked because no real macOS or Windows machine is available in this session. Cross-compilation is not treated as execution evidence.

## Automated and hosted gates

Current local validation:

```text
blood check  — pass
blood lint   — 0 findings
blood test   — 129/129 pass
blood bench  — 16 benchmark entry points pass
blood build  — pass
```

Hosted Linux regression CI is executable on the free GitHub-hosted `ubuntu-24.04` runner and has repeatedly run `check`, `test`, benchmarks, and release build on same-branch commits. Exact final-run links are recorded in the pull request and responsive validation report; no paid runner is used.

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

## Paired native-process measurements

Window-visible timing is a proxy measured by launching the process and polling `xdotool` until a new BloodMail window appeared. It is not a precise first-presented-frame metric. The comparison uses exact baseline `a6a283bea48be6b8a947b79ef54ae2bbae406e92` and the current branch release, **20 alternating paired runs each**, same 1k deterministic fixture, host, display, and measurement script. Collection is reproducible with `scripts/measure_performance.sh`; summary statistics are reproducible with `scripts/analyze_paired_performance.py`. Raw CSV: [`../evidence/2026-12-30-responsive/perf/paired-final-n20.csv`](../evidence/2026-12-30-responsive/perf/paired-final-n20.csv).

| Build | Window-visible median | Window-visible mean | RSS median | PSS median | Threads | Idle CPU median |
|---|---:|---:|---:|---:|---:|---:|
| Baseline `a6a283b` | 27.5 ms | 29.95 ms | 160152 KiB | 103778.5 KiB | 36 | 0.333% |
| Current `7d2efe6` | 26.5 ms | 28.35 ms | 163036 KiB | 106386 KiB | 36 | 0.333% |

Paired per-run startup deltas (current minus baseline) have median `-0.5 ms`, mean `-1.60 ms`, range `-25..+13 ms`, with 8 positive and 10 negative pairs. The earlier `35.5→43.5 ms` measurement therefore did not reproduce as a stable regression in the exact final paired run; the measured proxy is within the target envelope and does not support keeping any speculative startup change. This does not prove zero cost, because the polling quantum is roughly 10 ms, but there is no reproducible regression in the measured proxy.

The current branch carries about 2.82 MiB additional median RSS and 2.55 MiB additional median PSS at the 1k process workload. The extra memory is reported rather than hidden; this measurement does not decompose it precisely into renderer, heap, font, or fixture allocations. An exploratory `--opt z --lto full` binary saved only about 0.54 MiB median RSS in five paired samples and was not kept because there was no evidence that size-optimized code preserved the 50k/100k interaction envelope; the proven `-O3` build remains the release configuration. Raw note: [`../evidence/2026-12-30-polish/perf/OPTZ_DECISION.txt`](../evidence/2026-12-30-polish/perf/OPTZ_DECISION.txt).

## Thirty-minute soak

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
