# BloodMail product-polish native matrix — f9b4c57

Date: 2026-12-30
Binary: `/tmp/bloodmail-product-f9b4c57`
SHA256 before/after: `f5482ce57639ca0f8f606a9a534e37ca70b7b36f773183beb2ee16fcbced3656`
Source HEAD: `f9b4c57c07ee4a7e87b0d005c671a0afc0245369`
Recording: `/home/ubuntu/screencasts/rec-402dfd07-0e2e-4ff6-a44f-a5396051cbb3/rec-402dfd07-0e2e-4ff6-a44f-a5396051cbb3-edited.mp4`
Screenshots: `/tmp/bloodmail-product-evidence/native/shots/`

Synthetic offline fixture data only. No real accounts, credentials, OAuth, network mail, or sends.

## Geometry note

The X11/VNC display is 2560x1920 physical pixels; computer screenshots/coordinates are 1024x768, a 2.5x downscale. `wmctrl` geometries below are physical X11 pixels. Literal screenshot-coordinate logical widths therefore use physical widths multiplied by 2.5. Exact logical 1280 would require a 3200px-wide window on a 2560px display, so only the clamped 2560px-wide viewport (1024 screenshot-coordinate logical px) could be captured. Converted-width evidence uses physical 1920 for logical 768 and physical 800 for logical 320. Additional breakpoint evidence was captured at wmctrl viewport widths 1280/768/320, which are the viewport units that drove the app's responsive breakpoints in prior matrices.

Result count: **46 PASS, 1 FAIL, 2 BLOCKED**.

| # | Action | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Verify binary before testing | Exact owner binary | SHA256 `f5482ce57639ca0f8f606a9a534e37ca70b7b36f773183beb2ee16fcbced3656` | PASS | `binary-sha-start.txt` |
| 2 | Verify binary after testing | Same hash | Same hash | PASS | `binary-sha-end.txt` |
| 3 | Verify source state | HEAD f9b4c57, no app drift | HEAD exact; `git status --short` empty | PASS | `git-head.txt`, `git-status.txt` |
| 4 | Preserve passive soaks | Two pre-existing soak processes undisturbed | Both original soak PIDs still running at end; windows were moved aside only | PASS | `process-end.txt` |
| 5 | Capture dense dark inbox | Dense product rows in true-black dark theme | Sender/avatar initial/subject/preview/date visible in true-black dark theme | PASS | `shots/after-dark-1280.png` |
| 6 | Capture dense light inbox | Same row structure in light theme | Dense rows rendered cleanly in light theme | PASS | `shots/after-light-1280.png` |
| 7 | Inspect row affordances | Avatar, subject, preview, date, star/attachment affordances | Affordances visible; attachment counts/icons shown where present | PASS | `shots/after-dark-1280.png` |
| 8 | Inspect unread/selected independence | Unread dot/bold remains distinguishable when selected | Blue unread dot and unread weight remained visible on selected row | PASS | `shots/keyboard-readstate-persist-return.png` |
| 9 | Press `u` on unread row | Toggles unread to read | Dot removed, unread count decreased, undo notice appeared | PASS | `shots/keyboard-u-marked-read.png` |
| 10 | Press `u` again | Toggles read to unread | Dot/bold unread state restored | PASS | `shots/keyboard-u-marked-unread.png` |
| 11 | Move selection away/back | Read/unread state persists | Sofia thread remained unread after Down+Up return | PASS | `shots/keyboard-readstate-persist-return.png` |
| 12 | Press `s` | Star toggles | Star first removed then restored with visible notices/state | PASS | `shots/keyboard-s-starred.png` |
| 13 | Press `e` | Archives with Undo notice | Conversation archived; visible Undo notice appeared | PASS | `shots/keyboard-e-archive-undo.png` |
| 14 | Click visible Undo carefully | Prior archived row restores | Batched archive+Undo restored Morgan; initial separate click timing was harness latency, not counted as app failure | PASS | `shots/keyboard-e-undo-restored.png` |
| 15 | Press Delete | Moves selected conversation to Trash safely | Trash notice appeared and row left inbox | PASS | `shots/keyboard-delete-trash.png` |
| 16 | Press Down/Up | Selection moves | Selection and reader moved to adjacent thread | PASS | `shots/keyboard-arrow-selection.png` |
| 17 | Press Down then Enter in compact list | Selection opens reader | Down selected `Scaled conversation 1`; Enter opened its reader | PASS | `shots/keyboard-down-enter-open.png` |
| 18 | Open More actions while unread | Read action label says Mark read | Visible menu showed `Mark read` and menu stayed readable | PASS | `shots/more-menu-mark-read-zoom.png` |
| 19 | Execute Mark read and reopen More | Label changes to Mark unread; menu closes after action | Menu action executed, notice appeared, reopened menu showed `Mark unread` | PASS | `shots/more-menu-mark-unread-zoom.png` |
| 20 | Exact logical 1280 responsive viewport | physical 3200 width | Impossible to capture fully on 2560px-wide display | BLOCKED | `geometry-physical2560-clamped-logical1024.txt` |
| 21 | Clamped wide viewport | Best available wide layout fits | physical 2560x800 captured; no overlap; wide text toolbar visible | PASS | `shots/responsive-logical1280-clamped-physical2560.png` |
| 22 | Logical 768 geometry | physical 1920 width | `Geometry: 1920x800` | PASS | `geometry-physical1920-logical768.txt` |
| 23 | Logical 768 reader/navigation | Fit and usable | Wide reader/text actions fit without overlap; More menu usable | PASS | `shots/responsive-logical768-physical1920-wide.png` |
| 24 | Logical 320 geometry | physical 800 width | `Geometry: 800x800` | PASS | `geometry-physical800-logical320.txt` |
| 25 | Logical 320 list/search | Navigation/search fit | Sidebar+list fit; `scaled` query accepted and results narrowed | PASS | `shots/responsive-logical320-physical800-list.png`, `shots/responsive-logical320-physical800-search.png` |
| 26 | Logical 320 reader/back | Reader opens and returns | Reader fit; Escape/back navigation returned to list | PASS | `shots/responsive-logical320-physical800-reader.png`, `shots/responsive-logical320-physical800-list.png` |
| 27 | Logical 320 composer | Composer fit without horizontal overflow | Composer fit inside window with all fields/actions visible | PASS | `shots/responsive-logical320-physical800-composer.png` |
| 28 | Logical 320 settings | Settings fit | Settings panel fit with controls visible | PASS | `shots/responsive-logical320-physical800-settings.png` |
| 29 | Physical/app-viewport 320 breakpoint | Narrow two-row chrome and icon rail usable | Full-width search row, list, reader, composer, settings all fit; no text spill | PASS | `shots/responsive-320-list-dark.png`, `shots/responsive-320-search-dark.png`, `shots/responsive-320-reader-dark.png`, `shots/responsive-320-composer-dark.png`, `shots/responsive-320-settings-dark.png` |
| 30 | Compose multiline body | Plain Enter inserts newline | Body visibly contained `line one` and `line two`; draft autosave notice appeared | PASS | `shots/composer-multiline-invalid.png` |
| 31 | Ctrl+Enter invalid recipient | Reject send and preserve draft | Composer stayed open; recipient validation remained; multiline draft preserved | PASS | `shots/composer-invalid-send-blocked.png` |
| 32 | Ctrl+Enter valid recipient | Demo send exactly once | Composer closed, Sent view opened, exactly `1 outgoing sent` evidence appeared | PASS | `shots/composer-valid-send-once.png` |
| 33 | Preview attachment | Safe local preview appears | Modal preview appeared with remote/external content blocked | PASS | `shots/attachment-preview-before-export.png` |
| 34 | Export attachment | Require explicit confirmation and write exact local bytes | Confirmation required; exported 261 bytes to `/tmp`, SHA256 `534f4aef2051eabc12b95e43c052a791f5f686a1a6edd608320d23875f1a8773` | PASS | `shots/attachment-export-confirmation.png`, `shots/attachment-exported-notice.png`, `export-evidence.txt` |
| 35 | Offline fixture state | Offline banner with Reconnect | Offline demo-mode banner and Reconnect visible at narrow width | PASS | `shots/offline-320-reconnect-banner.png` |
| 36 | Offline Reconnect | No fake success/progress | Retry scheduled notice appeared; offline banner persisted | PASS | `shots/offline-320-retry-no-fake-success.png` |
| 37 | Failed fixture state | Failure banner/error state visible | `Demo sync failure state` / `Sync failed` visible with Reconnect | PASS | `shots/failed-sync-banner.png` |
| 38 | Failed Reconnect | No fake success | Retry scheduled; failure state persisted | PASS | `shots/failed-sync-retry-no-fake-success.png` |
| 39 | No-results search | Empty state appears | `No results for this search` and clear action visible | PASS | `shots/empty-search-no-results.png` |
| 40 | High contrast representative interaction | Toggle works | High contrast changed to On and increased visual separation | PASS | `shots/accessibility-settings-controls.png` |
| 41 | Density representative interaction | Density control works | Density changed Comfortable to Compact; rows remained usable | PASS | `shots/accessibility-768-dark-hc-compact-zoom85.png` |
| 42 | Zoom representative interaction | Zoom control works | Zoom changed to 85%; layout remained contained | PASS | `shots/accessibility-768-dark-hc-compact-zoom85.png` |
| 43 | Load 50k fixture | Large fixture loads | Deterministic 50k fixture loaded; large inbox counts visible | PASS | `shots/vlist-50k-loaded.png` |
| 44 | Wheel scroll at 50k | Continuous rows, no duplicates/missing rows | Rows advanced continuously from 8 through 15 with no visible gaps/duplicates | PASS | `shots/vlist-50k-wheel-continuous.png` |
| 45 | Arrow navigation at 50k | Stable selection | Down moved selection from row 12 to row 13 and reader followed | PASS | `shots/vlist-50k-arrow-selection.png` |
| 46 | Search/clear/scroll at 50k | Exact search and continuous post-clear scrolling | `Scaled conversation 25000` found exactly; clearing restored continuous rows 25008–25014 | PASS | `shots/vlist-50k-search-exact.png`, `shots/vlist-50k-clear-scroll-continuous.png` |
| 47 | PageDown at 50k | Page through list | Reproducibly no visible movement after PageDown, including after clicking a row; no app binding was evident | FAIL | `shots/vlist-50k-pagedown-noop.png` |
| 48 | Account-level empty fixture state | Deterministic empty account state available | No obvious deterministic empty-account control found in settings; only search empty state was verified | BLOCKED | `shots/responsive-logical320-physical800-settings.png` |
| 49 | Settings/account/privacy surface | Settings and account/privacy information fit | Settings showed appearance, account/privacy, sync-state, and fixture-size controls | PASS | `shots/responsive-logical320-physical800-settings.png` |

## Defects / concerns

1. **FAIL — PageDown does not page the 50k thread list.** Wheel scrolling and arrows work, but PageDown reproducibly had no visible effect even after clicking a row. This appears to be missing key handling rather than VNC latency. If PageDown support is intended, this requires a code change.
2. **Visible Mark read/Mark unread wording:** the visible More-actions menu correctly changed `Mark read` to `Mark unread`. The dense reader toolbar itself is glyph-only at narrower widths and the very wide non-dense toolbar uses shorter `Read`/`Unread` text, so I did not claim direct visual Mark-read/Mark-unread toolbar text beyond the menu evidence.
3. **Width semantics:** exact logical 1280 in screenshot-coordinate units cannot fit on this 1024-coordinate-wide capture/display. I captured the clamped physical 2560 viewport and exact converted physical widths for logical 768/320, plus separate app-breakpoint evidence at wmctrl 320/768/1280.
4. One initial Undo click after archive did not restore because the click raced input/repaint latency; a carefully batched archive+Undo sequence did restore. I do not count the mistimed harness click as an app failure.

## Soak interference

The two pre-existing soak windows/processes were moved aside but never closed or disturbed. Both original soak PIDs remained alive at the end. They did not interfere with the test after being moved.
