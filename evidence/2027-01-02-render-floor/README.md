# Renderer-floor evidence, 2 January 2027

This directory contains raw inputs for the renderer/content-surface investigation:

- independent X11/wgpu floor-control source and summaries in `perf/`;
- paired input-to-visible-capture CSVs in `perf/`;
- real native static window captures in `native/`;
- physical proof that the plain `N` compose shortcut opens the composer in `native/plain-n-compose-proof.png`.

Capture provenance: the static matrix images are unmodified X11 window captures. They were captured on an isolated Xvfb display to avoid racing the measurement harness on the primary display. They are real application windows, not mockups or composited/edited screenshots. Measurement methodology and limitations are documented in `docs/validation-render-floor-jan02-linux.md`.
