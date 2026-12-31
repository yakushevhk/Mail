# Linux validation — December 31 transport readiness, performance, and native evidence

**Exact application commit:** `27d446a7eaf9f5f4c2400087321125701b0fe2f7`  
**Exact tested binary SHA-256:** `3d5efed7173d44ad6c86e219e807f034de409aedcd617061f9b186d4464f2c15`  
**Environment:** Linux X11/VNC session VM, Blood `0.0.26`, Clang 19, synthetic deterministic fixtures only.

This milestone did not connect Gmail, IMAP, SMTP, OAuth, or any external endpoint. No real account, credential, key, certificate, user mail, production setting, paid runner, external transfer, merge, or deployment was used.

## Verdict summary

| Area | Verdict | Exact result |
|---|---|---|
| Synthetic transport readiness | **PASS** | deterministic lifecycle, retry deadlines, cancellation, malformed protocol parsing, fake credential custody/redaction, idempotency/restart/offline-online transitions covered by tests |
| Production Gmail/IMAP/OAuth transport | **BLOCKED** | Blood TLS/crypto surface is documented in the offline catalog, but reviewed mail-grade certificate/hostname/platform-root/deadline/cancellation evidence is not available; see [`transport-readiness-dec31.md`](transport-readiness-dec31.md) |
| Automated correctness | **PASS** | `blood check` pass, `blood lint` 0 findings, `blood test` 176/176, `blood bench` 17/17 locally and in exact application CI |
| Query/search performance | **PASS** | focused local 100k broad median 2.472 ms; exact p95 2.902 ms; exact hosted CI p95 2.262 ms |
| Idle CPU | **PASS** | paired post-warm probe median 0.000% for the final build; final 30-minute result is reported below |
| Startup proxy | **FAIL** | strict `<=29 ms` target not met: final medians 34 ms at 1k, 46 ms at 50k, 71 ms at 100k in paired n=15 measurement |
| 1k RSS target | **FAIL** | final paired median 165972 KiB vs strict ceiling 164668 KiB |
| 50k/100k RSS targets | **PARTIAL** | 50k FAIL by 200 KiB (181104 vs <=180904); 100k PASS by 24 KiB (192724 vs <=192748); idle RSS exactly flat |
| Native physical matrix | **PASS with honest BLOCKED rows** | 104 PASS / 0 FAIL / 3 BLOCKED across 107 rows; no blocked row is counted as PASS |
| Real external network proof | **PASS for absence of endpoint attempts in this fixture run** | exact final `strace`: zero IPv4/IPv6 endpoint connection attempts; only local Unix/X11/name-service socket attempts observed |

## Phase A — offline transport readiness

Implemented in application commits through `27d446a`:

- deterministic transport retry policy with cancellation, maximum attempts, end-to-end deadline accounting, and no retry scheduled merely because it would become runnable after the deadline;
- loopback transport status now carries deterministic backoff elapsed time and failure state;
- fake credential store interface with generation, revocation, refresh/expiry metadata, and diagnostics that omit even fake token material;
- bounded IMAP-shaped, SMTP-shaped, and HTTP-shaped protocol-line parsers with malformed-input reasons and control-byte rejection;
- protocol parser/retry/credential behavior wired into the existing synthetic loopback transport rather than left as dead test helpers;
- repeated offline SMTP retries reach the deterministic deadline without consuming a completed operation id;
- deterministic embedded MIME fixture removed the prior cwd-dependent import ambiguity; `BLOODMAIL_MIME_FIXTURE` remains only an explicit local validation override.

Security boundary and exact production admission requirements are documented in [`transport-readiness-dec31.md`](transport-readiness-dec31.md) and [`tls-boundary-audit.md`](tls-boundary-audit.md). Real transport remains disabled because the upstream evidence is insufficient, not because a package name is merely absent from the catalog.

## Phase B — performance evidence

### Search/query targets

Focused quiet local benchmark: n=80, warmup 1000 ms, exact final source. Raw output: [`../evidence/2026-12-31-transport-readiness/perf/blood-bench-focused-final-27d446a.txt`](../evidence/2026-12-31-transport-readiness/perf/blood-bench-focused-final-27d446a.txt).

| Workload | Target | Result | Verdict |
|---|---:|---:|---|
| 100k exact typed update | local p95 <= 3.169 ms or reproducible jitter | 2.740897 ms median / 2.902474 ms p95 | PASS |
| 100k broad typed prefix | local median <= 3.732 ms | 2.471697 ms median / 2.696937 ms p95 | PASS |
| hosted exact typed update | p95 <= 5 ms | CI median 2.238376 ms / p95 2.262229 ms | PASS |
| hosted broad typed prefix | p95 <= 5 ms | CI median 2.259680 ms / p95 2.266234 ms | PASS |
| hosted virtual exact search | p95 <= 5 ms | CI median 2.241977 ms / p95 2.265707 ms | PASS |

The full local non-focused benchmark had noisy p95 outliers, so the focused quiet n=80 result is used only after verifying the same direction in exact hosted CI; neither result replaces the raw full benchmark. Raw outputs are in [`../evidence/2026-12-31-transport-readiness/perf/`](../evidence/2026-12-31-transport-readiness/perf/).

### Allocation/profile evidence

Blood allocation profiling for the 100k typed-search reproduction improved from **2.8K allocations / 391.9 MiB / 41 buffer copies** to **1.2K allocations / 236.0 MiB / 0 buffer copies** after the visible-list rebuild optimization. Remaining hot allocation sites include scaled fixture generation, visible projection, `ui.VList.from`, Fenwick vectors, flattening, and row height/head vectors. Static hottest functions are UI layout/routing functions (`ui.engine.grow_w`, `ui.engine.commit`, `ui.engine.fit_w`), so the remaining cost is shared between application data projection and the software UI/render pipeline rather than attributable solely to one side.

Linux `perf` CPU sampling is blocked by `kernel.perf_event_paranoid=4` and missing `CAP_PERFMON`; no sudo or host security setting was changed. Evidence: [`../evidence/2026-12-31-transport-readiness/perf/linux-perf-blocker.txt`](../evidence/2026-12-31-transport-readiness/perf/linux-perf-blocker.txt).

### Paired n=15 process measurements

Baseline is exact prior application `6e43d0c39f164dc4bf4693e04a9fc9c91278d091`, binary SHA256 `597b968d848aa89e62f3bfda3a2f62b121e8332c851affd2ee5cbbd5cd203fa3`. Current is exact final `27d446a`. Fifteen alternating paired runs per fixture used the same host, display, config/state isolation, and measurement script. Window-visible startup is a proxy, not frame-present timing.

| Fixture | Build | Startup median/mean | RSS median | PSS median | Threads | Idle CPU median |
|---:|---|---:|---:|---:|---:|---:|
| 1k | baseline | 33 ms / 33.133 ms | 165768 KiB | 106887 KiB | 36 | 0.333% |
| 1k | final | 34 ms / 36.533 ms | 165972 KiB | 106973 KiB | 36 | 0.000% |
| 50k | baseline | 66 ms / 65.400 ms | 176776 KiB | 117768 KiB | 36 | 0.333% |
| 50k | final | 46 ms / 49.467 ms | 176452 KiB | 117690 KiB | 36 | 0.000% |
| 100k | baseline | 71 ms / 73.333 ms | 188044 KiB | 129001 KiB | 36 | 0.667% |
| 100k | final | 71 ms / 73.467 ms | 187792 KiB | 128850 KiB | 36 | 0.000% |

Paired deltas:

| Fixture | Startup delta median/mean | RSS delta median/mean | Interpretation |
|---:|---:|---:|---|
| 1k | +4 ms / +3.4 ms | +184 KiB / +166.4 KiB | strict startup and 1k RSS targets fail; no improvement is claimed |
| 50k | −18 ms / −15.933 ms | −232 KiB / −273.867 KiB | fixture pre-cap likely improves startup/RSS, but absolute startup target still fails |
| 100k | −9 ms / +0.133 ms | −232 KiB / −149.333 KiB | noisy; no startup improvement is claimed |

Strict target evaluation is archived in [`../evidence/2026-12-31-transport-readiness/perf/target-evaluation.txt`](../evidence/2026-12-31-transport-readiness/perf/target-evaluation.txt). Raw CSVs are committed beside it.

### Memory ownership approximation

Process-map evidence for the exact final binary shows a large fixed Linux software-rendering/platform floor in this harness: roughly 56.7 MiB LLVM file-backed mappings, 13 MiB Vulkan mappings, 39 MiB other file-backed mappings, plus anonymous heap/runtime/frame memory. At the first warm soak sample the 50k process was 180592 KiB RSS and 100k was 192048 KiB RSS; final active+idle values are reported in the soak section below. This is not an exact ownership decomposition because Blood 0.0.26 exposes no public render-node/allocation counters. Raw evidence: [`../evidence/2026-12-31-transport-readiness/perf/memory-map-final.txt`](../evidence/2026-12-31-transport-readiness/perf/memory-map-final.txt).

### Thirty-minute active+idle soak

Two concurrent exact-final instances ran for 1800 seconds each, one at 50k and one at 100k, with real X11 key input every four seconds during the first 900 seconds and no input during the final 900 seconds. Raw CSV/analysis/logs: [`../evidence/2026-12-31-transport-readiness/perf/soak-active-idle-final.csv`](../evidence/2026-12-31-transport-readiness/perf/soak-active-idle-final.csv), [`../evidence/2026-12-31-transport-readiness/perf/soak-active-idle-final-analysis.txt`](../evidence/2026-12-31-transport-readiness/perf/soak-active-idle-final-analysis.txt), [`../evidence/2026-12-31-transport-readiness/perf/soak-active-idle-final-steady-idle.txt`](../evidence/2026-12-31-transport-readiness/perf/soak-active-idle-final-steady-idle.txt).

| Fixture | First warm RSS | Active-input RSS increase | Final/idle RSS | Threads | Fully idle CPU | Verdict |
|---:|---:|---:|---:|---:|---:|---|
| 50k | 180592 KiB | +512 KiB | exactly 181104 KiB, idle span 0 KiB | exactly 36 | mean 0.054%, median 0.000%, max 1.533% | **FAIL** vs <=180904 KiB by 200 KiB |
| 100k | 192048 KiB | +676 KiB | exactly 192724 KiB, idle span 0 KiB | exactly 36 | mean 0.119%, median 0.000%, max 1.933% | **PASS** vs <=192748 KiB by 24 KiB |

The raw analyzer's `idle_post60s` mean includes the active-to-idle boundary interval and is therefore higher; the fully-idle figures above use only intervals whose endpoints are both in the idle phase. Active input produces a bounded RSS step (512/676 KiB) and then idle RSS is exactly flat; the exact application-vs-renderer cause cannot be decomposed with Blood 0.0.26 public counters. The linear slope over all warm samples is positive because it spans the active-input step, not because idle memory continues growing.

## Phase C — exact native physical evidence

The exact final binary was physically driven through real X11 windows at widths 320/390/768/1280/1440 in dark/light and through workflow interactions using isolated synthetic state. Evidence root: [`../evidence/2026-12-31-transport-readiness/native/`](../evidence/2026-12-31-transport-readiness/native/).

Matrix result: **104 PASS / 0 FAIL / 3 BLOCKED across 107 rows**. The blocked rows are:

- true OS theme query: unsupported by Blood 0.0.26, documented Dark fallback;
- external AT-SPI/accessibility-tree inspection: unavailable in this X11/VNC harness;
- exact input-to-present timing decomposition: no correlated input/frame-present timestamps.

No blocked row is counted as PASS. The folder-scope and refresh-cancel evidence was recaptured after coordinate review; the final captures show correct Starred/Sent/Drafts/Archive/Trash scopes and `Fixture sync cancelled before applying a page`.

The before/after static pairs are intentionally visually identical because this was not another cosmetic redesign round. They still prove exact binary-to-binary visual parity at 320/390/768/1280/1440 in dark/light after transport/performance changes.

## Network/end-point evidence

The exact final validation binary was launched under `strace` with the deterministic fixture. The raw trace has zero `AF_INET`/`AF_INET6` occurrences and zero non-Unix `connect()` calls. Observed connects were local Unix X11 sockets plus unsuccessful local `nscd` socket attempts. This is evidence for the tested fixture run, not a kernel sandbox proof. Raw trace: [`../evidence/2026-12-31-transport-readiness/native/evidence/strace-final-27d446a.txt`](../evidence/2026-12-31-transport-readiness/native/evidence/strace-final-27d446a.txt).

## Automated gates and CI

Local exact final gates:

- `blood check`: pass
- `blood lint`: 0 findings
- `blood test`: 176/176
- `blood bench`: 17/17 entry points
- release build: pass

Exact application CI: [run 52935573535](https://github.com/yakushevhk/Mail/actions/runs/52935573535), commit `27d446a7eaf9f5f4c2400087321125701b0fe2f7`, success. Artifact raw files are archived in [`../evidence/2026-12-31-transport-readiness/perf/ci-52935573535/`](../evidence/2026-12-31-transport-readiness/perf/ci-52935573535/).

## Honest limitations

- startup target missed; do not read the large-fixture paired deltas as meeting the absolute <=29 ms requirement;
- 1k RSS ceiling missed by 1304 KiB in median;
- exact input-to-present and first-frame presentation remain unmeasured;
- Linux `perf` CPU sampling blocked by host kernel capability;
- macOS/Windows runtime validation remains blocked without real authorized machines;
- live platform IME/Cyrillic committed input remains blocked in this Linux VNC harness;
- OS theme query is unsupported in Blood 0.0.26;
- symlink/file-type metadata inspection for export targets is unsupported in Blood 0.0.26;
- synthetic loopback readiness is not provider interoperability proof;
- real Gmail/IMAP/SMTP/OAuth/network/send remain disabled pending the exact upstream evidence in [`transport-readiness-dec31.md`](transport-readiness-dec31.md).
