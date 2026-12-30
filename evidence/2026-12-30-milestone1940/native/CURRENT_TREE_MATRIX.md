# Current working-tree native interaction matrix — cba9151

Date: 2026-12-30
Repo: `/home/ubuntu/repos/Mail`
Branch: `devin/20261229-virtualization-offline-core`
HEAD: `cba9151a956542c936336d0177777d477dbd2964`
Built with: `BLOOD_CC=/usr/bin/clang-19 blood build -o bloodmail`
Binary SHA256 before/after: `1d6f07a8fa33238f0ed2d0f775ff9dca5b22e765b54fdedfcaf194431209a2ae`
Recording: `/home/ubuntu/screencasts/rec-362def32-b442-4d0e-822c-71b847694462/rec-362def32-b442-4d0e-822c-71b847694462-edited.mp4`
Screenshots: `/tmp/bloodmail-current-evidence/native/shots/`

Synthetic deterministic fixtures only. No real accounts, credentials, OAuth, network mail, or sends. App-window crops are in `shots/*.png`; uncropped fullscreen captures are retained as `*-fullscreen.png` for audit.

Result count: **43 PASS, 0 FAIL, 0 BLOCKED**.

| # | Check | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Build current tree | Native binary builds with clang-19 | `blood build` succeeded | PASS | `binary-sha.txt` |
| 2 | Binary stability | Same hash before/after | `1d6f07a8fa33238f0ed2d0f775ff9dca5b22e765b54fdedfcaf194431209a2ae` both times | PASS | `binary-sha.txt`, `binary-sha-end.txt` |
| 3 | Working tree state | No source drift during testing | `git status --short` empty before/after | PASS | `git-status.txt`, `git-status-end.txt` |
| 4 | `blood check` | Pass | Passed | PASS | `blood-check.log` |
| 5 | `blood test` | Pass | 153/153 passed | PASS | `blood-test.log` |
| 6 | Dense dark 1280 inbox | Polished dense rows/thread reader | Sender/avatar/subject/preview/date/unread state rendered in true-black dark theme | PASS | `shots/001-dark-inbox.png` |
| 7 | Search to thread | Search narrows and opens/maintains thread | `calmer` narrowed to the design-review thread and reader remained coherent | PASS | `shots/002-search-thread.png` |
| 8 | Reply composer | Reply prefills recipient/subject/body | Ctrl+R opened Reply with Mina recipient and quoted body | PASS | `shots/028-reply-composer.png` |
| 9 | Reply All composer | Reply All prefills recipients/body | Ctrl+Shift+R opened Reply All with Mina in To and team in Cc | PASS | `shots/003-reply-all.png` |
| 10 | Reply All active-account exclusion | Active account not added to Cc | Zoom showed Mina in To, team in Cc, no `ada@bloodmail.dev` recipient | PASS | `shots/003-reply-all-recipients-zoom.png` |
| 11 | Forward composer | Forward opens with forwarded content | Ctrl+F opened Forward with `Fwd:` subject and quoted content | PASS | `shots/009-forward-invalid-validation.png` |
| 12 | Composer recipient validation | Invalid/missing recipient blocks send | Forward with no recipient displayed `Add at least one valid recipient email address` and disabled send | PASS | `shots/009-forward-invalid-validation.png` |
| 13 | Reply focus | Reply/Reply All focus body | Typing immediately entered body text without manually focusing the body | PASS | `shots/003-reply-all.png` |
| 14 | Mock send | Ctrl+Enter sends local demo exactly once | Reply-all closed, Sent opened, one outgoing sent item/count appeared, completion copy said nothing left device | PASS | `shots/004-mock-send.png` |
| 15 | Gmail-shaped uncertain outgoing state | Timeout after fixture write remains uncertain rather than sent/failed | Work-account send under failed fixture produced `1 outgoing uncertain` and `Demo send outcome uncertain...reconciling by operation id` | PASS | `shots/021-uncertain-outgoing.png` |
| 16 | Draft save | Draft saves locally | Forward draft saved with visible `Draft saved locally` notice | PASS | `shots/009-forward-invalid-validation.png` |
| 17 | Draft recovery after restart | Saved draft survives process restart | After kill/relaunch, draft remained in Drafts and contained `Draft recovery probe` | PASS | `shots/010-draft-recovered-after-restart.png` |
| 18 | Keyboard navigation | Down moves selection/reader | Down moved from design review to Morgan release checklist | PASS | `shots/005-keyboard-down.png` |
| 19 | Star action | `s` toggles star | Star action displayed `Conversation starred` and row affordance | PASS | `shots/006-star.png` |
| 20 | Star Undo | Visible Undo restores prior star state | Clicking Undo removed the just-added star without corrupting the row | PASS | `shots/006-star.png` |
| 21 | Read toggle | `u` toggles read state | `Marked conversation read` notice appeared and unread count changed | PASS | `shots/005-keyboard-down.png` |
| 22 | Archive + Undo | `e` archives and visible Undo restores | Morgan was archived then restored; final notice `Local action undone` | PASS | `shots/007-archive-undo-restored.png` |
| 23 | Label + Undo | Label action executes and Undo restores | Product label removal notice appeared; Undo restored Product count/state | PASS | `shots/008-label-undo-restored.png` |
| 24 | Attachment preview | Safe local preview opens | `sync-plan.pdf` preview displayed deterministic local-only copy and blocked remote/executable content warning | PASS | `shots/011-attachment-preview.png` |
| 25 | Attachment export validation | Explicit two-step export confirmation | Export required `Confirm local export`; exported 244 bytes to `/home/ubuntu/.bloodmail-exports/att-001-sync-plan.pdf` | PASS | `shots/012-attachment-export-confirm.png`, `shots/013-attachment-exported.png`, `export-evidence.txt` |
| 26 | Empty Fixture account | Truthful empty state | Empty account showed zero conversations with actionable switch/import copy and no stale reader | PASS | `shots/014-empty-account.png` |
| 27 | Unified account switching | Unified scope restores normal mail | Selecting Unified restored normal three-account unified list/reader | PASS | `shots/015-unified-restored.png` |
| 28 | Offline state | Offline banner and Reconnect | Offline banner appeared without pretending network access | PASS | `shots/018-offline.png` |
| 29 | Offline retry | No fake success/progress | Reconnect scheduled retry; offline banner persisted | PASS | `shots/019-offline-retry-no-fake-success.png` |
| 30 | Failed state | Error state visible/actionable | Demo sync failure banner appeared with local-data copy and Reconnect | PASS | `shots/020-failed-state.png` |
| 31 | Async refresh loading/Cancel affordance | Syncing state exposes real Cancel | 50k refresh showed `Refreshing deterministic demo data…` and a visible Cancel button | PASS | `shots/023-refresh-syncing-cancel-visible.png` |
| 32 | Cancel execution | Cancel stops unapplied generation | Direct native input produced `Fixture sync cancelled before applying a page`; computer-tool rapid-click misses were harness timing, not app failure | PASS | `shots/024-refresh-cancelled.png` |
| 33 | 50k fixture load | Large deterministic corpus loads | 50k fixture loaded; RSS sample 188188 KiB | PASS | `shots/022-50k-loaded.png`, `rss-50k-loaded.txt` |
| 34 | 50k continuous wheel scrolling | Continuous rows without gaps/duplicates | Wheel scrolling advanced continuously through ordered scaled rows | PASS | `shots/025-50k-wheel-continuous.png` |
| 35 | 50k exact search | Exact synthetic query finds correct row | `Scaled conversation 25000` produced exactly the matching thread | PASS | `shots/026-50k-search-exact.png` |
| 36 | Search clear at 50k | Clear restores continuous context | Clearing restored continuous rows 25000–25005 with selection stable | PASS | `shots/027-50k-clear-continuous.png` |
| 37 | Light 1280 inbox | Light theme parity | Dense light inbox/thread rendered cleanly | PASS | `shots/017-light-inbox.png` |
| 38 | 768 compact layout | Compact sidebar+list/reader navigation fits | 768 light compact list fit; Escape/back returned from reader to list | PASS | `shots/029-light-768.png` |
| 39 | 320 light narrow list/reader | Narrow layout wraps without horizontal spill | Icon rail/list and reader fit exact wmctrl 320 width; subject/body wrapped | PASS | `shots/030-light-320-list.png`, `shots/031-light-320-reader.png` |
| 40 | 320 dark composer | Composer fits narrow dark layout | Narrow dark composer remained inside exact 320 viewport with validation/actions visible | PASS | `shots/032-dark-320-composer.png` |
| 41 | Settings surface | Settings are real and fit | Appearance/density/contrast/zoom/account/privacy/sync controls visible, not placeholders | PASS | `shots/016-settings-dark.png` |
| 42 | Responsive geometry | Exact wmctrl widths achieved | 1280x800, 768x800, and 320x800 geometries verified | PASS | `geometry-1280.txt`, `geometry-768.txt`, `geometry-320.txt` |
| 43 | Composer synthetic attachment | Attachment affordance adds removable local synthetic attachment | Clicking `+ Synthetic attachment` added `demo-attachment-1.txt`, count `1 attached`, Remove action, and autosaved draft (supplemental capture after main recording stopped) | PASS | `shots/033-composer-synthetic-attachment.png` |

## Honest limitations

- The 50k source-index memory path was physically exercised and remained responsive at a 188188 KiB RSS sample, but this run did not include a same-source before/after memory baseline, so I do **not** claim a quantitative memory reduction.
- Focus was verified behaviorally for reply/reply-all body entry. A full Tab-order/focus-ring audit was not performed.
- Corrupt draft/state recovery was not retested in this round; ordinary draft persistence across process restart was verified.
- Computer-tool rapid Cancel clicks initially landed after the very fast refresh completed. Repeating with direct native X11 input proved the Cancel button itself works; this is harness timing, not an app defect.

## Defects requiring code changes

None confirmed.
