# Final exact-candidate smoke — 20d4ee8

Date: 2026-12-30
Binary: `/tmp/bloodmail-product-20d4ee8`
Expected hash file: `/tmp/bloodmail-product-20d4ee8.sha256`
Actual/expected SHA256: `646eaccb59cf23a6fb44411064e9ce7badb226ca5f43d08e5c015de564cfa454`
Source: `20d4ee84591b11a00eea3deed517f5f213d4ef61`
Recording: `/home/ubuntu/screencasts/rec-ce8de482-8b20-43e4-8938-1c6e1e6a8d65/rec-ce8de482-8b20-43e4-8938-1c6e1e6a8d65-edited.mp4`
Screenshots: `/tmp/bloodmail-product-evidence/native/final-20d4ee8-shots/`

Synthetic offline fixture data only. The two passive soak windows/processes for this exact binary were moved aside only and were not closed or disturbed.

Result count: **9 PASS, 0 FAIL**.

| # | Check | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Exact binary hash | Match `.sha256` file | Both were `646eaccb59cf23a6fb44411064e9ce7badb226ca5f43d08e5c015de564cfa454` | PASS | `final-20d4ee8-hash-end.txt` |
| 2 | Dense dark inbox | Dense rows remain correct | Sender/avatar/subject/preview/date and unread affordances remained readable in dark theme | PASS | `final-20d4ee8-shots/001-dense-dark.png` |
| 3 | Dense light inbox | Dense rows remain correct | Same dense row structure rendered cleanly in light theme | PASS | `final-20d4ee8-shots/002-dense-light.png` |
| 4 | Compose multiline valid demo message | Valid recipient/subject and multiline body accepted | `demo@example.com`, `Final smoke multiline`, `line one`/`line two` were entered; draft autosaved locally | PASS | `final-20d4ee8-shots/003-composer-multiline.png` |
| 5 | Ctrl+Enter send | Demo send completes exactly once | Composer closed, Sent view opened, one outgoing sent item/count appeared, completion notice was shown | PASS | `final-20d4ee8-shots/004-sent-wide.png` |
| 6 | Narrow 320 Sent preview | Multiline preview flattened to one line without spilling outside selected row | At exact wmctrl `320x800`, selected Sent row showed single-line `line one line two` preview clipped inside the row | PASS | `final-20d4ee8-shots/005-sent-320-flattened.png`, `final-20d4ee8-shots/005-sent-320-flattened-zoom.png` |
| 7 | Empty Fixture account | Truthful empty state/actionable copy | Empty Fixture showed `No conversations`, explained the account has no fixture conversations, and offered account switching/local MIME import; reader showed `No conversation selected` | PASS | `final-20d4ee8-shots/006-empty-fixture.png` |
| 8 | Unified account card | Exact Unified identity copy | Zoom inspection confirmed `Unified inbox` / `3 synthetic fixture accounts` | PASS | `final-20d4ee8-shots/007-unified-card.png`, `final-20d4ee8-shots/007-unified-card-zoom.png` |
| 9 | PageDown | PageDown still visibly moves selection | PageDown moved selection/reader from the first Sent row to `Re: BloodMail Linux renderer` | PASS | `final-20d4ee8-shots/008-pagedown.png` |

No defects found in this concise final smoke.
