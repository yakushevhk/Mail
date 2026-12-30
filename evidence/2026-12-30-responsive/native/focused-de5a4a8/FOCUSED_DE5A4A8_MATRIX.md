# Focused narrow-titlebar regression matrix — de5a4a8

Date: 2026-12-30
Source commit: `de5a4a85a007712fce3d5dd620834ac1a78d8a9b`
Binary tested: `/tmp/bloodmail-final-next-release`
Expected/actual SHA256 before and after: `6fa636d0d1319481f2fa66ed23525bc5cd4aafa1d0dd485ccc487c718790a710`
Recording: `/home/ubuntu/screencasts/rec-c4bfae30-2ca6-4375-ad71-379e197a1da3/rec-c4bfae30-2ca6-4375-ad71-379e197a1da3-edited.mp4`
Screenshots: `/tmp/bloodmail-next-evidence/native/focused-de5a4a8/shots/`

Synthetic offline fixture data only. No real accounts, credentials, OAuth, network mail, or sends.

Geometry is X11/window-manager geometry. Achieved exactly: `320x1100`, `768x1100`, `1280x1100`.

Result count: **14 PASS, 0 FAIL, 0 BLOCKED**.

| # | Action | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Verify binary before testing | Exact owner SHA256 | `6fa636d0d1319481f2fa66ed23525bc5cd4aafa1d0dd485ccc487c718790a710` | PASS | `binary-sha-start.txt` |
| 2 | Verify binary after testing | Same exact SHA256 | Same exact SHA256 | PASS | `binary-sha-end.txt` |
| 3 | Verify source revision/drift | HEAD `de5a4a85a007712fce3d5dd620834ac1a78d8a9b`; no app-code drift | HEAD exact; only pre-existing docs/evidence/scripts drift | PASS | `git-head.txt`, `git-status.txt` |
| 4 | Run `blood check` | Pass | `ok: check` | PASS | `local-gate.log` |
| 5 | Run `blood lint` | 0 findings | `ok: 0 lint findings` | PASS | `local-gate.log` |
| 6 | Run `blood test` | All pass | 129/129 passed | PASS | `local-gate.log` |
| 7 | Resize to narrow width | Exact 320 geometry | `Geometry: 320x1100` | PASS | `geometry-320.txt` |
| 8 | Inspect 320 chrome | Two rows; compose/refresh/settings glyphs row one; full-width search row two; no overlap | Exactly that layout; glyphs visible and search spans nearly full width above Inbox | PASS | `shots/320_001_two_row_chrome_crop4x.png` |
| 9 | Type `design` in 320 search row | Search field accepts input and filters | Query typed successfully; only design result remained | PASS | `shots/320_002_search_query_crop4x.png` |
| 10 | Clear 320 search | Full list restored | Search cleared and full list restored | PASS | `shots/320_003_search_cleared_crop4x.png` |
| 11 | Open composer at 320 | Composer top inset avoids taller titlebar and does not overflow | Composer began below both chrome rows and fit horizontally | PASS | `shots/320_004_composer_no_overlap_crop4x.png` |
| 12 | Resize to 768 and inspect/search | Because 768 >=560, normal one-row titlebar remains; search unaffected | One-row titlebar with Compose, compact centered search, status/refresh/settings; query and clear worked | PASS | `geometry-768.txt`, `shots/768_001_one_row_chrome_crop2x.png`, `shots/768_002_search_query_crop2x.png`, `shots/768_003_search_cleared_crop2x.png` |
| 13 | Open composer at 768 | Composer unchanged/unaffected | Composer fit as before with no titlebar overlap | PASS | `shots/768_004_composer_unchanged_crop2x.png` |
| 14 | Resize to 1280 and inspect | Wide centered search/layout unchanged | Normal one-row centered search and three-pane layout visually preserved | PASS | `geometry-1280.txt`, `shots/1280_001_wide_chrome_regression_crop2x.png` |

## Notes

- Raw full-screen captures are preserved as `*_raw.png`; cropped/enlarged readability derivatives are `*_crop2x.png` or `*_crop4x.png`.
- No VNC/input timing issue affected the results.
