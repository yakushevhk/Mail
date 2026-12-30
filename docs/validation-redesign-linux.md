# Outlook-inspired redesign validation — Linux native

Date: 2026-12-30  
Final application-code SHA: `3aedb9a75ee673038ccdf53deb2e9cf86eddc2f4`  
Final validation binary SHA256: `f1757315a6568cb64a7d534c6bc4afc468fd1f5dded02c9b8467c66df82be191`  
Paired baseline application SHA: `e03cbf74eb025825128cb612a4b0562be00c6714`  
Paired baseline binary SHA256: `876347c5426f2587e2b1f3218855e489009a44385f91b15eee0ac4219eb0fb4e`

This report covers the visual and interaction redesign requested after the owner reviewed the real `67d4953` screenshots. It is limited to the deterministic synthetic fixture and the native Linux Blood shell. It does not claim real Gmail, IMAP, OAuth, network sync, sending, macOS, Windows, or live platform IME support.

## Design process

The reference product map is committed in [`design-outlook-reference.md`](design-outlook-reference.md). Only public Microsoft documentation and product descriptions were used to extract information-architecture principles. No Microsoft artwork, icons, logo, brand asset, screenshot artwork, or protected material was copied into the repository or application.

Three directions were considered:

1. classic ribbon desktop — rejected for excessive vertical chrome and poor narrow behavior;
2. modern scoped command bar plus navigation rail — selected;
3. sparse web-like inbox — rejected as too low-throughput and too close to the generic visual style the owner rejected.

The implementation uses direction 2: slim navigation rail, separate folder/account pane, contextual command bar with scoped search, dense message list, document-like reader pane, responsive single-pane narrow navigation, and a full-screen narrow composer. Rail icons are original vector canvas geometry rather than a platform icon font or copied glyph set.

## Implemented redesign surface

- navigation rail with original vector mail/folder/unread/refresh/settings affordances;
- folder and account pane with meaningful unread badges, compact `999+` large-count ceiling, unified/account scopes, truthful empty account state, and two-line account local-part/domain hierarchy that avoids mid-word wrapping;
- command toolbar with Compose, archive/read/trash, scope text, centered search, sync state, refresh, and settings;
- message list with avatars, sender/subject/snippet hierarchy, date, selection checkbox, unread/read visual weight, flags, attachment metadata, derived visible priority, search-match accent, multi-select state, section dividers, hover/focus/selected states, and continuous virtual scrolling;
- narrow rows compact priority and attachment metadata below 500 px so sender names remain readable instead of wrapping;
- reader hierarchy with split sender name/address lines, safety state, body, collapsible conversation cards, reply/reply-all/forward/focus actions, attachment preview, explicit export confirmation, and safe local-only rendering;
- composer as desktop side dock and true narrow full-screen workspace, recipient collapse, validation, attachments, draft/save/send/discard semantics, and narrow Send containment;
- true-black dark theme, neutral professional light theme, high contrast, density and zoom controls;
- narrow 320/390/560 single-pane navigation with back/bottom toolbar and wide responsive rail/folders/list/reader layouts;
- empty/loading/error/retry/cancel/undo/archive/trash/draft states in the deterministic offline model.

## Automated gates at final SHA

Exact application CI: [run 52847380996](https://github.com/yakushevhk/Mail/actions/runs/52847380996) — success on the free Ubuntu runner.

```text
blood check  — pass
blood lint   — 0 findings
blood test   — 165/165 pass
blood bench  — 16 benchmark entry points pass
blood build  — pass
```

The suite count is 165 rather than the older 155 because the redesign added regression coverage for mobile navigation, responsive geometry, search highlighting, visible priority derivation, attachment middle ellipsis, reusable ASCII search plans, lazy scaled snippets, compact unread badges, and account-address presentation.

## Physical native interaction matrix

Raw matrix: [`../evidence/2026-12-30-redesign/native/REDESIGN_MATRIX.md`](../evidence/2026-12-30-redesign/native/REDESIGN_MATRIX.md)

Current matrix accounting:

| Scope | Result |
|---|---|
| Original 103-row matrix after superseding the one narrow attachment failure | 103 PASS / 0 FAIL / 0 BLOCKED |
| All 125 physical row entries including supplements | 117 PASS / 0 current FAIL / 0 BLOCKED / 8 superseded historical or staged-hash-mismatch entries |
| Rows 1–38 | physically retested at `9972c51` |
| Rows 39–103 | inherited from the broad physical `99bffd6` matrix, explicitly labeled |
| Rows 104–110 | physically retested at `35e93fa`/`2e6aa35`, explicitly labeled |
| Rows 111–117 | SUPERSEDED staged-hash mismatch; preserved for transparency, not counted as passes |
| Rows 118–125 | physically retested at exact final `3aedb9a` with binary SHA256 `f1757315…` |

The inherited rows are not misrepresented as final-SHA retests. The exact-final supplement covers the post-matrix visual changes: account-row hierarchy, compact badges, narrow sender/metadata behavior, corrected exact binary identity, and all width/theme before/after pairs.

Recordings include [`final3aed-corrected-edited.mp4`](../evidence/2026-12-30-redesign/native/recordings/final3aed-corrected-edited.mp4) and the earlier staged/progression recordings in the same directory.

## Screenshot evidence

Corrected exact-final full-window before/after side-by-side pairs were captured at physical widths 320, 390, 768, 1280, and 1440 in both dark and light themes. They are in [`../evidence/2026-12-30-redesign/native/final-shots/`](../evidence/2026-12-30-redesign/native/final-shots/):

- `final3aed-side-320-dark.png`, `final3aed-side-320-light.png`
- `final3aed-side-390-dark.png`, `final3aed-side-390-light.png`
- `final3aed-side-768-dark.png`, `final3aed-side-768-light.png`
- `final3aed-side-1280-dark.png`, `final3aed-side-1280-light.png`
- `final3aed-side-1440-dark.png`, `final3aed-side-1440-light.png`

Additional exact-final captures cover narrow static inbox geometry, split account rows, and 100k compact unread badges. Earlier workflow captures cover search, thread, compose validation, attachments, settings, empty account, offline/retry, cancellation, account switching, and attachment export; those workflow rows are explicitly labeled by the SHA at which they were physically exercised. These are real native window captures, not generated mockups.

## Fixed physical defects

The broad physical run initially found four real defect categories. They were fixed and retested:

1. account emails wrapping mid-word — first improved with width-aware ellipsis, then finally replaced by an intentional two-line local-part/domain account hierarchy;
2. attachment Preview/export not behaving correctly — fixed; Preview opens and export requires explicit confirmation before writing a local synthetic file;
3. refresh Cancel not reliably preventing application of a completed page — fixed with generation-aware cancellation;
4. narrow composer Send clipping — fixed with a full-width narrow send row and responsive recipient/body layout.

Focused retests then fixed two additional exact-width defects: `sync-plan.pdf` splitting mid-word in the 320px reader, and large unread badges consuming enough row width to break account emails. Final narrow-row inspection also showed sender names wrapping beside textual priority/attachment metadata; metadata now compacts below 500 px.

## Performance evidence

Detailed performance tables are in [`performance.md`](performance.md). Redesign-specific facts:

- exact paired baseline `e03cbf7` vs final `3aedb9a`, 12 alternating 1k process runs;
- first-window proxy median 27.5 ms baseline vs 29.0 ms final;
- paired startup delta median +1.0 ms, mean +0.917 ms, range −1..+3 ms;
- idle CPU median 0.333% in both;
- threads exactly 36 in both;
- final 1k RSS median 164934 KiB vs baseline 162642 KiB (+2292 KiB, about +1.4%);
- exact final CI 100k typed search: 23.776 ms median / 24.001 ms p95;
- exact final CI direct 100k virtual search: 23.751 ms median / 24.992 ms p95;
- local final 100k typed search: 17.950 ms median / 19.454 ms p95;
- local final direct 100k virtual search: 17.629 ms median / 18.440 ms p95.

The exact concurrent 30-minute 50k/100k soak table is recorded in `performance.md`; raw CSV lives under [`../evidence/2026-12-30-redesign/perf/`](../evidence/2026-12-30-redesign/perf/).

## Security and transport boundary

The redesign did not enable any real provider. The deterministic `.invalid` loopback protocol state machines, account-scoped reconciliation, exactly-once/uncertain-delivery distinction, fixture drafts, malformed MIME handling, path traversal protections, remote-content blocking, and safe local rendering remain the active boundary. No real accounts, credentials, secrets, network endpoints, user mail, OAuth tokens, or sends were used.

## Honest BLOCKED / unsupported

- exact input→present latency decomposition: BLOCKED because the VNC harness lacks correlated input/frame-present timestamps;
- live platform IME/Cyrillic committed input: BLOCKED in this Linux VNC environment; deterministic Unicode/preedit tests exist but platform IME is not claimed;
- macOS runtime: BLOCKED without a real authorized macOS machine;
- Windows runtime: BLOCKED without a real authorized Windows machine;
- exact public render-node/allocation counters: UNSUPPORTED by Blood 0.0.26 application diagnostics;
- OS theme query: UNSUPPORTED by Blood 0.0.26; System remains the documented Dark fallback.
