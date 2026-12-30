# BloodMail responsive native interaction matrix

Date: 2026-12-30
Source commit: `438ca69ccdb734d3fddf138f74e03ab6aff57360`
Release binary tested: `/tmp/bloodmail-438ca69-release`
Expected/actual SHA256 before and after: `0696bbccb7d6dea8ce3fcd55f00b56af3b2a515d5ceb794fe6c517906892aa7e`
Branch/PR: `devin/20261229-virtualization-offline-core`, PR #1
Recording: `/home/ubuntu/screencasts/rec-fbcd7fd8-bfeb-42e4-b50e-b4cef3571f78/rec-fbcd7fd8-bfeb-42e4-b50e-b4cef3571f78-edited.mp4`
Screenshot directory: `/tmp/bloodmail-next-evidence/native/shots/`

Synthetic/offline only: isolated `BLOODMAIL_CONFIG=/tmp/bloodmail-next.prefs`, `BLOODMAIL_STATE=/tmp/bloodmail-next.state`, fixture data only. No real accounts, credentials, OAuth, network mail, or real sends.

Geometry is X11/window-manager geometry as requested. Achieved exactly: **1280x1100**, **768x1100**, **320x1100**. Geometry evidence: `geometry-1280.txt`, `geometry-768.txt`, `geometry-320.txt`.

Screenshot naming: `*_raw.png` are unmodified full-screen captures. `*_crop2x.png` / `*_crop4x.png` are cropped/enlarged readability derivatives of those raw captures.

Result count: **43 PASS, 0 FAIL, 0 BLOCKED, 0 UNSUPPORTED**.

| # | Width/area | Action | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|---|
| 1 | gate | Hash release binary before/after | Exact owner SHA256 | Matched both times | PASS | `binary-sha-start.txt`, `binary-sha-end.txt` |
| 2 | gate | Inspect checkout drift | Commit `438ca69`; no app-code drift | HEAD exact; only docs/evidence/scripts drift | PASS | `git-head.txt`, `git-status.txt`, `git-diff-files.txt` |
| 3 | gate | `blood check` | Pass | `ok: check` | PASS | `local-gate.log` |
| 4 | gate | `blood lint` | 0 findings | `ok: 0 lint findings` | PASS | `local-gate.log` |
| 5 | gate | `blood test` | All pass | 129/129 passed | PASS | `local-gate.log` |
| 6 | gate | Exact CI-mode local release build | Build succeeds and reproduces release binary | `--frozen --release --opt 3 --lto thin` produced exact SHA256 `0696bb...aa7e` | PASS | `local-ci-mode-build.log`, `local-gate.log` |
| 7 | CI | Query GitHub Actions for current commit | Real CI available and passing | Commit `438ca69` run completed `success` | PASS | `ci-summary.txt`, `github-runs.json`; run `https://github.com/yakushevhk/Mail/actions/runs/52739521836` |
| 8 | 1280 | Resize/verify geometry | Exactly 1280 wide | `Geometry: 1280x1100` | PASS | `geometry-1280.txt` |
| 9 | 1280 | Inspect baseline | Three-panel hierarchy readable without overlap | Sidebar, thread list, and reader all readable | PASS | `shots/1280_001_baseline_crop2x.png` |
| 10 | 1280 | Click another inbox row | Selection and reader update | Work fixture selected; reader updated | PASS | `shots/1280_002_inbox_selection_crop2x.png` |
| 11 | 1280/768 | Keyboard Down/Up/Enter | Down/up move selection; Enter opens selected thread | Down advanced to Gmail; Up returned; Enter opened reader in compact layout | PASS | `shots/1280_003_keyboard_down_crop2x.png`, `shots/1280_020_keyboard_down_up_enter_crop2x.png`, `shots/768_010_keyboard_enter_opens_reader_crop2x.png` |
| 12 | 1280 | Search `design` | Matching result only | One design conversation remained | PASS | `shots/1280_004_search_results_crop2x.png` |
| 13 | 1280 | Search `zzzzzz` | Empty state, no crash | `No results for this search` with clear action | PASS | `shots/1280_005_search_empty_crop2x.png` |
| 14 | 1280 | Clear search | Full inbox restored | Full list restored | PASS | `shots/1280_006_search_clear_crop2x.png` |
| 15 | 1280 | Multi-select two rows | Checked rows and bulk bar appear | `2 selected`, bulk controls visible | PASS | `shots/1280_007_bulk_two_selected_crop2x.png` |
| 16 | 1280 | Explicit Clear selection | Selection cleared without deleting rows | Rows remained; bulk bar disappeared | PASS | `shots/1280_008_clear_selection_crop2x.png` |
| 17 | 1280 | Bulk archive + visible Undo | Rows archive then restore | Undo toast clicked; rows restored with `Local action undone` | PASS | `shots/1280_009_bulk_archive_undo_visible_crop2x.png`, `shots/1280_010_bulk_undo_restored_crop2x.png` |
| 18 | 1280 | Inspect reader toolbar | Actions discoverable | Reply/reply-all/forward/archive/star/read/label/close/more visible as icons | PASS | `shots/1280_001_baseline_crop2x.png` |
| 19 | 1280 | Open More menu | Real menu appears | Menu contained Read/Label/Archive/MIME/Reconnect/Settings | PASS | `shots/1280_011_more_menu_open_crop2x.png` |
| 20 | 1280 | Execute More→Settings | Action executes and menu closes | Settings opened; menu closed | PASS | `shots/1280_012_more_action_settings_open_crop2x.png` |
| 21 | 1280 | Open Compose and type immediately | To field autofocused | Typed recipient appeared in To without clicking it | PASS | `shots/1280_015_compose_autofocus_to_crop2x.png` |
| 22 | 1280 | Fill subject/body | Synthetic fields accepted; autosave visible | Subject/body filled; `Draft autosaved locally` appeared | PASS | `shots/1280_016_compose_filled_autosaved_crop2x.png` |
| 23 | 1280 | SIGKILL/reopen and inspect Drafts | Draft durable/recoverable where visible | `Responsive synthetic draft` visible in Drafts after hard restart | PASS | `shots/1280_017_after_hard_restart_crop2x.png`, `shots/1280_018_draft_recovered_visible_crop2x.png` |
| 24 | 1280 | Reply and type immediately | Multiline body focused | Typed text entered reply body, not To | PASS | `shots/1280_019_reply_focus_body_crop2x.png` |
| 25 | 1280 | Settings modal | Settings readable/fitting at wide width | Modal opened correctly | PASS | `shots/1280_012_more_action_settings_open_crop2x.png` |
| 26 | 1280 | Light theme | Visible light parity | Entire shell/settings switched to light theme | PASS | `shots/1280_013_light_theme_crop2x.png` |
| 27 | 1280 | Dark theme | Visible dark parity | Entire shell/settings switched to dark theme | PASS | `shots/1280_014_dark_theme_crop2x.png` |
| 28 | 768 | Resize/verify geometry | Exactly 768 wide | `Geometry: 768x1100` | PASS | `geometry-768.txt` |
| 29 | 768 | Back to list | Sidebar+list compact adaptation | Full sidebar plus continuous list remained readable | PASS | `shots/768_002_sidebar_list_adapted_crop2x.png` |
| 30 | 768 | Open reader then back | Compact navigation works | Reader opened full width; back returned to list | PASS | `shots/768_003_reader_open_crop2x.png`, `shots/768_002_sidebar_list_adapted_crop2x.png` |
| 31 | 768 | Inspect reader toolbar | Toolbar remains visible | Two-line/glyph action header remained inside window | PASS | `shots/768_003_reader_open_crop2x.png` |
| 32 | 768 | Open composer | Composer fits window | Composer fit horizontally with usable fields | PASS | `shots/768_004_composer_fit_crop2x.png` |
| 33 | 768 | Open settings | Settings fits compact width | Modal fit without horizontal overflow | PASS | `shots/768_005_settings_fit_crop2x.png` |
| 34 | 768 | Search empty + clear | Empty state and restore work | `No results for this search`; Clear search restored list | PASS | `shots/768_008_search_empty_crop2x.png`, `shots/768_009_search_clear_crop2x.png` |
| 35 | 768 | Failed fixture state + Reconnect | Failure banner shows Reconnect; no fake success | Red failure banner with Reconnect; after click still no fabricated completion | PASS | `shots/768_006_failure_banner_reconnect_crop2x.png`, `shots/768_007_reconnect_no_fake_completion_crop2x.png` |
| 36 | 320 | Resize/verify geometry | Exactly 320 wide or BLOCKED if prevented | `Geometry: 320x1100` achieved exactly | PASS | `geometry-320.txt` |
| 37 | 320 | Inspect sidebar | Auto-collapse icon rail, no text spill | Rail showed icons/dots only; no clipped sidebar text | PASS | `shots/320_001_exact_geometry_iconrail_list_crop4x.png` |
| 38 | 320 | Inspect thread list | Usable narrow rows with wrapping/ellipsis | Rows remained readable; long senders/subjects/snippets wrapped or ellipsized without horizontal spill | PASS | `shots/320_001_exact_geometry_iconrail_list_crop4x.png` |
| 39 | 320 | Open reader then back | Narrow open/back works | Reader opened; back arrow returned to list | PASS | `shots/320_002_reader_open_two_row_actions_crop4x.png`, `shots/320_005_back_to_list_crop4x.png` |
| 40 | 320 | Inspect reader actions | Reader actions split into two rows | Two rows of glyph actions visible inside width | PASS | `shots/320_002_reader_open_two_row_actions_crop4x.png` |
| 41 | 320 | Inspect reader content | Subject/sender wrap readably | Long subject wrapped; sender/recipient/date stacked without horizontal scrolling | PASS | `shots/320_002_reader_open_two_row_actions_crop4x.png` |
| 42 | 320 | Open composer | Composer fills narrow window without horizontal overflow | Composer fields and buttons fit inside 320 width | PASS | `shots/320_003_composer_fit_crop4x.png` |
| 43 | 320 | Settings/bulk/error/titlebar responsive behavior | Modal padding shrinks; bulk actions split; compact titlebar; banners show Reconnect | Settings fit; bulk actions split into rows; `+` compose glyph and collapsed search shown; auth/offline banners both showed Reconnect | PASS | `shots/320_006_settings_fit_crop4x.png`, `shots/320_004_bulk_actions_split_rows_crop4x.png`, `shots/320_007_auth_banner_reconnect_crop4x.png`, `shots/320_009_offline_banner_reconnect_crop4x.png` |

## Notes

- No VNC/injection miss was counted as an app failure. One initial narrow-row click opened the thread because the tiny checkbox target was missed; the correct target was then zoom-verified and bulk mode opened successfully. That harness miss is not counted as a defect.
- The Enter-open evidence is most visible in compact mode because the wide three-pane layout already shows the reader. Down/up selection evidence is from 1280; Enter-open proof is from 768.
- A dirty reply composer correctly produced a discard/keep confirmation when closed; Discard was chosen. This was expected behavior and not a failure.
- No IME, macOS, or Windows support is claimed.
