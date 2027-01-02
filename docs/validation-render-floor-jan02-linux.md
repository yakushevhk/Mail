# Renderer-floor validation — Linux, 2 January 2027

This report covers the renderer-floor investigation, the large-content-surface fix, and the first scoped product-design polish slice. It uses the independent Bloodmail project only as a high-level product reference; no reference source, artwork, logo, branding, or other protected material is copied.

## Scope

Implemented and validated changes:

- Large flat titlebar/thread-list/reader surfaces reuse the Linux/Windows host clear color when the startup theme matches that clear, avoiding a second full-pane rounded-rectangle fragment pass on the software Vulkan host.
- High-contrast mode and macOS keep explicit opaque pane fills; they do not depend on host-clear behavior.
- The initial native window theme is chosen from the loaded preference so light and dark startup content match the host clear. If the user later changes theme at runtime, mismatched panes fall back to explicit correct fills rather than showing the wrong clear color.
- The normal palette is unified to the neutral host workspace colors instead of visually similar but separately repainted true-black/white panes.
- A prominent sidebar `New Email` action with a truthful plain-`N` shortcut was added; `Ctrl/Cmd+N` still works and text fields retain key precedence.
- Sender/subject scan hierarchy was refined: senders remain visible anchors, unread state carries weight, and read subjects recede without hiding senders.
- The public reference feature/license boundary matrix was prepared separately in `docs/competitive-product-gap.md` without redistributing reference assets.

## Independent renderer-floor control

The control in `../evidence/2027-01-02-render-floor/perf/x11-present-floor-control.c` is independent of BloodMail application code. It measures `wgpuSurfacePresent` completion on the same software X11/Vulkan host. This remains an upper-bound proxy before compositor/display scanout, not exact frame-present timing.

Post-warm present-duration results, n=20 per mode:

| Control mode | median | p95 | interpretation |
|---|---:|---:|---|
| Large pane quads only | 25.038 ms | 28.246 ms | large rounded-rectangle fragment passes dominate |
| Text only, 1600 bytes | 4.073 ms | 6.628 ms | text is comparatively cheap on this host |
| Large pane quads + text | 23.841 ms | 38.925 ms | adding text does not explain the quad cost |
| Triangle pane fills only | 3.475 ms | 8.159 ms | simpler triangle fills are cheaper but not a safe layering fix |
| Triangle fills + text | 9.009 ms | 16.693 ms | diagnostic only |

The triangle result was not used as the product fix because upstream primitive band ordering cannot reliably keep triangle backgrounds beneath overlapping rank-0 quads. The safe implemented fix is conditional reuse of the host clear for large flat surfaces.

A headless GPU-encode regression test now rejects full-pane quad passes in the normal Linux/Windows workspace and requires explicit large fills in high-contrast/macOS-style fallback behavior.

## Exact paired input-to-visible measurement

Binary under test: SHA-256 recorded in `../evidence/2027-01-02-render-floor/perf/binary-sha256.txt`. Baseline: exact final10 binary `d7652e352a7d6b65e0d8cbad9d3afe798a7fc0bbff38b299a2593ddc8b09615b`. Both used deterministic realistic fixtures, matched window placement, warm-up, query, and final-byte XTest injection.

These are input-to-observable-X11-capture upper bounds, not exact compositor/frame-present timings.

| Fixture | baseline median/p95 | current median/p95 | paired median delta | verdict |
|---|---:|---:|---:|---|
| realistic 100k | 36.545 / 50.756 ms | 19.889 / 41.369 ms | -16.538 ms | PASS ≤60 ms |
| realistic 250k | 41.555 / 58.521 ms | 21.414 / 42.311 ms | -18.113 ms | PASS ≤60 ms |

The first 250k run was invalidated as a gate because concurrent local validation/build work was running; its raw CSV is preserved as `paired250k-noisy-invalidated.csv`. It still improved the median substantially but produced a marginal noisy p95 of 60.123 ms. A clean 250k rerun was therefore performed without parallel build/test load; its exact result is recorded in the table and in `paired250k-clean.csv` (`paired250k-clean-summary.txt`).

## Visual and interaction evidence

Real native captures are in `../evidence/2027-01-02-render-floor/native/`:

- static inbox at 320/390/480/768/1280/1440/1920 in both dark and light themes where produced by the static matrix plus explicit 480px captures;
- `plain-n-compose-proof.png` proves the plain `N` shortcut opens the real composer after list focus.

The static images are unmodified captures of running application windows on isolated Xvfb. They are not mockups, generated images, or edited before/after composites.

## Automated validation

Exact validation on the implementation tree:

```text
blood check  — pass
blood lint   — 0 findings
blood test   — 210/210 pass
blood bench  — 31/31 benchmark entry points pass
release build — pass
```

Regression coverage added or updated:

- normal host-clear reuse emits no full-pane quads while high contrast retains explicit fills;
- normal palette values match the host clear colors and platform availability is explicit;
- sidebar compose control exposes a full accessible name;
- plain `N` opens the composer in a headless input-driven shell test;
- existing realistic-reader, responsive, accessibility, composer, transport-boundary, and search tests remain passing.

## Limitations

- Exact frame-present/input-to-present timing remains unavailable; all capture/present timings are upper-bound proxies.
- The renderer-floor control is a diagnostic control, not a claim that the whole application can reach the one-quad floor.
- Active-soak RSS behavior is unchanged in scope for this slice; the prior exact 60-minute final10 soak remains the baseline until a new exact-head soak is run.
- macOS/Windows runtime validation, external AT-SPI/Orca validation, OS theme query, live IME, production TLS, real accounts, and live sends remain blocked or disabled.
- The initial 250k paired run is retained as noise evidence but not used as the pass/fail gate.
