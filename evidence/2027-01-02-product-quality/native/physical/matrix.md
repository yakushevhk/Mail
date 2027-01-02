# BloodMail product-quality physical interaction matrix

Exact application source: `6a5d367d118722f202e7e3777a875b5d8c7444e8`  
Exact tested binary: `/tmp/bloodmail-pq-final10`  
SHA256: `d7652e352a7d6b65e0d8cbad9d3afe798a7fc0bbff38b299a2593ddc8b09615b`  
Environment: native Blood X11 on `DISPLAY :0`, isolated `BLOODMAIL_CONFIG`/`BLOODMAIL_STATE`, deterministic synthetic fixtures only. No real accounts, credentials, OAuth, network mail, external content, or real sends.

Evidence root: `../shots/`; static exact-width pairs are in `../superseded-prefinal8/static-before/` and `../static-after/`. This round combines product-quality polish with per-frame cache optimization. Static differences are intentional and localized; exact final10 captures are authoritative. Interaction captures additionally prove recipient overflow, long Cyrillic/RTL search input, inline draft autosave, restart draft recovery, malformed MIME import errors, and realistic 100k/250k search on the exact binary.

## Rows

| # | Area | Physical verification | Result | Evidence |
|---:|---|---|---|---|
| 1 | Binary identity | Exact final binary hash was recorded for the tested binary | PASS | `../evidence/binary-sha256.txt` |
| 2 | Isolation | App instances used isolated synthetic config/state files | PASS | launch scripts/evidence; no production paths |
| 3 | Static width/theme | 320px dark exact native window: no unintended clipping/overlap | PASS | `../static-after/static-after-320-dark.png` |
| 4 | Static width/theme | 390px dark exact native window: compact layout readable | PASS | `../static-after/static-after-390-dark.png` |
| 5 | Static width/theme | 768px dark exact native window: toolbar/list hierarchy readable | PASS | `../static-after/static-after-768-dark.png` |
| 6 | Static width/theme | 1280px dark exact native window: three-pane hierarchy readable | PASS | `../static-after/static-after-1280-dark.png` |
| 7 | Static width/theme | 1440px dark exact native window: wide hierarchy readable | PASS | `../static-after/static-after-1440-dark.png` |
| 8 | Static width/theme | 320px light exact native window: no unintended clipping/overlap | PASS | `../static-after/static-after-320-light.png` |
| 9 | Static width/theme | 390px light exact native window: compact layout readable | PASS | `../static-after/static-after-390-light.png` |
| 10 | Static width/theme | 768px light exact native window: toolbar/list hierarchy readable | PASS | `../static-after/static-after-768-light.png` |
| 11 | Static width/theme | 1280px light exact native window: three-pane hierarchy readable | PASS | `../static-after/static-after-1280-light.png` |
| 12 | Static width/theme | 1440px light exact native window: wide hierarchy readable | PASS | `../static-after/static-after-1440-light.png` |
| 13 | Before/after | Round-start and final captures exist for the required 320/480/768/1280/1920 dark+light pairs; final also covers 390/1440. Pixel diffs and hashes are archived; the contaminated superseded pre-final8 768-light capture is excluded | PASS | `../superseded-prefinal8/static-before/`, `../static-after/`, `../evidence/static-diff-summary.txt` |
| 14 | Density | Message scanlines remain dense single-line controlled rows at narrow and desktop widths | PASS | static width evidence and `../shots/workflow-search-broad.png` |
| 15 | Navigation | Rail captions/icons remain visible and discoverable at narrow widths | PASS | `../static-after/static-after-320-dark.png` |
| 16 | Narrow/mobile | True single-pane inbox at 320px; reader is not simultaneously visible | PASS | `../shots/narrow-inbox.png` |
| 17 | Narrow/mobile | Bottom navigation Menu/New/Unread/Sync/Settings is present and reachable | PASS | `../shots/narrow-inbox.png` |
| 18 | Narrow/mobile | Opening a thread transitions to single-pane reader | PASS | `../shots/narrow-reader.png` |
| 19 | Narrow/mobile | Back returns to the single-pane list | PASS | `../shots/narrow-back-list.png` |
| 20 | Narrow/mobile | Narrow composer opens without clipping primary fields | PASS | `../shots/narrow-composer-open.png` |
| 21 | Narrow/mobile | Invalid/empty recipient validation blocks send visibly | PASS | `../shots/narrow-composer-validation.png` |
| 22 | Narrow/mobile | Cc/Bcc expansion remains inside the narrow composer | PASS | `../shots/narrow-composer-cc-bcc.png` |
| 23 | Narrow/mobile | Synthetic attachment row keeps composer controls reachable | PASS | `../shots/narrow-composer-attachment.png` |
| 24 | Narrow/mobile | Dirty composer close presents explicit discard confirmation | PASS | `../shots/narrow-composer-close-confirm.png` |
| 25 | Narrow/mobile | Activating Discard closes the dirty narrow composer, returns to the single-pane inbox, and does not leave the autosaved narrow draft in Drafts | PASS | `../shots/narrow-composer-close-confirm.png`, `../shots/narrow-composer-discarded.png`, `../shots/narrow-discard-drafts-scope.png` |
| 26 | Narrow/mobile | Menu sheet shows folders/accounts without clipped captions | PASS | `../shots/narrow-menu-sheet.png` |
| 27 | Narrow/mobile | Empty synthetic account is truthful in narrow layout with complete wrapped explanatory copy and no edge clipping | PASS | `../shots/narrow-empty-account.png` |
| 28 | Narrow/mobile | Narrow search accepts query and shows matching result state | PASS | `../shots/narrow-search.png` |
| 29 | Narrow/mobile | 390px inbox keeps bottom navigation and scanlines usable | PASS | `../shots/narrow390-inbox.png` |
| 30 | Narrow/mobile | 390px reader keeps message hierarchy readable | PASS | `../shots/narrow390-reader.png` |
| 31 | Desktop structure | Desktop three-pane inbox renders with rail, folders/accounts, list, reader | PASS | `../shots/workflow-desktop-initial.png` |
| 32 | Account switching | Personal account row selects personal synthetic account | PASS | `../shots/account-personal.png` |
| 33 | Account switching | Unified inbox row selects unified synthetic account after corrected coordinate verification | PASS | `../shots/account-unified.png` |
| 34 | Account switching | Work account row selects work synthetic account | PASS | `../shots/account-work.png` |
| 35 | Account switching | Empty account row switches to truthful empty account state with readable explanatory copy | PASS | `../shots/account-empty.png` |
| 36 | Folders | Inbox folder restores normal inbox scope | PASS | `../shots/folder-inbox-restored.png` |
| 37 | Folders | Starred folder selects starred scope | PASS | `../shots/folder-starred.png` |
| 38 | Folders | Sent folder selects sent scope | PASS | `../shots/folder-sent.png` |
| 39 | Folders | Drafts folder selects draft scope | PASS | `../shots/folder-drafts.png` |
| 40 | Folders | Archive folder selects archive scope and truthful empty state | PASS | `../shots/folder-archive.png` |
| 41 | Folders | Trash folder selects trash scope and truthful empty state | PASS | `../shots/folder-trash.png` |
| 42 | Rail | Folders rail action collapses sidebar | PASS | `../shots/rail-sidebar-collapsed.png` |
| 43 | Rail | Folders rail action restores sidebar | PASS | `../shots/rail-sidebar-restored.png` |
| 44 | Rail | Unread rail action enables unread filtering | PASS | `../shots/rail-unread-filter.png` |
| 45 | Loading | Sync rail action enters syncing state and shows local deterministic loading copy plus Cancel | PASS | `../shots/rail-refresh-syncing.png` |
| 46 | Cancel | Activating Cancel before completion stops fixture refresh and reports cancellation before applying a page | PASS | `../shots/rail-refresh-cancel.png` |
| 47 | Search | Exact typed search finds intended design thread | PASS | `../shots/workflow-search-exact.png` |
| 48 | Search | Selecting exact result opens correct reader content | PASS | `../shots/workflow-search-result-open.png` |
| 49 | Search | No-result query shows truthful empty search state | PASS | `../shots/workflow-search-no-result.png` |
| 50 | Search | Clearing search restores normal inbox | PASS | `../shots/workflow-search-cleared.png` |
| 51 | Search | Broad query returns multiple deterministic rows | PASS | `../shots/workflow-search-broad.png` |
| 52 | Search/filter | Unread filter combines with list state and reduces visible rows | PASS | `../shots/workflow-unread-filter.png` |
| 53 | Sort | Newest/Oldest control toggles ordering | PASS | `../shots/workflow-sort-toggle.png` |
| 54 | Reader | Attachment-bearing thread shows subject/sender/body/attachment hierarchy | PASS | `../shots/workflow-attachment-thread.png` |
| 55 | Reader | Attachment Preview opens local synthetic safe preview | PASS | `../shots/workflow-attachment-preview.png` |
| 56 | Attachment export | Export requires explicit user confirmation | PASS | `../shots/workflow-attachment-export-armed.png` |
| 57 | Attachment export | Confirmed export completes and writes the local deterministic sample file | PASS | `../shots/workflow-attachment-export-complete.png`, `../evidence/att-002-empty-states.sketch` |
| 58 | Reader | Conversation collapse control collapses multi-message conversation | PASS | `../shots/workflow-conversation-collapsed.png` |
| 59 | Reader | Conversation expand control restores messages | PASS | `../shots/workflow-conversation-expanded.png` |
| 60 | Reader compose | Reply opens prefilled composer | PASS | `../shots/workflow-reply-composer.png` |
| 61 | Reader compose | Reply-all opens prefilled composer | PASS | `../shots/workflow-replyall-composer.png` |
| 62 | Reader compose | Forward opens prefilled composer | PASS | `../shots/workflow-forward-composer.png` |
| 63 | Composer close | Dirty reply close produces explicit discard confirmation | PASS | `../shots/workflow-composer-close-confirm.png` |
| 64 | Reader actions | Star/unstar state changes visible row/toolbar state | PASS | `../shots/workflow-star-read-toggles.png` |
| 65 | Reader actions | Read/unread state changes visible row state | PASS | `../shots/workflow-star-read-toggles.png` |
| 66 | Archive | Archive action removes conversation and exposes Undo | PASS | `../shots/workflow-archive-undo.png` |
| 67 | Archive | Undo restores archived conversation/local state | PASS | `../shots/workflow-archive-undo-restored.png` |
| 68 | Trash | Trash action exposes Undo and updates scope state | PASS | `../shots/workflow-trash-undo.png` |
| 69 | Trash | Undo restores trashed conversation/local state | PASS | `../shots/workflow-trash-undo-restored.png` |
| 70 | Multi-select | Checkbox selection opens multi-select count/action bar | PASS | `../shots/workflow-multi-select.png` |
| 71 | More menu | Reader More menu exposes Mark read/Label/Archive/MIME/Reconnect/Settings | PASS | `../shots/workflow-more-menu.png` |
| 72 | Label | Label action executes local fixture label change with Undo affordance | PASS | `../shots/workflow-label-action.png` |
| 73 | Keyboard | Down moves inbox selection and reader follows | PASS | `../shots/workflow-key-down.png` |
| 74 | Keyboard | PageDown moves selection through the list page | PASS | `../shots/workflow-key-pagedown.png` |
| 75 | Keyboard | PageUp moves selection back upward | PASS | `../shots/workflow-key-pageup.png` |
| 76 | Splitter | Dragging list/reader separator changes pane geometry | PASS | `../shots/workflow-splitter-after.png` |
| 77 | Composer | Compose opens full usable desktop composer | PASS | `../shots/composer-open.png` |
| 78 | Composer validation | Invalid recipient produces validation and keeps send blocked | PASS | `../shots/composer-invalid-recipient.png` |
| 79 | Composer recipients | Valid recipient chip is visible/removable | PASS | `../shots/composer-valid-recipient-chip.png` |
| 80 | Composer typing | Multiline body accepts separate lines | PASS | `../shots/composer-multiline-body.png` |
| 81 | Composer attachment | Synthetic attachment can be added and autosave state appears | PASS | `../shots/composer-attachment.png` |
| 82 | Drafts | Save draft completes visibly | PASS | `../shots/composer-draft-saved.png` |
| 83 | Drafts | Draft appears in Drafts folder | PASS | `../shots/drafts-folder.png` |
| 84 | Drafts | Saved draft resumes with prior content | PASS | `../shots/draft-resumed.png` |
| 85 | Mock send | Ctrl+Enter synthetic send completes locally with no network send | PASS | `../shots/composer-send-demo.png` |
| 86 | Sent | Sent folder shows the locally completed synthetic item | PASS | `../shots/sent-folder-after-send.png` |
| 87 | Settings | Settings opens over app with visible close control | PASS | `../shots/settings-open.png` |
| 88 | Settings | Settings scrolls to lower sections without overlap | PASS | `../shots/settings-scrolled.png` |
| 89 | Theme | Dark theme selection physically verified | PASS | `../shots/settings-theme-dark.png` |
| 90 | Theme | Light theme selection physically verified | PASS | `../shots/settings-theme-light.png` |
| 91 | Accessibility | Density/high-contrast/text-zoom controls visibly change state | PASS | `../shots/settings-accessibility-toggled.png` |
| 92 | Offline | Offline state is truthful local-fixture copy without banner/action overlap | PASS | `../shots/settings-offline.png`, `../shots/offline-banner.png` |
| 93 | Failure | Demo sync failure state is concise truthful local-data copy without cramped wrapping beside Reconnect | PASS | `../shots/settings-failed.png`, `../shots/failure-banner.png` |
| 94 | Retry | Reconnect/retry in failure/offline state is local-only and truthful | PASS | `../shots/reconnect-failure-retry.png` |
| 95 | Loading | Settings-triggered sync shows deterministic loading state | PASS | `../shots/settings-syncing.png` |
| 96 | MIME | Embedded synthetic MIME fixture import succeeds without cwd-dependent external file input | PASS | `../shots/mime-import-embedded-success.png` |
| 97 | Fixture scale | Fixture scale control changes deterministic fixture scale | PASS | `../shots/fixture-scale-cycle.png` |
| 98 | Light theme | Light inbox remains readable after closing settings | PASS | `../shots/inbox-light-theme.png` |
| 99 | Long text | Long sender/subject/snippet rows remain controlled rather than overlapping | PASS | `../shots/workflow-search-broad.png` |
| 100 | Visual states | Selected/unread/read hierarchy is distinguishable | PASS | `../shots/workflow-star-read-toggles.png` |
| 101 | Remote content | Reader states remote images/external content are blocked in synthetic safe rendering | PASS | `../shots/workflow-attachment-thread.png` |
| 102 | Responsive 768 | 768px dark/light captures show coherent adaptive layout | PASS | `../static-after/static-after-768-dark.png`, `../static-after/static-after-768-light.png` |
| 103 | Responsive 1280 | 1280px dark/light captures show coherent desktop layout | PASS | `../static-after/static-after-1280-dark.png`, `../static-after/static-after-1280-light.png` |
| 104 | Responsive 1440 | 1440px dark/light captures show coherent wide layout | PASS | `../static-after/static-after-1440-dark.png`, `../static-after/static-after-1440-light.png` |
| 105 | System theme | True OS theme following cannot be physically validated because Blood 0.0.26 exposes no OS theme query; System remains documented Dark fallback | BLOCKED | `../shots/fixture-scale-cycle.png` |
| 106 | Accessibility tree | External AT-SPI/accessibility-tree inspection unavailable in this X11/VNC harness; internal Blood semantic-tree regression passes, visible labels/focus were physically inspected, but platform screen-reader interoperability remains unproven | BLOCKED | `../evidence/semantic-tree-test.txt` |
| 107 | Frame timing | Exact compositor scanout/frame-present timing remains unavailable; input-to-present tracer and X11 capture are upper-bound proxies only | BLOCKED | performance raw reports |
| 108 | Responsive 1920 | 1920px dark/light captures show coherent wide desktop layout without clipping/overlap | PASS | `../static-after/static-after-1920-dark.png`, `../static-after/static-after-1920-light.png` |
| 109 | Static regression | All 14 exact final10 width/theme captures at 320/390/480/768/1280/1440/1920 dark+light are present with SHA256 hashes; manual inspection found no unintended horizontal clipping, overlap, or cropped primary controls | PASS | `../evidence/static-after-sha256.txt`, `../evidence/static-diff-summary.txt` |
| 110 | Virtual scroll | Exact-current 1k initial and PageDown virtual list states fill the viewport | PASS | `../shots/virtual-1k-initial.png`, `../shots/virtual-1k-pagedown.png` |
| 111 | Virtual scroll | Deep scrolling and PageUp retain filled rows without a blank bottom | PASS | `../shots/virtual-1k-deep.png`, `../shots/virtual-1k-pageup.png` |
| 112 | Virtual search | Exact generated-subject search after scrolling preserves correct result state | PASS | `../shots/virtual-1k-search.png` |
| 113 | Virtual search | Opening the exact search result after scrolling shows the intended conversation | PASS | `../shots/virtual-1k-search-open.png` |
| 114 | Realistic indexed search | 100k mixed realistic positive owner query opens the matching result with correct subject/sender/body reader content after physical typing | PASS | `../shots/realistic-100k-positive-search.png` |
| 115 | Compact multi-select | 1280px middle-pane bulk action labels Archive/Read/Star/Trash/Clear are complete, stacked, non-overlapping, and not cropped | PASS | `../shots/ux-bulk-actions-desktop.png` |
| 116 | Compact multi-select responsive | 320px bulk actions remain complete and usable in the single-pane layout | PASS | `../shots/ux-bulk-actions-320.png` |
| 117 | Keyboard focus | Tab focus is visibly rendered on custom row/action controls rather than relying on hover color alone | PASS | `../shots/ux-focus-action.png`, `../shots/ux-focus-action-crop3x.png`, `../shots/ux-focus-thread-row.png`, `../shots/ux-focus-thread-row-crop3x.png` |
| 118 | Keyboard activation | Enter and Space activate the focused thread row in multi-pane layout and update the reader to that row | PASS | `../shots/ux-enter-activates-focused-row.png`, `../shots/ux-space-activates-focused-row.png` |
| 119 | Responsive search | Search accepts typed input without cropped/overlapping chrome at 320px, 480px, and 768px | PASS | `../shots/ux-search-320.png`, `../shots/ux-search-480.png`, `../shots/ux-search-768.png` |
| 120 | Responsive search | Search accepts typed input without cropped/overlapping chrome at 1280px and 1920px | PASS | `../shots/ux-search-1280.png`, `../shots/ux-search-1920.png` |
| 121 | Responsive compose | Composer opens with usable primary fields/actions at 320px, 480px, and 768px | PASS | `../shots/ux-compose-320.png`, `../shots/ux-compose-480.png`, `../shots/ux-compose-768.png` |
| 122 | Responsive compose | Composer opens with usable primary fields/actions at 1280px and 1920px | PASS | `../shots/ux-compose-1280.png`, `../shots/ux-compose-1920.png` |
| 123 | Large corpus search | 250k mixed realistic positive owner query opens the matching result with correct subject/sender/body reader content after physical typing | PASS | `../shots/realistic-250k-positive-search.png` |
| 124 | Draft recovery | Autosaved draft survives process restart and appears in Drafts | PASS | `../shots/draft-recovery-before-restart.png`, `../shots/draft-recovery-drafts-after-restart.png` |
| 125 | Draft recovery | Restarted draft resumes with prior recipient/subject/body content | PASS | `../shots/draft-recovery-resumed-after-restart.png` |
| 126 | Attachment/MIME error | Checked-in malformed synthetic MIME fixture is rejected with truthful visible error rather than partial import | PASS | `../shots/mime-import-malformed-error.png` |
| 127 | Responsive overflow | Long mixed ASCII/Cyrillic/Arabic search remains controlled at 320/480/768/1280 without horizontal clipping | PASS | `../shots/final-long-search-320.png`, `../shots/final-long-search-480.png`, `../shots/final-long-search-768.png`, `../shots/final-long-search-1280.png` |
| 128 | Responsive recipients | Long mixed ASCII/Cyrillic/RTL recipient chips remain complete/removable at 320/480/768/1280 | PASS | `../shots/final-recipient-overflow-320.png`, `../shots/final-recipient-overflow-480.png`, `../shots/final-recipient-overflow-768.png`, `../shots/final-recipient-overflow-1280.png` |
| 129 | Onboarding | Real-account onboarding cannot be physically validated because production Gmail/IMAP/SMTP/OAuth transport is intentionally fail-closed; deterministic fixture onboarding/account copy is visible instead | BLOCKED | `../static-after/static-after-1280-dark.png` |

| 130 | Responsive 480 | 480px dark/light static captures show coherent compact layout without clipping/overlap | PASS | `../static-after/static-after-480-dark.png`, `../static-after/static-after-480-light.png` |

| 131 | Sidebar footer density | 768px initial sidebar shows all deterministic account rows plus complete fixture/local-demo/no-live-mailbox footer copy without mid-glyph clipping | PASS | `../static-after/static-after-768-dark.png`, `../static-after/static-after-768-light.png` |

## Counts

- PASS: 127
- FAIL: 0
- PENDING: 0
- BLOCKED: 4
- Total rows: 131

## Notes

- No BLOCKED row is counted as PASS.
- Rows 105, 106, 107, and 129 are harness/platform limitations, not hidden passes.
- Real Gmail/IMAP/SMTP/OAuth/network sends are intentionally absent and are not treated as defects.
- All final10 driver stages completed with rc=0. After manual inspection, two coordinate-only harness corrections were rerun successfully for Trash-folder and resumed-draft evidence; raw output and rerun notes are `../evidence/physical-run.log`, evidence validation is `../evidence/matrix-check.txt`, and capture hashes are `../evidence/shots-sha256.txt`.
- Static round-start/final and immediate pre-final8/final pixel counts are archived in `../evidence/static-diff-summary.txt`. The contaminated superseded pre-final8 768-light capture is excluded; exact final10 static captures are the authoritative final visual atlas.
