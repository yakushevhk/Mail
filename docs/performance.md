# Performance and validation

This page records measured evidence for the current deterministic native demo. It intentionally separates local model performance, native-process behavior, remote-display latency, and validation coverage. Numbers are not extrapolated beyond the machine and configuration described here.

## Environment

| Property | Value |
|---|---|
| Validation OS | Linux x86_64 |
| Display environment | VNC, physically 2560×1920; computer-tool capture scaled to 1024×768 |
| Blood | 0.0.26 |
| Build optimization | Blood `-O3` benchmark path; normal native build for process measurements |
| Data | deterministic synthetic fixtures only |
| Baseline commit | `d4ad08d3ee09775fe67c4a8d7b578fdd72a6e82e` |
| Redesigned validation commit | `21d1ca71f95c9996dccd6e27c70edc0477bf82e7` plus the compact notice-width correction |

macOS and Windows runtime validation were blocked because no real macOS or Windows machine was available. Cross-compilation was not treated as execution evidence.

## Automated validation

Current local validation:

```text
blood check  — pass
blood test   — 56/56 pass
blood lint   — 0 findings
blood bench  — 7 benchmark entry points
blood build  — pass
```

Native Linux validation:

- first matrix: 128 actual interaction checks — 116 clean passes, 6 passes with notes, 5 failures, 1 blocked
- focused post-fix regression: recipient chips, modal centering, modal Escape, account-scoped counts, editor Home/End, draft recovery, compact flow, themes, search, and pagination passed
- the remaining full-width-notice defect was corrected after that pass; the corrected compact form was rechecked in a live smoke capture (`assets/linux-notice-toast.png`)

Cyrillic/Unicode committed-text input remains **not proven** in the live native window because both injection methods available in the VNC environment failed before reliably reaching the app. Unicode editing logic is covered by deterministic tests, but that is not a substitute for live IME validation.

## Model/projection benchmarks

Command:

```sh
BLOOD_CC=/usr/bin/clang-19 blood bench --samples 7
```

Median results on the validation VM:

| Benchmark | Median | p95 | Peak RSS |
|---|---:|---:|---:|
| Build 1k fixture | 184.326 µs | 224.258 µs | 2.2 MiB |
| Build 10k fixture | 1.392 ms | 1.452 ms | 6.5 MiB |
| Visible projection, 1k | 81.067 µs | 99.837 µs | 3.1 MiB |
| Visible projection, 10k | 1.056 ms | 1.085 ms | 14.3 MiB |
| Search projection, 10k | 2.664 ms | 2.726 ms | 15.9 MiB |
| Page slice, 10k | 10.293 µs | 13.420 µs | 14.3 MiB |
| Thread-row memo stamp | 37.98 ns | 38.44 ns | 3.1 MiB |

Before the projection optimization, the same 10k paths measured approximately 133.5 ms unsearched and 130.0 ms searched in a 5-sample run. The redesign therefore reduced those local projection paths by roughly two orders of magnitude on this machine. These are model/projection measurements, not full render-time measurements.

## Native process measurements

Window-visible timing is a proxy measured by launching the process and polling `xdotool` until a new BloodMail window appeared. It is not a precise first-presented-frame metric.

Three alternating warm runs per build:

| Build | Window-visible median | RSS after ~1 s | Threads |
|---|---:|---:|---:|
| Baseline `d4ad08d` | 27 ms | ~154 MiB | 36 |
| Redesigned build | 26 ms | ~160 MiB | 36 |

A separate idle measurement sampled cumulative CPU after three warm seconds and again five seconds later:

| Build | CPU over 5 idle seconds | Average CPU | RSS start/end |
|---|---:|---:|---|
| Baseline | 0.020 s | 0.40% | 154176 / 154176 KiB |
| Redesigned | 0.030 s | 0.60% | 159824 / 159824 KiB |

The redesigned process carries roughly 5.7 MiB additional RSS in this environment. Static-screen CPU was low but nonzero. Because wgpu/Vulkan/VNC and the upstream UI host dominate the process footprint, these numbers should not be interpreted as application-model memory use.

## Input-to-paint latency

The VNC environment shows visible input/repaint lag, commonly around 1–2 seconds for some interactions. The current instrumentation cannot honestly separate:

1. input delivery to the Blood window
2. application message handling
3. layout and encode work
4. GPU/present completion
5. VNC remote display transport

No precise click-to-paint p50/p95 is claimed. A reproducible measurement requires either upstream frame-present instrumentation or a platform-level tracing hook. Automated model/reducer work is fast enough that it is unlikely to explain multi-second lag, but that remains an inference, not a measured decomposition.

## Scrolling and large fixtures

The implementation renders at most 100 rows per page. Thread rows are memoized with state-covering stamps. Pagination at 1k and 10k was exercised in the native Linux window:

- 1k fixture rendered page 1 of 10
- 10k fixture rendered 91 inbox pages without crashing in the first matrix

This is not continuous virtualized scrolling. Scroll jank therefore cannot be honestly claimed as solved. The current mitigation is bounded page rendering plus memoization.

## Soak test

A ten-minute passive sampling pass of the running native demo recorded 21 samples at 30-second intervals. RSS stayed exactly at `175000 KiB` and thread count stayed at `36` throughout. Early CPU samples included residual interaction work; after the 120-second sample, cumulative process CPU increased by `1.50 s` over the final `480 s`, an average of about `0.31%` of one CPU. No memory or thread growth was observed in this pass.

## Known performance limitations

- no precise first-presented-frame instrumentation
- no input-to-paint decomposition
- no continuous virtual list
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
BLOOD_CC=/usr/bin/clang-19 blood bench --samples 7

# native demo
BLOOD_CC=/usr/bin/clang-19 blood build -o bloodmail
./bloodmail
```

Fixture size, sync state, theme, and density can be changed from Settings inside the deterministic demo.
