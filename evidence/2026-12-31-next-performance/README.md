# December 31 next performance/transport evidence

This directory contains raw evidence for the post-`dcfab9f` optimization and
transport-readiness round. Interactive validation uses only deterministic
synthetic fixtures. No real account, credential, message, public endpoint, or
external transfer is represented here.

The round contains four application commits:

- `b1b45e2cfff8efc56401f9202ab6a526e1899908` — packed fixed-height virtual rows
  and direct newest-mode row construction;
- `1730adb5d9a7152bd1799398c96cbd281f085744` — conservative viewport-aware
  realization and asymmetric overscan;
- `ca794ce052360ea4482d8b40be8bbde454e1db76` — removal of unnecessary trailing
  overscan after the synchronous-scroll invariant was regression-tested;
- `37f4d45994eeb56ea36d1d5c79729d33d8fc46c6` — decimal-prefix-aware inverse
  indexing for exact generated-subject search with full-scan fallback after
  non-generated threads are added.

Files are raw captures/reports; markdown summaries identify the exact binary,
commit, target, and honest pass/fail result. Exploratory probes are labelled as
such and are not substitutes for final paired n=15 evidence.

`perf/tls-package-catalog-and-audit-evidence.txt` records the read-only first-party TLS catalog, dry-run resolution, cached package warnings, API signatures, and loopback test inventory used for the transport-readiness decision. It is audit evidence only; no TLS dependency was added or enabled.

`local-gates/` stores the final local `blood check`, `blood lint`, and `blood test` output captured immediately before the documentation commit; exact hosted CI output remains under `perf/ci-53011957450*`.
