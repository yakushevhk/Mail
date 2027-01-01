# January 1 general-search and startup evidence

This directory contains raw evidence for the general incremental search-index,
startup, memory, UI-latency, and native regression round. Interactive validation
uses only deterministic synthetic fixtures. No real account, credential,
message, public endpoint, or external transfer is represented here.

Application commits in this round:

- `c09f1f950779813f1061fb499697cd729810678f` — general incremental trigram and
  token-prefix corpus index, realistic mixed-corpus fixtures, and differential
  oracle correctness tests;
- `791798cfe31d8986a307a891df10a47fa6399648` — smaller default native scene and
  overlap of large-corpus construction with native window initialization while
  still installing the complete corpus before the first event-loop draw;
- `df735ce5990f1ce899067b67fa21f4732cf24f8e` — exact end-to-end query proxy
  capture script and initial query evidence;
- `18d73b2f7d6e86c6c3e1fbeba98ad3df2c0eb4ab` — warm incremental-update benchmark
  and tighter query-capture crops;
- `15dd4aa7983e4b167c31b12ecdf6b780029eaf2a` — correction of the realistic
  terminal-owner probes from an empty special-case query to positive indexed
  lookups, with non-empty assertions;
- `7c23bd6fec6ec1ebe50d977406dda1c560e47449` — explicit no-input
  capture-control rows quantifying query-measurement harness overhead;
- `9b78c7237eb763eeb307f626e23a66a1ee1354e5` — removal of materialized
  autosaved local drafts when the user confirms Discard, including warm-index
  incremental deletion and regression coverage;
- `108e5393d1259050e747eb6c81f513cc9c2b8cc8` — composer placeholder and
  narrow discard-confirmation copy polish found during physical inspection.

Files are raw captures/reports. Markdown summaries identify exact commits,
binary hashes, measurement methods, and honest pass/fail results. Exploratory
probes are labelled as such and are not substitutes for final paired evidence.

The real UI query metric is an upper-bound X11 input-to-visible-capture proxy:
it includes Python/xdotool/ImageMagick/capture encode time and is not
frame-present latency. Warm positive pixel changes are required before a row
is treated as evidence.

`local-gates/` stores final local `blood check`, `blood lint`, and `blood test`
output captured before the documentation commit. Exact hosted application CI output
for `108e5393d1259050e747eb6c81f513cc9c2b8cc8` is under `perf/ci-53121529420/`;
preceding application-revision runs remain in neighboring `perf/ci-*` directories
for comparison. Final documentation-head CI is recorded in the pull request and
validation report after the final commit.
