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
blood test   — 86/86 pass
blood lint   — 0 findings
blood bench  — 10 benchmark entry points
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
| Build 1k fixture | 115.429 µs | 119.175 µs | 2.2 MiB |
| Build 10k fixture | 1.277 ms | 1.435 ms | 6.5 MiB |
| Visible projection, 1k | 72.023 µs | 120.076 µs | 3.2 MiB |
| Visible projection, 10k | 933.492 µs | 946.656 µs | 14.6 MiB |
| Search projection, 10k | 2.450 ms | 2.602 ms | 16.8 MiB |
| Virtual search projection, 50k | 13.736 ms | 14.152 ms | 69.6 MiB |
| Thread-row memo stamp | 38.35 ns | 40.82 ns | 3.1 MiB |
| Virtual entry flattening, 50k | 418.445 µs | 434.454 µs | 73.4 MiB |
| Virtual rebuild, 50k | 6.070 ms | 6.162 ms | 76.5 MiB |
| 100 model-level virtual scroll steps, 50k | 97.134 µs | 101.597 µs | 69.6 MiB |

Before the projection optimization, the same 10k paths measured approximately 133.5 ms unsearched and 130.0 ms searched in a 5-sample run. The redesign therefore reduced those local projection paths by roughly two orders of magnitude on this machine. These are model/projection measurements, not full render-time measurements.

## Native process measurements

Window-visible timing is a proxy measured by launching the process and polling `xdotool` until a new BloodMail window appeared. It is not a precise first-presented-frame metric. The current comparison uses the exact requested baseline `a6a283bea48be6b8a947b79ef54ae2bbae406e92` and the virtualization/editing/MIME branch build, five alternating runs each, same 1k deterministic fixture, host, display, and measurement script (`scripts/measure_performance.sh`).

Raw results:

```text
run,binary,first_window_ms,rss_kb,pss_kb,threads,idle_cpu_percent
1,baseline,25,160196,104401,36,0.000
1,current,28,162940,107135,36,0.333
2,baseline,32,160380,104521,36,0.333
2,current,31,162992,107191,36,0.000
3,baseline,28,160448,104610,36,0.000
3,current,29,163096,107133,36,0.000
4,baseline,33,159972,104386,36,0.333
4,current,33,162960,106935,36,0.333
5,baseline,28,159808,104335,36,0.333
5,current,27,162880,107074,36,0.333
```

Medians:

| Build | Window-visible median | RSS median | PSS median | Threads | Idle CPU median |
|---|---:|---:|---:|---:|---:|
| Baseline `a6a283b` | 28 ms | 160196 KiB | 104401 KiB | 36 | 0.333% |
| Current branch | 29 ms | 162960 KiB | 107074 KiB | 36 | 0.333% |

The current branch carries about 2.7 MiB additional RSS and 2.6 MiB additional PSS at the 1k process workload. Median first-window proxy regressed by about 1 ms, within the spread of alternating warm runs. CPU sampling is coarse because the process often used less than one kernel clock tick during the three-second idle interval.

## Input-to-paint latency

The VNC environment shows visible input/repaint lag, commonly around 1–2 seconds for some interactions. The current instrumentation cannot honestly separate:

1. input delivery to the Blood window
2. application message handling
3. layout and encode work
4. GPU/present completion
5. VNC remote display transport

No precise click-to-paint p50/p95 is claimed. A reproducible measurement requires either upstream frame-present instrumentation or a platform-level tracing hook. Automated model/reducer work is fast enough that it is unlikely to explain multi-second lag, but that remains an inference, not a measured decomposition.

## Scrolling and large fixtures

The thread list now uses upstream `ui.VList` continuous virtual scrolling rather than the previous 100-row pagination facade. `50k` regression tests assert that every visible thread appears exactly once in flattened entries, while the realized window remains below 90 rows. Keyboard selection can scroll a selected row into view. Model updates preserve a stable thread-id scroll anchor when that conversation remains in the projection; search/filter rebuilds keep a continuous result list rather than result pages.

Native wheel smoke at 1k changed the visible rows without duplicate or missing rows in the tested region. Rendered row count is bounded by the upstream virtual-list window; automated evidence counts logical realized rows, not GPU draw nodes. Exact render-node and allocation counts inside the native frame encoder are **BLOCKED** because Blood 0.0.26 does not expose a public frame-node/allocation counter to application code. Model-level virtual scroll work is measured above; paint/present latency is not implied.

Row heights are variable by row kind (date header versus thread row) and content is UTF-8-safely ellipsized. Thread rows themselves remain fixed-height within each density mode; arbitrary measured variable-height message rows are not claimed.

## Soak test

A passive 10.5-minute sampling pass of the final native application-code build used the 1k deterministic fixture and `scripts/soak_process.sh`. RSS stayed exactly `163084 KiB` and thread count stayed exactly `36` after window initialization. From the 60-second warm sample through the final sample, cumulative process CPU increased by `1.93 s` over `570 s`, approximately `0.34%` of one CPU. No memory or thread growth was observed.

Raw samples:

```text
sample,elapsed_seconds,rss_kb,threads,cpu_ticks
0,0,7788,1,0
1,30,163084,36,126
2,60,163084,36,136
3,90,163084,36,145
4,120,163084,36,156
5,150,163084,36,164
6,180,163084,36,174
7,210,163084,36,181
8,240,163084,36,189
9,270,163084,36,197
10,300,163084,36,208
11,330,163084,36,216
12,360,163084,36,225
13,390,163084,36,233
14,420,163084,36,243
15,450,163084,36,255
16,480,163084,36,271
17,510,163084,36,288
18,540,163084,36,297
19,570,163084,36,309
20,600,163084,36,319
21,630,163084,36,329
```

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

# alternating baseline/current process measurements, after building the
# baseline in a separate worktree (arguments: baseline binary, current binary, runs)
./scripts/measure_performance.sh /tmp/mail-base-a6/bloodmail ./bloodmail 5

# ten-minute passive RSS/thread/CPU soak
./scripts/soak_process.sh ./bloodmail 10
```

Fixture size, sync state, theme, and density can be changed from Settings inside the deterministic demo.
