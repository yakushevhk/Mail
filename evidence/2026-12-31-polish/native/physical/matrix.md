# BloodMail polish/performance physical interaction matrix

Exact binary: `/tmp/bloodmail-polish-final`  
SHA256 verified before and after: `327ba0cacadfb80c6ede579094000cba5da369e45c2e64de9986e697a52fc774`  
Source checkout: `/home/ubuntu/repos/Mail` (not edited; no commits created)  
Environment: native Blood X11 on `DISPLAY :0`, isolated `BLOODMAIL_STATE`/`BLOODMAIL_CONFIG`; deterministic synthetic fixtures only. No real accounts, credentials, OAuth, network mail, external content, or real sends.

Evidence root: `shots/` in this directory  
Recording: `recording/physical-validation.mp4`

## Rows

| # | Area | Physical verification | Result | Evidence |
|---:|---|---|---|---|
| 1 | Binary identity | SHA256 exactly matched required value after testing | PASS | `evidence/final-sha.txt` |
| 2 | Isolation | App instances ran with isolated synthetic state/config env vars | PASS | process/env inspection; `evidence/processes-before-cleanup.txt` |
| 3 | Static width/theme | 320px dark full native window: no clipping/overflow/overlap; narrow layout intentional | PASS | `shots/static-dark-320.png` |
| 4 | Static width/theme | 390px dark full native window: layout readable, no overlap | PASS | `shots/static-dark-390.png` |
| 5 | Static width/theme | 768px dark full native window: toolbar/search/list hierarchy readable | PASS | `shots/static-dark-768.png` |
| 6 | Static width/theme | 1280px dark full native window: three-pane desktop layout readable | PASS | `shots/static-dark-1280.png` |
| 7 | Static width/theme | 1440px dark full native window: wide toolbar/search hierarchy readable | PASS | `shots/static-dark-1440.png` |
| 8 | Static width/theme | 320px light full native window: no clipping/overflow/overlap | PASS | `shots/static-light-320.png` |
| 9 | Static width/theme | 390px light full native window: layout readable, no overlap | PASS | `shots/static-light-390.png` |
| 10 | Static width/theme | 768px light full native window: toolbar/search/list hierarchy readable | PASS | `shots/static-light-768.png` |
| 11 | Static width/theme | 1280px light full native window: three-pane desktop layout readable | PASS | `shots/static-light-1280.png` |
| 12 | Static width/theme | 1440px light full native window: wide toolbar/search hierarchy readable | PASS | `shots/static-light-1440.png` |
| 13 | Width regression | At 320px subject/snippet scanlines remain controlled single-line ellipsized rows, not two-line wraps | PASS | `shots/static-dark-320.png`, `shots/static-light-320.png` |
| 14 | Width regression | Rail captions/icons remain visible and unclipped at narrow widths | PASS | `shots/static-dark-320.png`, `shots/static-light-390.png` |
| 15 | Width regression | Search placeholder/tooling does not overflow toolbar at 768/1280/1440 | PASS | `shots/static-dark-768.png`, `shots/static-dark-1280.png`, `shots/static-dark-1440.png` |
| 16 | Narrow/mobile | True single-pane inbox at 320px; reader is not simultaneously visible | PASS | `shots/workflow-033-narrow-inbox-singlepane.png` |
| 17 | Narrow/mobile | Bottom navigation captions Menu/New/Unread/Sync/Settings are present and reachable | PASS | `shots/workflow-033-narrow-inbox-singlepane.png` |
| 18 | Narrow/mobile | Opening a thread transitions to single-pane reader | PASS | `shots/workflow-034-narrow-reader.png` |
| 19 | Narrow/mobile | Back returns to the single-pane list | PASS | `shots/workflow-035-narrow-back-list.png` |
| 20 | Narrow/mobile | Narrow composer opens; validation and disabled Send demo button visible without clipping | PASS | `shots/workflow-036-narrow-composer-validation.png` |
| 21 | Narrow/mobile | Cc/Bcc expand in narrow composer without pushing Send offscreen | PASS | `shots/workflow-037-narrow-composer-cc-bcc.png` |
| 22 | Narrow/mobile | Adding a synthetic attachment in narrow composer keeps Send visible | PASS | `shots/workflow-038-narrow-composer-attachment-send.png` |
| 23 | Narrow/mobile | Narrow discard confirmation renders and Discard/Keep controls are reachable | PASS | `shots/workflow-039-narrow-discard-confirm.png` |
| 24 | Narrow/mobile | Menu sheet opens with folders and account rows; no clipped captions/actions observed | PASS | `shots/workflow-040-narrow-menu-sheet.png` |
| 25 | Narrow/mobile | Empty synthetic account switches to truthful empty state | PASS | `shots/workflow-041-empty-account.png` |
| 26 | Desktop structure | Desktop three-pane inbox renders after resize with list and reader | PASS | `shots/workflow-042-desktop-after-narrow.png` |
| 27 | Desktop selection | Inbox row selection opens corresponding reader content | PASS | `shots/workflow-043-folder-switch-inbox.png` |
| 28 | Desktop hover | Pointer hover visibly highlights an unselected row | PASS | `shots/workflow-060-hover-row.png` |
| 29 | Desktop states | Selected/unread/read visual hierarchy is distinguishable; unread rows use dot/bold weight | PASS | `shots/workflow-017-star-read-toggles.png` |
| 30 | Desktop scanlines | Long sender/subject/snippet text remains single-line controlled/ellipsized | PASS | `shots/workflow-017-star-read-toggles.png`, `shots/workflow-063-search-broad-multiple.png` |
| 31 | Desktop counts | Folder/account unread badges and counts render without clipping | PASS | `shots/workflow-017-star-read-toggles.png` |
| 32 | Density | Comfortable default scanline density remains readable; compact is opt-in through settings | PASS | `shots/workflow-028-settings-open.png`, `shots/workflow-029-settings-accessibility-toggled.png` |
| 33 | Multi-select | Row selection control opens multi-select action bar with count/actions | PASS | `shots/workflow-044-multiselect-bar.png` |
| 34 | Folder switching | Sent to Inbox folder switch updates list contents and selected thread | PASS | `shots/workflow-043-folder-switch-inbox.png` |
| 35 | Account switching | Unified account row switches account context and preserves unread counts | PASS | `shots/workflow-043-folder-switch-inbox.png` |
| 36 | Empty account | Empty account desktop state truthfully reports no fixture conversations | PASS | `shots/workflow-042-desktop-after-narrow.png` |
| 37 | Short sidebar | At 400px height sidebar content is initially clipped but scrolls rather than overlapping | PASS | `shots/workflow-067-short-sidebar.png`, `shots/workflow-068-short-sidebar-scrolled.png` |
| 38 | Short sidebar | Continued scrolling reaches Accounts section and account rows | PASS | `shots/workflow-070-short-sidebar-accounts-reached.png` |
| 39 | Rail | Rail captions Mail/Folders/Unread/Sync/Settings are visible | PASS | `shots/workflow-001-inbox-initial.png` |
| 40 | Rail folders | Folders rail action collapses sidebar | PASS | `shots/workflow-071-sidebar-collapsed.png` |
| 41 | Rail folders | Folders rail action restores sidebar | PASS | `shots/workflow-072-sidebar-restored.png` |
| 42 | Rail unread | Unread filter action filters list to unread rows and shows active state | PASS | `shots/workflow-065-unread-filter.png` |
| 43 | Rail refresh | Sync/refresh rail action enters Syncing and shows loading banner plus Cancel | PASS | `shots/workflow-076-rail-refresh-syncing.png` |
| 44 | Search | Exact typed search finds intended design thread | PASS | `shots/workflow-002-search-exact.png` |
| 45 | Search | No-result query shows truthful empty search state | PASS | `shots/workflow-003-search-no-result.png` |
| 46 | Search | Clearing search restores normal inbox list | PASS | `shots/workflow-004-search-cleared.png` |
| 47 | Search | Broad query `conversation` returns multiple rows | PASS | `shots/workflow-063-search-broad-multiple.png` |
| 48 | Search | Selecting first broad result opens the correct `Scaled conversation 0` thread | PASS | `shots/workflow-064-search-first-result-open.png` |
| 49 | Search/filter | Unread filter combines with search and reduces results to unread rows | PASS | `shots/workflow-065-unread-filter.png` |
| 50 | Sort | Newest/Oldest control toggles to Oldest and reverses scaled ordering | PASS | `shots/workflow-066-sort-toggle.png` |
| 51 | Reader | Opening attachment-bearing thread shows subject, sender hierarchy, body, attachment row | PASS | `shots/workflow-005-thread-attachment.png` |
| 52 | Reader | Attachment Preview opens local synthetic preview | PASS | `shots/workflow-006-attachment-preview.png` |
| 53 | Reader | Conversation collapse control collapses multi-message conversation | PASS | `shots/workflow-015-conversation-collapsed.png` |
| 54 | Reader | Conversation expand control restores messages | PASS | `shots/workflow-016-conversation-expanded.png` |
| 55 | Reader compose | Reply opens prefilled composer | PASS | `shots/workflow-008-reply-composer.png` |
| 56 | Reader compose | Reply-all opens prefilled composer | PASS | `shots/workflow-009-replyall-composer.png` |
| 57 | Reader compose | Reply-all excludes the user's own fixture address where appropriate | PASS | `shots/workflow-011-replyall-self-excluded.png` |
| 58 | Reader compose | Forward opens prefilled composer | PASS | `shots/workflow-010-forward-composer.png` |
| 59 | Reader actions | Star/unstar state changes visible row/toolbar state | PASS | `shots/workflow-017-star-read-toggles.png` |
| 60 | Reader actions | Read/unread toggle changes visible state | PASS | `shots/workflow-017-star-read-toggles.png` |
| 61 | Archive/undo | Archive action removes conversation and shows Undo affordance | PASS | `shots/workflow-018-archive-undo-visible.png` |
| 62 | Archive/undo | Undo restores archived conversation/local action | PASS | `shots/workflow-020-undo-restored.png` |
| 63 | Trash | Trash action moves selected conversation to Trash, updates count, and exposes Undo | PASS | `shots/workflow-074-trash-undo.png` |
| 64 | More menu | Reader More menu opens with Mark read/Label/Archive/MIME/Reconnect/Settings | PASS | `shots/workflow-058-more-menu.png` |
| 65 | More menu | Label action executes local fixture label change and exposes Undo | PASS | `shots/workflow-059-more-label-menu.png` |
| 66 | Attachment export | Export arms explicit confirmation rather than silently writing | PASS | `shots/workflow-013-attachment-export-armed.png` |
| 67 | Attachment export | Confirmed export completes and writes local synthetic file | PASS | `shots/workflow-014-attachment-export-result.png`; `evidence/att-001-sync-plan.pdf` |
| 68 | Composer validation | Empty/invalid recipient produces validation message and blocks send | PASS | `shots/workflow-021-compose-validation.png` |
| 69 | Composer validation | Invalid recipient keeps composer/draft rather than sending | PASS | `shots/workflow-022-compose-invalid-recipient.png` |
| 70 | Composer typing | Subject/body typing works; plain Enter creates newline (`Line one`/`Line two`) | PASS | `shots/workflow-023-compose-valid-multiline.png` |
| 71 | Composer attachment | Synthetic attachment can be added and autosave notice appears | PASS | `shots/workflow-024-compose-attachment-autosave.png` |
| 72 | Drafts | Save draft stores draft | PASS | `shots/workflow-025-draft-saved.png` |
| 73 | Drafts | Saved draft resumes with prior content | PASS | `shots/workflow-026-draft-resumed.png` |
| 74 | Composer send | Ctrl+Enter mock send completes exactly once into synthetic Sent, no real network send | PASS | `shots/workflow-027-mock-send-sent.png` |
| 75 | Settings | Settings opens over app with visible close control | PASS | `shots/workflow-028-settings-open.png` |
| 76 | Settings accessibility | Density, high contrast, and text zoom controls visibly change state | PASS | `shots/workflow-029-settings-accessibility-toggled.png` |
| 77 | Settings theme | Dark and light themes physically verified in separate exact-width native windows | PASS | `shots/static-dark-1280.png`, `shots/static-light-1280.png` |
| 78 | Settings fixture scale | Fixture size control cycles Core fixture to 10 threads and reloads deterministic fixture | PASS | `shots/workflow-057-fixture-scale-cycle.png` |
| 79 | Keyboard | Down arrow moves inbox selection and reader follows | PASS | `shots/workflow-045-keyboard-down.png` |
| 80 | Keyboard | PageDown moves selection through list page to later thread | PASS | `shots/workflow-046-keyboard-pagedown.png` |
| 81 | Error/offline | Offline state renders truthful local-fixture banner | PASS | `shots/workflow-030-settings-offline.png` |
| 82 | Error/failure | Demo sync failure state renders local-data-available banner | PASS | `shots/workflow-031-sync-failure-banner.png` |
| 83 | Retry | Reconnect/retry in offline/failure state is truthful and local-only | PASS | `shots/workflow-032-reconnect-offline-retry-truthful.png` |
| 84 | Loading | Syncing state renders `Refreshing deterministic demo data…` with Cancel | PASS | `shots/workflow-053-syncing-banner.png` |
| 85 | Cancel | Cancel stops pending fixture refresh and reports cancellation before applying page | PASS | `shots/workflow-054-cancelled-sync.png` |
| 86 | MIME error | Without configured MIME path, import reports exact unavailable path instead of crashing | PASS | `shots/workflow-055-mime-import.png` |
| 87 | MIME import | With `BLOODMAIL_MIME_FIXTURE` pointed at bundled synthetic EML, import succeeds offline | PASS | `shots/workflow-056-mime-import-success.png` |
| 88 | Splitter | Dragging list/reader separator changes pane geometry; handle is functional, not decorative | PASS | `shots/workflow-046-keyboard-pagedown.png` before, `shots/workflow-047-splitter-after-drag.png` after |
| 89 | System theme | True OS theme following cannot be physically validated because app truthfully reports Blood 0.0.26 exposes no OS theme query | BLOCKED | `shots/workflow-056-mime-import-success.png` |
| 90 | Accessibility tree | External AT-SPI/accessibility-label tree inspection was not available in this X11/VNC harness; visible text labels were physically inspected instead | BLOCKED | visible-label evidence across `shots/workflow-028-settings-open.png` and `shots/workflow-058-more-menu.png` |

## Counts

- PASS: 88
- FAIL: 0
- BLOCKED: 2
- Total rows: 90

## Notes

- The two BLOCKED rows are platform/harness introspection limitations, not observed application defects.
- Real Gmail/IMAP/SMTP/OAuth/network sends are intentionally absent and were not treated as defects.
- The unconfigured MIME import error is counted as a PASS because the app truthfully reports the missing fixture path; successful import was separately verified when the correct synthetic fixture path was configured.
- No source files, git state, or PR state were modified.
