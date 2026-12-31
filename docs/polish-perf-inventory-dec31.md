# December 31 polish/performance inventory

Baseline reviewed: application `3aedb9a75ee673038ccdf53deb2e9cf86eddc2f4`, documentation/evidence `f08f8183781fa5a92e2c9e810996414a51d3994d`, exact baseline binary SHA-256 `f1757315a6568cb64a7d534c6bc4afc468fd1f5dded02c9b8467c66df82be191`.

Method: direct review of the committed full-window native PNGs at physical 320/390/768/1280/1440 in dark and light, not isolated component mockups. The first table records the original audit result; implementation and physical-retest evidence is recorded separately so a code change is not mistaken for a screenshot-only claim.

## Screen-by-screen visual/interaction inventory

| Area | Width/theme evidence | Severity | Audit status | Defect / decision | Implementation status |
|---|---|---:|---|---|---|
| Folder pane geometry | 768 dark+light | High | FAIL | `Starred`, `Product`, `Operations`, `ACCOUNTS`, and `Unified inbox` wrapped mid-word because the folder pane was only 136 px below 900 px. | FIXED: `<900` folder pane is 176 px; physical PASS in exact-final matrix rows 3–15 and 37–38. |
| Account card | 768 dark+light | High | FAIL | `Outgoing queue clear` fragmented beside the `OFFLINE FIXTURE` badge. | FIXED: outgoing state has its own row; physical PASS in exact-final matrix rows 3–15. |
| Folder/account overflow | 768 dark+light | High | FAIL | lower accounts were clipped at shorter heights and the navigation pane had no scroll region. | FIXED: folder/account content is scrollable while footer copy stays outside the scroll region; physical PASS in exact-final matrix rows 37–38. |
| Desktop command bar | 768 dark+light | Critical | FAIL | search collapsed to a tiny ellipsis pill while actions consumed one row. | FIXED: 560–899 px uses a two-row command bar with a full-width search row; wide windows use a shorter non-truncating placeholder below 1400 px; physical PASS rows 3–15. |
| Reader actions | 1280/1440 dark+light | High | FAIL | primary reader actions were cryptic glyphs even where text fit. | FIXED: desktop reader shows textual Reply, Reply all, Forward, Star/Starred, Read/Unread, Trash, and overflow; physical PASS rows 51–64. |
| Message density | 390/768/1280/1440 | Medium | FAIL | long subjects/snippets expanded rows by content length instead of preserving scanlines. | FIXED: subject and snippet are controlled one-line ellipsized scanlines, including a conservative 320 px text budget; physical PASS rows 13 and 30. Compact density remains opt-in and Comfortable is the readable default; physical PASS row 32. |
| Navigation rail semantics | all wide widths | Medium | PARTIAL | mail/folder/unread glyphs were not self-evident and labels existed only as accessibility metadata. | FIXED: rail controls now have visible captions; rail widened to 64 px and captions to 9 pt; physical PASS rows 14 and 39–43. |
| Mobile bottom navigation | 320/390 | Medium | PARTIAL | `U` and `+` were ambiguous learned symbols. | FIXED: bottom controls now show Menu/New/Unread/Sync/Settings or Back/Reply/Archive/Trash/New captions; physical PASS rows 16–26. |
| Desktop adaptive resizing | ≥1024 | Medium | PARTIAL | splitter math subtracted a stale fixed chrome width even though folder-pane width is responsive. | FIXED: resize messages carry the chrome width captured from the current layout; physical splitter drag PASS row 47. |
| Resized reader toolbar | 1280 with widened list | High | FAIL | compact actions still used cryptic glyphs/truncation risk because the threshold read full-window width rather than actual reader-pane width. | FIXED: compactness uses actual pane width; 460–559 px panes use readable two-row text actions, narrower mobile panes use glyphs; physical PASS in exact-final matrix rows 4–10. |
| Composer input isolation | desktop composer over reader | Critical | FAIL | clicks on non-interactive composer surface above occluded compact toolbar toggled background star/read state. | FIXED: composer dock is an input-blocking overlay surface while its surrounding layer remains pass-through; exact final matrix rows 5–7 PASS. |
| Narrow sender metadata | 320 reader/conversation | High | FAIL | sender/address metadata split `<ada@bloodmail.de` / `v>` mid-token. | FIXED: primary metadata is single-line ellipsis; expanded cards use stacked name/email/time metadata at narrow widths; exact final matrix rows 2–3 PASS. |
| Reader whitespace/hierarchy | 1440 dark+light | Low | PARTIAL | reader was clean but action chrome weakened hierarchy and the blank lower region made the app feel demo-like. | IMPROVED: explicit action hierarchy and denser metadata; physical PASS rows 51–64. No decorative filler panel was added because unsupported decorative content would be less honest. |

## Physical validation result

The exact final application commit `6e43d0c39f164dc4bf4693e04a9fc9c91278d091`, binary SHA-256 `597b968d848aa89e62f3bfda3a2f62b121e8332c851affd2ee5cbbd5cd203fa3`, has two current native matrices:

1. Comprehensive control/state matrix: **101 PASS / 0 FAIL / 2 BLOCKED across 103 rows**. Matrix: [`../evidence/2026-12-31-polish/native/physical/comprehensive-6e43/matrix.md`](../evidence/2026-12-31-polish/native/physical/comprehensive-6e43/matrix.md). Rows 18 and 69 were initially automation coordinate false negatives; independent real X11 window-relative physical retests passed both on the same exact binary, with original miss captures and passing retest captures preserved.
2. Exact-final defect/label/memo regression matrix: **18 PASS / 0 FAIL / 0 BLOCKED**. Matrix: [`../evidence/2026-12-31-polish/native/physical/exact-final/matrix.md`](../evidence/2026-12-31-polish/native/physical/exact-final/matrix.md).

Historical matrices are retained only as defect history: broad 90-row pre-fix binary `327ba0ca…` had **88 PASS / 0 FAIL / 2 BLOCKED**, and intermediate 44-row binary `55de08cb…` had **42 PASS / 2 FAIL / 0 BLOCKED**. Those two intermediate failures were real defects — composer click-through and narrow sender token splitting — and were fixed rather than waived. They are not counted as current final passes.

Fixture-packaging caveat recorded during this inventory: offline MIME import previously depended on process working directory unless `BLOODMAIL_MIME_FIXTURE` pointed at the bundled synthetic `.eml`. The follow-up transport-readiness commit embeds the deterministic fixture in the binary, so the default import is no longer cwd-dependent; the environment variable remains an explicit local validation override. This remains fixture/demo import behavior, not a real mail import claim.

## Confirmed performance defects and implemented optimizations

| Area | Evidence | Audit status | Implemented result |
|---|---|---|---|
| Redraw/list selection | `draw_thread_list` recomputed `visible_thread_indices` only for count/unread even though `thread_entries` is already authoritative | CONFIRMED DEFECT | FIXED: heading counts iterate the existing flattened projection and avoid a second full filter/search scan plus `Vec<u64>` allocation. |
| Visible row rendering | every visible virtual row explicitly cloned `ThreadSummary` before calling a read-borrow renderer | CONFIRMED DEFECT | FIXED: row rendering borrows the indexed summary. |
| Visible row memo stamps | scaled lazy snippets were materialized as owned strings just to calculate memo stamps | CONFIRMED DEFECT | FIXED: memo stamps encode deterministic snippet identity without allocating snippet text. |
| Virtual row memo cache | memo keys were row-specific forever, so sustained scrolling accumulated cache entries and pushed 50k active RSS above the ceiling | CONFIRMED MEMORY DEFECT | FIXED: memo keys are bounded to 32 slots while stamps include thread identity/action payload inputs; physical row-identity retests across distant rows and exact search row 12345 passed. |
| Sidebar rendering | accounts were cloned per row despite read-borrow rendering being sufficient | CONFIRMED DEFECT | FIXED: account rows are borrowed. |
| Query-invariant generated-text checks | fixed-text alpha-segment possibility depends on query/fixed text, not thread id, but was recomputed per row | CONFIRMED DEFECT | FIXED: subject/snippet/body possibility is computed once per query and passed into row-level helpers. |
| Resident scaled subjects | every scaled row stored a redundant deterministic subject string | CONFIRMED MEMORY COST | FIXED: scaled subjects are lazy; visible rows materialize them, stamps use identity, and search uses a virtual matcher over the fixed prefix plus decimal index. |
| Resident scaled label vectors | roughly a third of scaled rows allocated `Vec<str>` labels although assignment is deterministic and most rows are never edited | CONFIRMED MEMORY COST | FIXED: label membership is virtual until a row is locally edited; edit materializes the vector so removal/reapply/undo semantics are preserved. A 50k native probe after 220 keydowns measured 180680 KiB versus 183536 KiB immediately before this fix. |

## Initial PASS / not defects

- Exact 320/390 single-pane navigation is genuinely single-pane with bottom controls and no horizontal overflow in the inbox.
- True-black dark and neutral light themes both have coherent surfaces and readable primary text.
- Account local-part/domain rows at 1280/1440 no longer break mid-word and `999+` badges remain compact.
- Attachments, composer containment, offline/error states, and synthetic-only transport were previously physically covered; they still require retest after layout changes but are not presumed broken.
- No real account/network/credential path is present or permitted.

## Performance boundary and current local signal

- Exact input-to-present/frame-present latency remains BLOCKED without correlated input and frame-present timestamps in the VNC harness.
- Public exact render-node/allocation counters remain UNSUPPORTED in Blood 0.0.26; optimization evidence uses process RSS/CPU, benchmarks, and honest proxies.
- Exact final local benchmark, application `6e43d0c`: 100k exact typed search median 3.135 ms / p95 3.169 ms versus baseline 18.161 ms / 18.834 ms. That is about 83% lower median/p95 latency, with peak RSS down from 36.6 MiB to 26.5 MiB.
- Exact final local broad-prefix benchmark is 4.579 ms median / 4.747 ms p95 versus a noisy baseline 3.732 ms median / 13.808 ms p95. The median is not claimed as an improvement; exact hosted CI and the required exact-query p95 constraint are the controlling evidence.
- Exact final 50k/100k resident-memory probe after 220 keydowns: 180680 KiB at 50k and 192380 KiB at 100k, both below the required 181128/198060 KiB ceilings. Probe results are context; the 30-minute active+idle soak is authoritative.
