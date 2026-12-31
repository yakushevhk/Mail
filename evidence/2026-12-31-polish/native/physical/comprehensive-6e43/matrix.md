# BloodMail exact-final broad physical matrix

Source: `6e43d0c39f164dc4bf4693e04a9fc9c91278d091`
Binary: `/tmp/bloodmail`
SHA256: `597b968d848aa89e62f3bfda3a2f62b121e8332c851affd2ee5cbbd5cd203fa3`

Counts: **101 PASS / 0 FAIL / 2 BLOCKED** across 103 rows.

Rows 18 and 69 initially appeared as harness false negatives because screenshot-derived coordinates missed the small controls. Independent window-relative physical retests on the same exact binary passed both rows; the original screenshots and retest captures are preserved.

| # | Area | Check | Result | Evidence | Notes |
|---:|---|---|---|---|---|
| 1 | Identity | SHA256 verified before testing | **PASS** | `evidence/sha-before.txt` | 597b968d848aa89e62f3bfda3a2f62b121e8332c851affd2ee5cbbd5cd203fa3 |
| 2 | Identity | Exact source head recorded | **PASS** | `evidence/source-head.txt` | 6e43d0c39f164dc4bf4693e04a9fc9c91278d091 |
| 3 | Widths/themes | 320px dark full native window: no clipping/overflow, readable hierarchy | **PASS** | `shots/static-dark-320.png` |  |
| 4 | Widths/themes | 390px dark full native window: no clipping/overflow, readable hierarchy | **PASS** | `shots/static-dark-390.png` |  |
| 5 | Widths/themes | 768px dark full native window: no clipping/overflow, readable hierarchy | **PASS** | `shots/static-dark-768.png` |  |
| 6 | Widths/themes | 1280px dark full native window: no clipping/overflow, readable hierarchy | **PASS** | `shots/static-dark-1280.png` |  |
| 7 | Widths/themes | 1440px dark full native window: no clipping/overflow, readable hierarchy | **PASS** | `shots/static-dark-1440.png` |  |
| 8 | Widths/themes | 320px light full native window: no clipping/overflow, readable hierarchy | **PASS** | `shots/static-light-320.png` |  |
| 9 | Widths/themes | 390px light full native window: no clipping/overflow, readable hierarchy | **PASS** | `shots/static-light-390.png` |  |
| 10 | Widths/themes | 768px light full native window: no clipping/overflow, readable hierarchy | **PASS** | `shots/static-light-768.png` |  |
| 11 | Widths/themes | 1280px light full native window: no clipping/overflow, readable hierarchy | **PASS** | `shots/static-light-1280.png` |  |
| 12 | Widths/themes | 1440px light full native window: no clipping/overflow, readable hierarchy | **PASS** | `shots/static-light-1440.png` |  |
| 13 | Narrow | 320px single-pane inbox and one-line scanlines | **PASS** | `shots/workflow-narrow-inbox.png` |  |
| 14 | Narrow | Bottom navigation captions visible/reachable | **PASS** | `shots/workflow-narrow-menu-sheet.png` |  |
| 15 | Narrow | Open thread from narrow inbox | **PASS** | `shots/workflow-narrow-reader.png` |  |
| 16 | Narrow | Back returns to narrow list | **PASS** | `shots/workflow-narrow-back-list.png` |  |
| 17 | Narrow | Composer opens and recipient validation appears | **PASS** | `shots/workflow-narrow-composer-validation.png` |  |
| 18 | Narrow | Cc/Bcc toggle expands secondary recipient fields | **PASS** | `shots/retest-narrow-cc-bcc-window-relative.png` | Initial coordinate-driven clicks were a harness false negative. Independent window-relative physical retest on the same exact binary expanded Cc and Bcc at 320px. Original miss capture: `shots/workflow-narrow-composer-cc-bcc-retry2.png`. |
| 19 | Narrow | Composer synthetic attachment add/remove row | **PASS** | `shots/workflow-narrow-composer-attachment.png` |  |
| 20 | Narrow | Composer discard confirmation | **PASS** | `shots/workflow-narrow-discard-confirm.png` |  |
| 21 | Narrow | Menu/account sheet layout and actions visible | **PASS** | `shots/workflow-narrow-menu-sheet.png` |  |
| 22 | Narrow | Empty account narrow state | **PASS** | `shots/workflow-empty-account.png` |  |
| 23 | Desktop | 1280 three-pane initial layout | **PASS** | `shots/workflow-desktop-initial.png` |  |
| 24 | Desktop | Unread/read sender and subject hierarchy | **PASS** | `shots/workflow-desktop-initial.png` |  |
| 25 | Desktop | Long sender/subject controlled scanlines | **PASS** | `shots/workflow-desktop-initial.png` |  |
| 26 | Desktop | Unread badges and folder/account counts | **PASS** | `shots/workflow-desktop-initial.png` |  |
| 27 | Desktop | Row hover state | **PASS** | `shots/workflow-row-hover.png` |  |
| 28 | Desktop | Selected row and reader correspondence | **PASS** | `shots/workflow-desktop-initial.png` |  |
| 29 | Desktop | Checkbox multi-select enters bulk state | **PASS** | `shots/workflow-multi-select.png` |  |
| 30 | Desktop | Bulk Archive/Read/Star/Trash/Clear controls visible | **PASS** | `shots/workflow-multi-select.png` |  |
| 31 | Desktop | Inbox folder switching | **PASS** | `shots/workflow-account-switch.png` |  |
| 32 | Desktop | Sent folder shows locally queued/sent synthetic item | **PASS** | `shots/workflow-ctrlenter-sent-once.png` |  |
| 33 | Desktop | Drafts folder contains saved draft | **PASS** | `shots/workflow-draft-saved.png` |  |
| 34 | Desktop | Account switching changes account scope | **PASS** | `shots/workflow-account-switch.png` |  |
| 35 | Desktop | Unified inbox aggregates fixture accounts | **PASS** | `shots/workflow-desktop-initial.png` |  |
| 36 | Desktop | Empty account desktop state | **PASS** | `shots/workflow-empty-account-desktop.png` |  |
| 37 | Desktop | Short-height sidebar clips honestly rather than overlapping | **PASS** | `shots/workflow-short-sidebar.png` |  |
| 38 | Desktop | Short-height sidebar scroll reveals lower folder/account sections | **PASS** | `shots/workflow-short-sidebar-scrolled.png` |  |
| 39 | Desktop | Rail collapse/restore | **PASS** | `shots/workflow-sidebar-restored.png` |  |
| 40 | Search | Exact search finds design-review thread | **PASS** | `shots/workflow-search-exact.png` |  |
| 41 | Search | No-result search empty state | **PASS** | `shots/workflow-search-no-result.png` |  |
| 42 | Search | Clear search restores unfiltered list | **PASS** | `shots/workflow-search-cleared.png` |  |
| 43 | Search | Broad search returns multiple rows | **PASS** | `shots/workflow-search-broad-multiple.png` |  |
| 44 | Search | Selecting search result opens correct thread | **PASS** | `shots/workflow-search-result-open.png` |  |
| 45 | Search | Unread filter applies and shows check state | **PASS** | `shots/workflow-unread-filter.png` |  |
| 46 | Search | Sort toggle switches Newest/Oldest | **PASS** | `shots/workflow-sort-toggle.png` |  |
| 47 | Reader | Open thread reader content correct | **PASS** | `shots/workflow-desktop-initial.png` |  |
| 48 | Reader | Collapse conversation | **PASS** | `shots/workflow-conversation-collapsed.png` |  |
| 49 | Reader | Expand conversation | **PASS** | `shots/workflow-label-menu.png` |  |
| 50 | Reader | Reply composer prefill | **PASS** | `shots/workflow-reply-composer.png` |  |
| 51 | Reader | Reply-all composer prefill | **PASS** | `shots/workflow-replyall-composer.png` |  |
| 52 | Reader | Forward composer prefill | **PASS** | `shots/workflow-forward-composer.png` |  |
| 53 | Reader | Star and read toggles affect correct row | **PASS** | `shots/workflow-star-read-toggles.png` |  |
| 54 | Reader | Archive action offers Undo | **PASS** | `shots/workflow-archive-undo.png` |  |
| 55 | Reader | Undo restores archived thread | **PASS** | `shots/workflow-undo-restored.png` |  |
| 56 | Reader | Trash action offers Undo | **PASS** | `shots/workflow-trash-undo.png` |  |
| 57 | Reader | Trash Undo restores thread | **PASS** | `shots/workflow-trash-undo-restored.png` |  |
| 58 | Reader | Label action toggles Product label locally | **PASS** | `shots/workflow-label-menu.png` |  |
| 59 | Reader | More actions menu reachable | **PASS** | `shots/focused-more-menu.png` | Exact-final focused evidence copied into this matrix. |
| 60 | Attachments | Attachment rows/count visible | **PASS** | `shots/workflow-attachment-thread.png` |  |
| 61 | Attachments | Safe local preview opens without remote content | **PASS** | `shots/workflow-attachment-preview.png` |  |
| 62 | Attachments | Export requires explicit confirmation arm | **PASS** | `shots/workflow-attachment-export-armed.png` |  |
| 63 | Attachments | Confirmed export completes and writes local file | **PASS** | `shots/workflow-attachment-export-complete.png` |  |
| 64 | Composer | New-message composer opens | **PASS** | `shots/workflow-composer-invalid.png` |  |
| 65 | Composer | Invalid recipient keeps Send disabled with validation | **PASS** | `shots/workflow-composer-invalid.png` |  |
| 66 | Composer | Recipient, subject, and multiline body typing | **PASS** | `shots/workflow-composer-after-attachment-click.png` |  |
| 67 | Composer | Plain Enter creates a newline | **PASS** | `shots/workflow-composer-after-attachment-click.png` |  |
| 68 | Composer | Default-state synthetic attachment add | **PASS** | `shots/workflow-fresh-composer-attachment.png` |  |
| 69 | Composer | Attachment add in light/compact/high-contrast/115% zoom state | **PASS** | `shots/retest-attachment-combined-window-relative.png` | Initial coordinate-driven clicks were a harness false negative. Independent window-relative physical retest on the same exact binary added `demo-attachment-1.txt` in the combined state. Original miss capture: `shots/workflow-composer-after-attachment-click.png`. |
| 70 | Composer | Save draft locally | **PASS** | `shots/workflow-draft-saved.png` |  |
| 71 | Composer | Resume saved draft with recipient/subject/body intact | **PASS** | `shots/workflow-draft-resumed.png` |  |
| 72 | Composer | Discard confirmation is explicit | **PASS** | `shots/workflow-draft-discard-result.png` |  |
| 73 | Composer | Ctrl+Enter synthetic send exactly once | **PASS** | `shots/workflow-ctrlenter-sent-once.png` | One sent row/one outgoing item; nothing left the device. |
| 74 | Composer | Offline/failure-state send remains local and queued for retry | **PASS** | `shots/workflow-offline-send-queued-screen.png` |  |
| 75 | Settings | Settings opens and closes | **PASS** | `shots/workflow-settings-open.png` |  |
| 76 | Settings | Theme control changes System to Light | **PASS** | `shots/workflow-settings-toggled.png` |  |
| 77 | Settings | Density changes Comfortable to Compact | **PASS** | `shots/workflow-settings-toggled.png` |  |
| 78 | Settings | High contrast toggles on | **PASS** | `shots/workflow-settings-toggled.png` |  |
| 79 | Settings | Text zoom changes to 115% | **PASS** | `shots/workflow-settings-toggled.png` |  |
| 80 | Settings | True OS-theme following | **BLOCKED** | `shots/workflow-settings-open.png` | App truthfully reports Blood 0.0.26 exposes no OS theme query; only fallback behavior can be inspected. |
| 81 | Offline/error | Offline demo state visible in settings/top status | **PASS** | `shots/workflow-offline-setting.png` |  |
| 82 | Offline/error | Offline banner/local-only state with recovery action | **PASS** | `shots/workflow-offline-banner.png` |  |
| 83 | Offline/error | Sync failure state is truthful and non-destructive | **PASS** | `shots/workflow-sync-failed-setting.png` |  |
| 84 | Offline/error | Syncing/loading state visible | **PASS** | `shots/workflow-syncing-state.png` |  |
| 85 | Offline/error | Cancel during sync stops before applying a page | **PASS** | `shots/workflow-sync-cancel-rapid.png` |  |
| 86 | Offline/error | Completed sync reports local deterministic outcome | **PASS** | `shots/workflow-sync-completed.png` |  |
| 87 | MIME | Configured offline MIME fixture import succeeds | **PASS** | `shots/workflow-mime-import-success-screen.png` |  |
| 88 | Keyboard | Arrow Down moves thread selection | **PASS** | `shots/workflow-key-down.png` |  |
| 89 | Keyboard | PageDown pages the virtualized list | **PASS** | `shots/workflow-key-pagedown.png` |  |
| 90 | Keyboard | PageUp pages back | **PASS** | `shots/workflow-key-pageup.png` |  |
| 91 | Splitter | List/reader splitter drag changes geometry | **PASS** | `shots/workflow-splitter-after2.png` |  |
| 92 | Splitter | Splitter width persists to config | **PASS** | `evidence/splitter-width.txt` | list_width=480 |
| 93 | Regression | Composer click-through does not mutate background star/read | **PASS** | `shots/focused-composer-isolation.png` | Exact-final focused evidence at prior reproduction coordinates. |
| 94 | Regression | Narrow top and embedded sender metadata do not split tokens | **PASS** | `shots/focused-narrow-metadata.png` |  |
| 95 | Virtual labels | 50k Product count reflects virtual defaults | **PASS** | `shots/focused-product-virtual-filter.png` | 10000 total / 3334 unread in focused exact-final run. |
| 96 | Virtual labels | Product filter shows every-fifth scaled rows | **PASS** | `shots/focused-product-virtual-filter.png` |  |
| 97 | Virtual labels | Toggling row-zero Product affects only that row | **PASS** | `shots/focused-product-virtual-filter.png` |  |
| 98 | Virtual labels | Undo restores row-zero virtual Product label | **PASS** | `shots/focused-product-undo-restored.png` |  |
| 99 | Memo | Row 897 identity remains correct after memo reuse | **PASS** | `shots/focused-memo-row897.png` |  |
| 100 | Memo | Exact search opens scaled conversation 12345 | **PASS** | `shots/focused-exact-search-12345.png` |  |
| 101 | Accessibility | Visible control labels are readable in dark/light/compact states | **PASS** | `shots/workflow-settings-toggled.png` |  |
| 102 | Accessibility | External AT-SPI tree inspection | **BLOCKED** | `evidence/ats-note.txt` | Unavailable in this X11/VNC harness; visible labels and keyboard operation were tested instead. |
| 103 | Identity | SHA256 verified after testing | **PASS** | `evidence/sha-after.txt` |  |
