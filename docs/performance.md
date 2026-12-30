# Performance and validation evidence

This page records measured evidence for the deterministic native demo. It separates local model performance, native-process behavior, remote-display latency, and validation coverage. Numbers are not extrapolated beyond the machine and configuration described here.

## Environment

| Property | Value |
|---|---|
| Validation OS | Linux x86_64 |
| Display environment | VNC, physically 2560×1920; computer-tool capture scaled to 1024×768 |
| Blood | 0.0.26 |
| Build optimization | Blood `-O3` benchmark path; normal native build for process measurements |
| Data | deterministic synthetic fixtures only |
| Baseline commit | `a6a283bea48be6b8a947b79ef54ae2bbae406e92` |
| Baseline binary SHA256 | `fe24fad224f2bd3c51a7b63594d5d6767cf255984f048222d618d90dae882835` |
| Current application-code commit | `cdf367b07e6ccf37582caddee20fc259b82c49be` on `devin/20261229-virtualization-offline-core` |
| Current binary SHA256 | `0a9ede3367206c267bff32862c84de347238f28913e7008e1ee9a3f549032b3f` |

macOS and Windows runtime validation remain blocked because no real macOS or Windows machine is available in this session. Cross-compilation is not treated as execution evidence.

## Automated gate

Current local validation:

```text
blood check  — pass
blood lint   — 0 findings
blood test   — 105/105 pass
blood bench  — 10 benchmark entry points pass
blood build  — pass
```

Raw outputs are committed in [`../evidence/2026-12-30-linux/`](../evidence/2026-12-30-linux/). GitHub reported zero configured CI checks for PR #1 at measurement time; local gates above are the actual available validation.

## Model/projection benchmarks

Command:

```sh
BLOOD_CC=/usr/bin/clang-19 blood bench --samples 20
```

Median results on the validation VM:

| Benchmark | Median | p95 | Peak RSS |
|---|---:|---:|---:|
| Build 1k fixture | 173.993 µs | 292.380 µs | 2.2 MiB |
| Build 10k fixture | 1.690 ms | 4.076 ms | 6.5 MiB |
| Visible projection, 1k | 80.091 µs | 138.229 µs | 3.1 MiB |
| Visible projection, 10k | 1.480 ms | 3.258 ms | 14.8 MiB |
| Search projection, 10k | 3.120 ms | 8.876 ms | 16.8 MiB |
| Virtual search projection, 50k | 17.351 ms | 34.125 ms | 70.6 MiB |
| Thread-row memo stamp | 49.27 ns | 195.8 ns | 3.1 MiB |
| Virtual entry flattening, 50k | 509.379 µs | 1.479 ms | 71.0 MiB |
| Virtual rebuild, 50k | 7.935 ms | 8.976 ms | 78.1 MiB |
| 100 model-level virtual scroll steps, 50k | 127.650 µs | 250.624 µs | 70.6 MiB |

These are model/projection measurements, not full render-time measurements. Some p95 values include visible shared-VM scheduling outliers; the raw output is committed rather than smoothing or cherry-picking runs. The memo stamp now includes zoom and high-contrast inputs so display-mode changes correctly invalidate cached rows. The offline MIME sanitizer removes complete script/style/form containers before plain-text fallback rendering.

## Paired native-process measurements

Window-visible timing is a proxy measured by launching the process and polling `xdotool` until a new BloodMail window appeared. It is not a precise first-presented-frame metric. The comparison uses the exact requested baseline `a6a283bea48be6b8a947b79ef54ae2bbae406e92` and the current branch build, **20 alternating paired runs each**, same 1k deterministic fixture, host, display, and measurement script (`scripts/measure_performance.sh`). Raw CSV: [`../evidence/2026-12-30-linux/paired-process-n20.csv`](../evidence/2026-12-30-linux/paired-process-n20.csv).

Medians:

| Build | Window-visible median | Window-visible mean | RSS median | PSS median | Threads | Idle CPU median |
|---|---:|---:|---:|---:|---:|---:|
| Baseline `a6a283b` | 35.5 ms | 38.40 ms | 159936 KiB | 103867.5 KiB | 36 | 0.667% |
| Current branch | 43.5 ms | 44.05 ms | 162992 KiB | 106487.5 KiB | 36 | 0.667% |

The current branch carries about 2.98 MiB additional median RSS and 2.56 MiB additional median PSS at the 1k process workload. Paired per-run window-proxy deltas (current minus baseline) have median `+8 ms`, mean `+5.65 ms`, range `-30..+37 ms`, with 14 positive and 6 negative pairs. Because the direction is inconsistent across pairs, the proxy is compositor-independent, and the polling loop has roughly 10 ms quantization, this is evidence of a small possible startup-cost tradeoff rather than a precise regression claim; it is not hidden. CPU sampling is coarse because the process often used less than one kernel clock tick during the three-second idle interval.

## Input-to-paint latency

The VNC environment shows visible input/repaint lag, commonly around 1–2 seconds for some interactions. The current instrumentation cannot honestly separate:

1. input delivery to the Blood window
2. application message handling
3. layout and encode work
4. GPU/present completion
5. VNC remote display transport

No precise click-to-paint p50/p95 is claimed. A reproducible measurement requires either upstream frame-present instrumentation or a platform-level tracing hook. Automated model/reducer work is fast enough that it is unlikely to explain multi-second lag, but that remains an inference, not a measured decomposition. Therefore exact interaction-latency comparison remains **BLOCKED**, while startup/window-visible latency is reported above.

## Continuous scrolling and large fixtures

The thread list uses upstream `ui.VList` continuous virtual scrolling rather than the previous 100-row pagination facade. Regression tests assert exact duplicate/missing coverage at 100/1k/10k/50k fixture scales, a bounded realized window below 90 rows at 50k, continuous scroll offsets, keyboard scroll-to-index behavior, stable thread-id anchors across model updates, and stable anchor preservation across search filtering when the anchor remains in the filtered projection.

Rows now use bounded content-variable heights: long subjects and snippets may occupy two measured lines, with deliberate UTF-8-safe ellipsis beyond that bound. Density and text zoom scale row padding, typography, date headers, and row heights together. High-contrast and zoom state are included in memo stamps.

## Fifteen-minute soak

The final passive soak used `scripts/soak_process.sh ./bloodmail 15` with the 1k deterministic fixture and the final binary SHA256 `0a9ede3367206c267bff32862c84de347238f28913e7008e1ee9a3f549032b3f`. The sampler duration bug that previously made “10 minutes” run 10.5 minutes has been corrected; the final run sampled through exactly 900 seconds. The first sample (`7676 KiB`, one thread) is process startup before window initialization; from the 30-second sample through 900 seconds, RSS stayed exactly `162736 KiB` and thread count stayed exactly `36`. From the 60-second warm sample through 900 seconds, cumulative process CPU increased by `4.14 s` over `840 s`, approximately `0.493%` of one CPU. No post-warm memory or thread growth was observed. Raw samples: [`../evidence/2026-12-30-linux/soak-15min.csv`](../evidence/2026-12-30-linux/soak-15min.csv).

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

# native demo
BLOOD_CC=/usr/bin/clang-19 blood build -o bloodmail
./bloodmail

# alternating baseline/current process measurements, after building the
# baseline in a separate worktree (arguments: baseline binary, current binary, runs)
./scripts/measure_performance.sh /tmp/mail-base-a6/bloodmail ./bloodmail 20

# fifteen-minute passive RSS/thread/CPU soak
./scripts/soak_process.sh ./bloodmail 15

# deterministic accessibility/theme screenshot atlas
./scripts/capture_accessibility_atlas.sh ./bloodmail assets
```

Fixture size, sync state, theme, high contrast, text zoom, and density can be changed from Settings inside the deterministic demo.
