# Focused typed-search regression matrix — 7d2efe6

Date: 2026-12-30
Source commit: `7d2efe64c2ad63b9b29e88157c55a7cfc76c6a40`
Binary tested: `/tmp/bloodmail-final-7d2efe6-release`
Expected/actual SHA256 before and after: `7c78473935c9256f4b3a15094cb536cf92dce978cf71e5c3c68b746b15b6bbec`
Fixture: `BLOODMAIL_FIXTURE=100000`
Recording: `/home/ubuntu/screencasts/rec-7e58a173-521b-43c6-b028-a8729f918dab/rec-7e58a173-521b-43c6-b028-a8729f918dab-edited.mp4`
Screenshots: `/tmp/bloodmail-next-evidence/native/focused-7d2efe6/shots/`

Synthetic offline fixture data only. No real accounts, credentials, OAuth, network mail, or sends.

Geometry is X11/window-manager geometry. Achieved exactly: `1280x1100` and `320x1100`.

Result count: **13 PASS, 0 FAIL, 0 BLOCKED**.

| # | Action | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Verify binary before testing | Exact owner SHA256 | `7c78473935c9256f4b3a15094cb536cf92dce978cf71e5c3c68b746b15b6bbec` | PASS | `binary-sha-start.txt` |
| 2 | Verify binary after testing | Same exact SHA256 | Same exact SHA256 | PASS | `binary-sha-end.txt` |
| 3 | Verify source revision/drift | HEAD `7d2efe64c2ad63b9b29e88157c55a7cfc76c6a40`; no app-code drift | HEAD exact; only pre-existing docs/evidence/scripts drift | PASS | `git-head.txt`, `git-status.txt` |
| 4 | Launch 100k fixture | Large deterministic fixture loads | 100k fixture loaded; Inbox count 30292 and deterministic `Scaled conversation` rows visible | PASS | `shots/1280_001_100k_loaded_crop2x.png` |
| 5 | Type broad prefix `scaled` at 1280 | Results narrow while remaining usable | Query accepted; matching scaled rows shown | PASS | `shots/1280_002_broad_scaled_crop2x.png` |
| 6 | Type full query `Scaled conversation 98765` | Exact synthetic result appears | After input settled, exactly `Scaled conversation 98765` was selected and shown | PASS | `shots/1280_007_specific_exact_settled_crop2x.png` |
| 7 | Fast-type full query | No characters lost after repaint/input queue settles | Intermediate frames showed partial input while typing was catching up; later settled field contained full `Scaled conversation 98765` | PASS | `shots/1280_008_fast_input_eventually_full_crop2x.png` |
| 8 | Query `zzzz-no-such-thread-7d2` | Empty state appears | `No results for this search` with Clear search action shown | PASS | `shots/1280_004_empty_state_crop2x.png` |
| 9 | Clear search from empty state | Search cleared and list restored | Placeholder returned and deterministic rows restored | PASS | `shots/1280_005_clear_restored_crop2x.png` |
| 10 | Scroll after clearing at 100k | Continuous scrolling still works | Wheel scrolling advanced continuously through rows 10–20 | PASS | `shots/1280_006_scrolled_after_clear_crop2x.png` |
| 11 | 1280 normal regression | Normal centered search/results/clear still work | One-row centered search accepted queries, exact result appeared, and clear restored list | PASS | `shots/1280_007_specific_exact_settled_crop2x.png`, `shots/1280_009_specific_clear_restored_crop2x.png` |
| 12 | Resize to exact 320 | Exact 320 geometry and two-row chrome | `Geometry: 320x1100`; full-width search row visible below glyph row | PASS | `geometry-320.txt`, `shots/320_001_two_row_loaded_crop4x.png` |
| 13 | Type and clear `scaled` at 320 | Full-width search accepts and clears input | Query accepted/results narrowed; clear control restored unfiltered list | PASS | `shots/320_002_search_accepted_crop4x.png`, `shots/320_003_search_cleared_crop4x.png` |

## Notes

- Raw full-screen captures are preserved as `*_raw.png`; cropped/enlarged readability derivatives are `*_crop2x.png` or `*_crop4x.png`.
- Fast input can transiently display partial query text while the 100k search input queue catches up. The settled state preserved the full query and produced the exact result, so this was not counted as lost input. Precise input-to-present latency was not measured, per instruction.
- No VNC/input issue was counted as an application failure.
