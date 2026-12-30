# Product-polish validation — Linux, 2026-12-30

This is the point-in-time validation report for the December 30 product-grade polish round. It supplements rather than replaces [`validation-responsive-linux.md`](validation-responsive-linux.md), which remains the detailed evidence base for the responsive pane/search matrix and earlier fixture transport contracts.

## Exact revisions and binaries

| Item | Value |
|---|---|
| Pull request | [#1](https://github.com/yakushevhk/Mail/pull/1) |
| Branch | `devin/20261229-virtualization-offline-core` |
| Final application-code commit | `20d4ee84591b11a00eea3deed517f5f213d4ef61` |
| Final release binary SHA256 | `646eaccb59cf23a6fb44411064e9ce7badb226ca5f43d08e5c015de564cfa454` |
| Comparison application-code commit | `7d2efe64c2ad63b9b29e88157c55a7cfc76c6a40` |
| Comparison release SHA256 | `7c78473935c9256f4b3a15094cb536cf92dce978cf71e5c3c68b746b15b6bbec` |

The broad product matrix was captured at `f9b4c57c07ee4a7e87b0d005c671a0afc0245369`. Its only failure, missing PageDown handling, was fixed and retested at `dc1aeffacc5422804e6da6090a5ad7ef1bd22e91`. The empty-account and unified-scope additions were then retested at the exact final application-code commit above. This staged evidence is deliberate: no visual broad-matrix behavior was rewritten after those focused fixes except the final single-line preview correction, which is itself retested in the exact-final smoke.

## Safety scope

All windows and tests used deterministic synthetic fixture data. No real mailbox, account login, OAuth token, credential, personal message, external HTML asset, network mail operation, or real send was used. The tested IMAP/SMTP behavior is a local fixture contract, not network interoperability. The source-level no-network audit is committed at [`../evidence/2026-12-30-product/no-network-audit.txt`](../evidence/2026-12-30-product/no-network-audit.txt).

## Automated and hosted gates

At the exact final application-code commit:

```text
blood check  — pass
blood lint   — 0 findings
blood test   — 136/136 pass
blood bench  — 16 benchmark entry points pass
blood build  — release build pass; binary hash matches the table above
```

Raw local output: [`../evidence/2026-12-30-product/local-gate.log`](../evidence/2026-12-30-product/local-gate.log). Exact free GitHub-hosted Linux CI for `20d4ee84591b11a00eea3deed517f5f213d4ef61` completed successfully in [run 52775923783](https://github.com/yakushevhk/Mail/actions/runs/52775923783). Its log records 136/136 tests, zero lint findings, 16 benchmarks, and a release build. Raw CI JSON/log: [`../evidence/2026-12-30-product/ci-20d4ee8-52775923783.json`](../evidence/2026-12-30-product/ci-20d4ee8-52775923783.json), [`../evidence/2026-12-30-product/ci-20d4ee8-52775923783.log`](../evidence/2026-12-30-product/ci-20d4ee8-52775923783.log).

Hosted CI 100k typed-update cross-checks on the exact commit:

| Benchmark | Median | p95 | Peak RSS |
|---|---:|---:|---:|
| exact typed query update | 25.464 ms | 25.764 ms | 79.6 MiB |
| broad-prefix typed update | 14.816 ms | 15.472 ms | 97.5 MiB |

These are application update-path measurements, not input-to-present latency.

## Native interaction evidence

| Matrix | Commit/binary | Result | Evidence |
|---|---|---:|---|
| Broad product-polish matrix | `f9b4c57` | 46 PASS / 1 FAIL / 2 BLOCKED initially | [`../evidence/2026-12-30-product/native/PRODUCT_NATIVE_MATRIX.md`](../evidence/2026-12-30-product/native/PRODUCT_NATIVE_MATRIX.md) |
| Focused PageUp/PageDown retest | `dc1aeff` | 6 PASS / 0 FAIL | [`../evidence/2026-12-30-product/native/PAGED_KEY_RETEST.md`](../evidence/2026-12-30-product/native/PAGED_KEY_RETEST.md) |
| Empty/unified scope retest | `696d287` | 6 PASS / 0 FAIL | [`../evidence/2026-12-30-product/native/FINAL_SCOPE_RETEST.md`](../evidence/2026-12-30-product/native/FINAL_SCOPE_RETEST.md) |
| Exact-final product smoke | `20d4ee8` | 9 PASS / 0 FAIL | [`../evidence/2026-12-30-product/native/FINAL_20D4EE8_SMOKE.md`](../evidence/2026-12-30-product/native/FINAL_20D4EE8_SMOKE.md) |

The broad matrix's single FAIL was real missing PageDown handling; it is fixed and retested. Its account-empty BLOCKED item is also now implemented and retested. The remaining environmental BLOCKED item is literal logical-1280 capture semantics on a 1024-coordinate/2560px-wide VNC display; converted physical-width evidence and app-breakpoint evidence are documented in the matrix.

Validated direct interactions include dense sender/avatar/subject/preview rows, true-black and light themes, independent unread/selection state, read→unread and unread→read keyboard toggles, star/archive/trash keyboard workflow, undo, reader action labels, search/empty states, composer multiline editing, invalid-send preservation, valid demo send exactly once, attachment preview/confirmation/exact export, offline/failure retry without fabricated success, high contrast/density/zoom, 50k continuous wheel/arrow/search scrolling, PageUp/PageDown, truthful empty-account state, unified account identity, and flattened single-line previews for multiline Sent rows.

Key exact-final captures:

| Dense dark | Dense light |
|---|---|
| ![Dense dark](../evidence/2026-12-30-product/native/final-20d4ee8-shots/001-dense-dark.png) | ![Dense light](../evidence/2026-12-30-product/native/final-20d4ee8-shots/002-dense-light.png) |

| Flattened narrow Sent preview | Unified account scope |
|---|---|
| ![Flattened narrow Sent preview](../evidence/2026-12-30-product/native/final-20d4ee8-shots/005-sent-320-flattened-zoom.png) | ![Unified account scope](../evidence/2026-12-30-product/native/final-20d4ee8-shots/007-unified-card-zoom.png) |

Before/after width comparisons are collected in [`screenshot-atlas.md`](screenshot-atlas.md); raw before/after captures are under [`../evidence/2026-12-30-product/native/`](../evidence/2026-12-30-product/native/).

## MIME, corrupt input, path traversal, and transport recovery

This round added explicit corrupt-structure coverage: header-only/truncated `.eml` input is rejected, nested parts missing a header/body separator are rejected, multipart input that opens but never closes its boundary reports a precise closing-boundary error, and absent-opening-boundary input keeps its distinct boundary error. Existing regression coverage continues to cover strict canonical base64 padding, malformed quoted-printable/base64 transfer encodings, encoded words/Cyrillic, nested multipart depth/part/header/input bounds, HTML-to-plain-text sanitization with no remote fetch path, unsupported attachment types, decoded binary sizes, traversal/control filename normalization, explicit export destinations, transport reconnect/cursor preservation, retry/backoff/cancellation, duplicate/out-of-order idempotency, UIDVALIDITY resync, pagination coverage, and SMTP replay protection.

## Performance evidence

Detailed methodology is in [`performance.md`](performance.md). Raw benchmark output for the exact final source is [`../evidence/2026-12-30-product/perf/bench-final.txt`](../evidence/2026-12-30-product/perf/bench-final.txt).

Local exact-final 100k typed-update medians/p95:

| Workload | Median | p95 |
|---|---:|---:|
| exact typed query update | 24.409 ms | 25.212 ms |
| broad-prefix typed update | 14.355 ms | 17.909 ms |

The broad-prefix p95 is noisy in this run but remains far below the 35 ms requirement; the exact query p95 is 25.212 ms. Hosted exact-commit CI cross-checks are shown above and also remain below 35 ms p95.

### Renderer/RSS bottleneck evidence

The largest controllable application-side cost was duplicate eager storage of full 50k/100k message records beside the resident thread index. Large scaled fixtures now retain the full thread projection for filtering/sorting/virtualization but generate full message records only for opened or locally modified conversations. Undo capture materializes only affected threads before recording state.

Exact-final process maps are in [`../evidence/2026-12-30-product/perf/memory-map-analysis.txt`](../evidence/2026-12-30-product/perf/memory-map-analysis.txt). At warm-up they show a large fixed Linux/VNC software-renderer floor: about 56.7 MiB LLVM file-backed mappings, about 12.7 MiB Vulkan file-backed mappings, and about 37 MiB other file-backed libraries/fonts in each process, independent of fixture scale. The heap rises with the resident thread-index corpus. Public Blood 0.0.26 diagnostics do not provide exact render-node/allocation counters, so no finer ownership split is claimed.

RSS comparison using the same native-process sampling method:

| Fixture | Previous `7d2efe6` | Final `20d4ee8` | Change |
|---|---:|---:|---:|
| 50k | 240712 KiB | 215592 KiB | −25120 KiB (−10.4%) |
| 100k | 322492 KiB | 260928 KiB | −61564 KiB (−19.1%) |

The lazy architecture already met the conditional −15% target at 100k in the exact comparison for the same optimization (`322492→260492 KiB`, about −19.2%). Final exact-binary values are recorded below after the completed 30-minute soaks rather than extrapolated.

### Paired process measurement and exact soaks

Paired process measurement used exact previous `7d2efe6` versus exact final `20d4ee8`, 20 alternating runs each at the 1k fixture. Raw CSV/analysis are committed in [`../evidence/2026-12-30-product/perf/`](../evidence/2026-12-30-product/perf/).

| Build | Window-visible median/mean | RSS median | PSS median | Threads | Idle CPU median |
|---|---:|---:|---:|---:|---:|
| Previous `7d2efe6` | 27.5 / 30.40 ms | 163162 KiB | 82013 KiB | 36 | 0.333% |
| Final `20d4ee8` | 27.0 / 29.05 ms | 162840 KiB | 80370.5 KiB | 36 | 0.333% |

Paired deltas: median `-0.5 ms`, mean `-1.35 ms`, range `-15..+13 ms`, 6 positive and 10 negative pairs. This is still a window-visible proxy with a roughly 10 ms polling quantum, not first-presented-frame proof. Idle CPU and thread count remain within the requested <=0.5% median envelope.

Exact concurrent 50k and 100k 30-minute passive soak results are recorded here after completion rather than extrapolated:

| Fixture | Samples | Duration | RSS after warm-up | Threads | Post-60s idle CPU |
|---|---:|---:|---|---:|---|
| 50k | 61 | 1801 s | exactly 215592 KiB start/end/min/max | exactly 36 | mean 0.234%, median 0.233%, range 0.167–0.433% |
| 100k | 61 | 1801 s | exactly 260928 KiB start/end/min/max | exactly 36 | mean 0.236%, median 0.233%, range 0.167–0.433% |

Both processes show zero RSS and zero thread-count growth across the exact 1801-second soak. Raw CSVs and analyses are committed in [`../evidence/2026-12-30-product/perf/`](../evidence/2026-12-30-product/perf/). Compared with the prior committed exact scale baselines, warm RSS changed from 240712→215592 KiB at 50k (−10.4%) and 322492→260928 KiB at 100k (−19.1%), so the conditional −15% goal is achieved at 100k but not at 50k; 1k RSS is effectively flat at −0.2%.

## Honest BLOCKED / unsupported items

- exact input-to-present/click-to-paint p50/p95 decomposition: **BLOCKED** because this VNC/computer-use environment has no correlated host-input and frame-present timestamps
- live IME composition on a real platform input method: **BLOCKED** in this Linux VNC environment; deterministic model/preedit tests exist, but live IME is not claimed
- macOS runtime: **BLOCKED** because no real authorized macOS machine is available
- Windows runtime: **BLOCKED** because no real authorized Windows machine is available
- exact public render-node/allocation counters: **UNSUPPORTED** by Blood 0.0.26 application-facing diagnostics
- system theme query: **UNSUPPORTED** by Blood 0.0.26; System mode honestly falls back to Dark
- literal logical-1280 screenshot-coordinate capture: **BLOCKED** on the 1024-coordinate-wide VNC display; physical-width and app-breakpoint evidence is supplied instead
- real Gmail/IMAP/OAuth/network/send validation: intentionally disabled pending audited upstream TLS/cryptography and a separate approved provider implementation

## Evidence map

- native matrices, geometry, hashes, and screenshots: [`../evidence/2026-12-30-product/native/`](../evidence/2026-12-30-product/native/)
- benchmark, memory-map, paired-process, and soak evidence: [`../evidence/2026-12-30-product/perf/`](../evidence/2026-12-30-product/perf/)
- no-network source audit: [`../evidence/2026-12-30-product/no-network-audit.txt`](../evidence/2026-12-30-product/no-network-audit.txt)
- secure provider extensibility design: [`providers.md`](providers.md)
- TLS/cryptography audit posture: [`security.md`](security.md)
