# BloodMail redesign native interaction matrix

> Historical point-in-time Linux matrix for the first redesign round. It is superseded for current offline-polish status by [`validation-offline-polish-linux.md`](validation-offline-polish-linux.md).

Commit: `0dfbc5d76554fe1ed09c4d14f8ae146713393339`  
Binary: `/home/ubuntu/repos/Mail/bloodmail` built with `BLOOD_CC=/usr/bin/clang-19 ~/.local/bin/blood build -o bloodmail`  
Config: `BLOODMAIL_CONFIG=/tmp/bloodmail-matrix.prefs`  
OS/display: Linux X11/VNC, physical display 2560x1920; computer-tool coordinate space 1024x768 (2.5x scale).  
Primary maximized app viewport/window capture: 2560x1795 physical px. Compact capture: 900x1450 physical px (360x580 logical). Wide compact check: 2000x1450 physical px (800x580 logical).  
Data: deterministic demo/mock fixture only. No real mailbox, OAuth, secrets, network send, or personal data used.  
Automated validation at the time of the first matrix was 51/51. Automated validation after the December 30 hardening pass is 105/105 with zero lint findings.

Screenshot filenames below are the raw evidence manifest from the validation workstation. The full 179-file raw capture bundle is not committed to keep the public repository small; representative final native captures are committed under `../assets/`. The original recording path was local to the validation workstation.

## Defects / caveats found

1. FAIL: Recipient chips do not replace/clear the raw recipient text visually. Both manually typed recipients and prefilled reply recipients show the plain address and a chip for the same address stacked in the field. Evidence: `validation-workstation:/home/ubuntu/bloodmail-matrix/recipient_crops.png`, `146_reply_composer_ctrl_r.png`.
2. FAIL: Escape does not close the attachment preview. Evidence: `57_attachment_escape_result.png`; explicit close with x works in `58_attachment_preview_closed.png`.
3. FAIL: Escape does not close Settings. Evidence: `171_settings_escape_result.png`; explicit close with x works in `172_settings_closed_x.png`.
4. FAIL/visual: Settings and attachment preview overlays render at the upper-left rather than centered in the window. Evidence: `110_settings_dark_default.png`, `54_attachment_preview_modal.png`.
5. FAIL/visual: Notice bars render as full-width horizontal bands across the middle of the window, obscure list rows, and can remain stale long after the triggering action. Evidence: `54_attachment_preview_modal.png`, `138_fixture_10k_inbox_page1.png`, `171_settings_escape_result.png`.
6. FAIL/data presentation: Selecting the empty work account changes the account card and list, but mailbox counts still appear global/unified (for example Inbox 3 while the account-filtered list is empty). Evidence: `11_work_account_empty.png`.
7. BLOCKED: Cyrillic/Unicode typing could not be objectively judged. `xdotool type` produced mojibake and the computer-tool text injection produced no visible Cyrillic in the subject field, so this is an input-injection limitation rather than proven app behavior. Evidence: `96_composer_unicode_multiline_editing.png`.
8. Caveat: input/repaint lag of roughly 1-2 seconds remained in this VNC environment. Some very small hit targets required exact coordinates/retry after waiting. This environment behavior was not counted as an app failure unless the final state was wrong.
9. Behavior note: the custom multiline editor's Home/End move to document start/end, not line start/end. Backspace/Delete/arrows/Enter otherwise worked. Evidence: `validation-workstation:/home/ubuntu/bloodmail-matrix/body_editor_crop.png`.
10. Behavior note: at 800x580 logical the app still uses the three-pane layout; compact list/reader switching appears only at the much narrower tested width of 360x580 logical. Both layouts remained readable.

## Interaction matrix

| # | Action | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Fresh launch maximized | Dark three-pane inbox renders with no overlap | Rendered at 2560x1795 | PASS | `01_wide_dark_system_inbox_baseline.png` |
| 2 | Inspect launch chrome | Demo/offline-only state visible; no real account data | `DEMO - OFFLINE DATA` visible | PASS | `01_wide_dark_system_inbox_baseline.png` |
| 3 | Select Inbox | 5 conversations, 3 unread in core fixture | Correct list/count | PASS | `02_inbox_projection.png` |
| 4 | Select Starred | Initially starred Mina conversation shown | Correct | PASS | `03_starred_projection.png` |
| 5 | Select Sent | One deterministic sent conversation | Correct | PASS | `04_sent_projection.png` |
| 6 | Select Drafts | One deterministic draft conversation | Correct | PASS | `05_drafts_projection.png` |
| 7 | Select Archive | Empty state | Correct | PASS | `06_archive_empty.png` |
| 8 | Select Spam | Empty state | Correct | PASS | `07_spam_empty.png` |
| 9 | Select Trash | Empty state | Correct | PASS | `08_trash_empty.png` |
| 10 | Select Product label | Label projection shown | Correct fixture projection | PASS | `09_product_label.png` |
| 11 | Select Operations label | Label projection shown | Correct fixture projection | PASS | `10_operations_label.png` |
| 12 | Select work account | Account card/list switch to work account | Card and empty list switched | PASS | `11_work_account_empty.png` |
| 13 | Inspect counts in work account | Counts should be account-scoped | Counts remained global/unified beside empty list | FAIL | `11_work_account_empty.png` |
| 14 | Return to Unified inbox | Combined fixture restored | Restored | PASS | `12_unified_restored.png` |
| 15 | Collapse Mailboxes section | Section hides | Hid | PASS | `13_mailboxes_collapsed.png` |
| 16 | Expand Mailboxes section | Section returns | Returned | PASS | subsequent restored screenshots |
| 17 | Collapse Labels section | Section hides | Hid | PASS | `14_labels_collapsed.png` |
| 18 | Expand Labels section | Section returns | Returned | PASS | subsequent restored screenshots |
| 19 | Collapse sidebar | Icon rail remains | Correct compact rail | PASS | `161_sidebar_collapsed_final.png` |
| 20 | Expand sidebar | Full labels/account tree return | Returned using rail control | PASS | `162_sidebar_expanded_final.png` |
| 21 | Click Noah row | Noah selected in reader | Correct | PASS | `17_noah_selected_mouse.png` |
| 22 | Press Down | Selection moves Noah to Sofia | Correct | PASS | `18_down_selects_sofia.png` |
| 23 | Press Up | Selection moves Sofia to Noah | Correct | PASS | `19_up_selects_noah.png` |
| 24 | Toggle Unread on | Only unread threads shown | Correct | PASS | `20_unread_filter_on.png` |
| 25 | Toggle Unread off | Full inbox restored | Correct | PASS | `21_unread_filter_off.png` |
| 26 | Cycle sort Newest to Oldest | Row order changes | Changed | PASS | `22_sort_oldest.png` |
| 27 | Cycle sort Oldest to Priority | Priority ordering shown | Changed | PASS | `23_sort_priority.png` |
| 28 | Cycle sort Priority to Newest | Newest restored | Restored | PASS | `24_sort_newest_restored.png` |
| 29 | Drag splitter far left | List width clamps instead of collapsing/inverting | Clamped | PASS | `26b_split_left_clamp.png` |
| 30 | Drag splitter far right | List width clamps instead of consuming reader | Clamped | PASS | `27c_split_right_clamp.png` |
| 31 | Drag splitter toward middle | Custom intermediate width remains readable | Correct | PASS | `28c_split_middle.png` |
| 32 | Restart with `BLOODMAIL_CONFIG` | List width preference persists | `list_width=441` persisted and layout reused | PASS | `/tmp/bloodmail-matrix.prefs`, `113_inbox_light_after_restart_persisted.png` |
| 33 | Check Mina row circle | Row selected for bulk actions | Checked | PASS | `29_multiselect_two.png` |
| 34 | Check Noah row circle | Two rows selected | Checked | PASS | `29_multiselect_two.png` |
| 35 | Bulk Read | Unread state cleared with notice | Correct | PASS | `30_bulk_read_notice.png` |
| 36 | Bulk Star | Selected rows starred | Correct | PASS | `31_bulk_star_notice.png` |
| 37 | Bulk Archive | Rows leave Inbox; undo offered | Correct | PASS | `32_bulk_archive_undo_notice.png` |
| 38 | Click Undo after archive | Rows restored | Restored | PASS | `33_bulk_archive_undone.png` |
| 39 | Bulk Trash | Rows leave Inbox; undo offered | Correct | PASS | `34_bulk_trash_undo_notice.png` |
| 40 | Click Undo after trash | Rows restored | Restored | PASS | `35_bulk_trash_undone.png` |
| 41 | Uncheck single selected row | Bulk selection/bar clears | Cleared | PASS | `37_single_unchecked.png` |
| 42 | Search `metadata-only resync` | Body-only match surfaces | Noah surfaced | PASS | `38_search_body_only.png` |
| 43 | Click query chip x | Search clears and list restores | Restored | PASS | `39_search_chip_clear_restored.png` |
| 44 | Search `empty-states` | Attachment filename match surfaces Elena | Correct | PASS | `40_search_attachment_filename.png` |
| 45 | Click titlebar search x | Search clears | Restored | PASS | `41_titlebar_clear_restored.png` |
| 46 | Search impossible string | Zero-result empty state shown | Correct | PASS | `151_zero_results_retest.png` |
| 47 | Click zero-state Clear search | Inbox restored | Restored | PASS | `154_zero_results_cleared_by_empty_button.png` |
| 48 | Search participant `Mina` | Mina conversation surfaces | Correct | PASS | `155_search_participant_mina.png` |
| 49 | Search subject `Nightly` | GitHub conversation surfaces | Correct | PASS | `45_search_subject_nightly.png` |
| 50 | Search snippet/body `DirectWrite` | Sofia conversation surfaces | Correct | PASS | `46_search_snippet_directwrite.png` |
| 51 | Collapse conversation | Second message collapses | Correct | PASS | `49_conversation_collapsed.png` |
| 52 | Expand conversation | Both messages visible again | Correct | PASS | `50_conversation_expanded.png` |
| 53 | Apply Product label from reader | Label notice/state applied | Correct | PASS | `70_label_applied_correct.png` |
| 54 | Remove Product label from reader | Label removed | Correct | PASS | `71_label_removed_correct.png` |
| 55 | Open Elena | Two attachment cards shown | Correct | PASS | `53_elena_attachment_cards.png` |
| 56 | Click attachment Preview | Safe preview modal opens | Opened, but upper-left | PASS with visual defect | `54_attachment_preview_modal.png` |
| 57 | Click Download demo once | Confirmation arms; no download yet | Armed | PASS | `55_attachment_download_armed.png` |
| 58 | Click Download demo twice | Second step confirms local demo download | Confirmed | PASS | `56_attachment_download_confirmed.png` |
| 59 | Press Escape in preview | Preview should dismiss | Remained open | FAIL | `57_attachment_escape_result.png` |
| 60 | Click preview x | Preview closes | Closed | PASS | `58_attachment_preview_closed.png` |
| 61 | Star Elena in reader | Row/reader star changes without marking read | Correct | PASS | `81_elena_star_correct_final.png` |
| 62 | Mark Elena read | Unread clears while star remains | Correct | PASS | `82_elena_read_star_final.png` |
| 63 | Archive Sofia | Sofia leaves Inbox | Correct | PASS | `83_sofia_after_archive_correct_final.png` |
| 64 | Open Archive | Sofia present there | Correct | PASS | `84_archive_sofia_correct_final.png` |
| 65 | Trash GitHub | GitHub leaves Inbox | Correct | PASS | `85_github_after_trash_correct_final.png` |
| 66 | Open Trash | GitHub present there | Correct | PASS | `86_trash_github_correct_final.png` |
| 67 | Press Ctrl+N | New composer opens | Opened | PASS | `89_composer_open_ctrl_n.png` |
| 68 | Press Escape in clean composer | Composer closes without prompt | Closed | PASS | `90_composer_escape_clean.png` |
| 69 | Click Send with empty composer | Send blocked and validation shown | Disabled/inert with validation | PASS | `91_composer_empty_validation.png` |
| 70 | Type invalid recipient | Invalid red recipient/chip validation | Shown | PASS | `92_recipient_invalid_chip.png` |
| 71 | Type valid recipient | Valid chip replaces typed text cleanly | Chip appeared but raw text remained duplicated | FAIL | `validation-workstation:/home/ubuntu/bloodmail-matrix/recipient_crops.png` |
| 72 | Enter duplicate recipient | Duplicate validation shown | Duplicate warning appeared | PASS | `94_duplicate_recipient_validation.png` |
| 73 | Ctrl+A/BackSpace in recipient field | Bad recipient text clears | Cleared in Bcc field | PASS | `98_composer_corrected_fields.png` |
| 74 | Type Cyrillic/Unicode | Committed text should appear correctly | Could not inject reliably; blocked | BLOCKED | `96_composer_unicode_multiline_editing.png` |
| 75 | Type body then Backspace | Last character removed | Correct final text component | PASS | `validation-workstation:/home/ubuntu/bloodmail-matrix/body_editor_crop.png` |
| 76 | Left then Delete in body | Character at caret deleted | Correct final text component | PASS | `validation-workstation:/home/ubuntu/bloodmail-matrix/body_editor_crop.png` |
| 77 | Press Enter in body | Newline inserted | Newline inserted | PASS | `validation-workstation:/home/ubuntu/bloodmail-matrix/body_editor_crop.png` |
| 78 | Home/type then End/type | Caret moves to supported boundaries and inserts | Inserted at document start/end | PASS with behavior note | `validation-workstation:/home/ubuntu/bloodmail-matrix/body_editor_crop.png` |
| 79 | Wait after editing | Autosave notice/draft update occurs | `Draft autosaved locally` appeared | PASS | `97_composer_autosave_notice.png` |
| 80 | Add synthetic attachment | Attachment appears in composer | Appeared | PASS | `105_edit_draft_attachment_added.png` |
| 81 | Remove attachment | Composer returns to no attachments | Removed | PASS | `100_composer_attachment_removed.png` |
| 82 | Save draft manually | Draft appears in Drafts | Correct | PASS | `102_drafts_after_manual_save.png` |
| 83 | Click Edit draft | Composer repopulates draft recipient/body | Repopulated | PASS | `103_edit_draft_repopulated.png` |
| 84 | Close dirty composer | Keep/Discard confirmation appears | Appeared | PASS | `77_composer_dirty_confirm.png` |
| 85 | Keep editing | Composer remains with content | Remained | PASS | `78_composer_keep_editing.png` |
| 86 | Discard dirty composer | Composer closes without saving a new draft | Closed after confirmation | PASS | `160_after_toolbar_composer_tests.png` |
| 87 | Forward with no recipient | Send validation blocks missing recipient | Correct validation/disabled send | PASS | `159_forward_composer_toolbar.png` |
| 88 | Ctrl+Enter valid draft | Composer closes and send queued locally | Correct | PASS | `106_send_immediate_after_double_ctrl_enter.png` |
| 89 | Immediate second Ctrl+Enter | No double-send | Only `1 outgoing sent` | PASS | `validation-workstation:/home/ubuntu/bloodmail-matrix/sent_account_crop.png` |
| 90 | Wait for queue completion | Sent status/message appears locally without network | `Demo send completed locally` | PASS | `107_sent_after_queue_completes.png` |
| 91 | Open Sent after send | New message present with attachment | Correct | PASS | `107_sent_after_queue_completes.png` |
| 92 | Open Drafts after send | Edited draft not duplicated | Only original fixture draft remained | PASS | `109_drafts_after_send_no_duplicate.png` |
| 93 | Reader toolbar Reply | Reply composer prefilled | Correct, with recipient visual defect | PASS with defect note | `157_reply_composer_toolbar.png` |
| 94 | Reader toolbar Reply all | Reply-all composer prefilled | Correct, with recipient visual defect | PASS with defect note | `158_reply_all_composer_toolbar.png` |
| 95 | Reader toolbar Forward | Forward composer prefilled | Correct | PASS | `159_forward_composer_toolbar.png` |
| 96 | Ctrl+R | Reply composer opens | Correct | PASS | `146_reply_composer_ctrl_r.png` |
| 97 | Ctrl+Shift+R | Reply-all composer opens | Correct | PASS | `148_reply_all_composer_ctrl_shift_r.png` |
| 98 | Ctrl+F | Forward composer opens | Correct | PASS | `149_forward_composer_ctrl_f.png` |
| 99 | Escape dirty composer | Dirty confirmation appears before closing | Correct | PASS | `147_reply_escape_dirty_confirm.png` |
| 100 | Open Settings | Settings rows shown | Opened upper-left | PASS with visual defect | `110_settings_dark_default.png` |
| 101 | Escape in Settings | Settings should close | Remained open | FAIL | `171_settings_escape_result.png` |
| 102 | Settings x | Settings closes | Closed | PASS | `172_settings_closed_x.png` |
| 103 | Theme System to Light | Light theme applies | Applied | PASS | `112_inbox_light_theme.png` |
| 104 | Restart with light prefs | Light theme persists | Persisted | PASS | `113_inbox_light_after_restart_persisted.png` |
| 105 | Theme Light to Dark | Dark theme applies | Applied | PASS | `116_inbox_dark_explicit.png` |
| 106 | Theme Dark to System | Documented dark fallback applies | Dark fallback correct | PASS | `117_settings_theme_system_dark_fallback.png` |
| 107 | Density cycle 1 | Compact selected | Correct | PASS | `118_settings_density_cycle1.png` |
| 108 | Density cycle 2 | Roomy selected | Correct | PASS | `119_settings_density_cycle2.png` |
| 109 | Density cycle 3 | Comfortable restored | Correct | PASS | `120_settings_density_cycle3.png` |
| 110 | Sync state Syncing | Loading banner shown | Correct | PASS | `126_banner_syncing_loading.png` |
| 111 | Sync state Offline | Offline banner shown | Correct | PASS | `127_banner_offline.png` |
| 112 | Sync state Sync failed | Error banner shown | Correct | PASS | `128_banner_sync_failed_error.png` |
| 113 | Sync state Auth required | Auth-required banner shown | Correct | PASS | `125_banner_auth_required.png` |
| 114 | Restore Ready | Banner clears | Cleared | PASS | `129_sync_ready_no_banner.png` |
| 115 | Fixture scale 10 | 10 deterministic threads load | Correct | PASS | `130_fixture_scale_cycle1.png` |
| 116 | Fixture scale 100 | 100 deterministic threads load | Correct | PASS | `132_fixture_100_inbox.png` |
| 117 | Fixture scale 1k | 1k fixture loads and paginates | Correct | PASS | `134_fixture_1k_inbox_page1.png` |
| 118 | Click Next at 1k | Page 2 of 10 with next 100 rows | Correct | PASS | `135_fixture_1k_inbox_page2.png` |
| 119 | Click Previous | Page 1 restored | Correct | PASS | `136_fixture_1k_inbox_back_page1.png` |
| 120 | Fixture scale 10k | 10k fixture loads without crash; 91 inbox pages | Correct | PASS | `138_fixture_10k_inbox_page1.png` |
| 121 | Resize to 800x580 logical | Wide compact window remains readable | Three-pane readable; no compact switch | PASS with behavior note | `141_compact_800x580_inbox.png` |
| 122 | Resize to 360x580 logical | Compact list-only layout appears | Correct | PASS | `142_compact_360x580_list.png` |
| 123 | Select thread in compact | Reader replaces list | Correct | PASS | `143_compact_360x580_reader.png` |
| 124 | Click compact Back | List returns with selection intact | Correct | PASS | `144_compact_360x580_back_to_list.png` |
| 125 | Escape in compact reader | Reader returns to list | Correct | PASS | `166_compact_escape_to_list.png` |
| 126 | Enter on selected compact row | Reader reopens | Correct | PASS | `167_compact_enter_reopens_reader.png` |
| 127 | Restore maximized | Large layout returns balanced/readable | Correct at 2560x1795 | PASS | `145_maximized_after_compact.png` |
| 128 | Notice presentation | Notices should be transient/non-obscuring | Full-width mid-window stale notices persisted | FAIL | `171_settings_escape_result.png` |

## Required screenshot coverage index

- Inbox dark: `01_wide_dark_system_inbox_baseline.png` (2560x1795)
- Inbox light: `112_inbox_light_theme.png` (2560x1795)
- Unread/filter: `20_unread_filter_on.png`
- Thread/conversation: `48_mina_conversation_expanded.png`
- Collapsed conversation: `49_conversation_collapsed.png`
- Attachments: `53_elena_attachment_cards.png`
- Attachment preview: `54_attachment_preview_modal.png`
- Search results: `38_search_body_only.png`, `40_search_attachment_filename.png`, `155_search_participant_mina.png`
- Search no-results: `151_zero_results_retest.png`
- Composer/new: `89_composer_open_ctrl_n.png`
- Composer/draft: `102_drafts_after_manual_save.png`, `103_edit_draft_repopulated.png`
- Reply/reply-all/forward: `157_reply_composer_toolbar.png`, `158_reply_all_composer_toolbar.png`, `159_forward_composer_toolbar.png`
- Settings/account: `110_settings_dark_default.png`, `11_work_account_empty.png`
- Compact: `142_compact_360x580_list.png`, `143_compact_360x580_reader.png` (900x1450 physical)
- Wide compact/large: `141_compact_800x580_inbox.png` (2000x1450 physical), `145_maximized_after_compact.png` (2560x1795)
- Pagination/large fixture: `135_fixture_1k_inbox_page2.png`, `138_fixture_10k_inbox_page1.png`
- Final maximized state: `168_maximized_final_matrix_state.png` (2560x1795)


## Focused post-fix regression summary

After the initial matrix above, these defects were corrected and rechecked in the live native window at commit `21d1ca71f95c9996dccd6e27c70edc0477bf82e7`:

| Area | Result |
|---|---|
| Recipient chips replace completed typed text; reply/draft chips use tokens without duplication | PASS |
| Settings and attachment preview are centered | PASS |
| Escape closes Settings and attachment preview | PASS |
| Work-account unread/mailbox counts are account-scoped | PASS |
| Multiline editor Home/End operate within the current visual line | PASS |
| Draft autosave/recovery and send-idempotency paths remain deterministic | PASS |
| Notice expiry after 4.5 seconds and Undo while visible | PASS |
| Notice compact width | PASS in final live smoke capture; committed as `assets/linux-notice-toast.png` |


The complete final 53-row matrix is in [`validation-final-linux.md`](validation-final-linux.md).

## Continuous-virtualization final native matrix

The exact prior 128-check matrix was first re-run against unchanged `a6a283bea48be6b8a947b79ef54ae2bbae406e92` before this continuation; it reproduced the documented baseline rather than reusing stale statuses. After the virtualization/editing/MIME/lifecycle implementation, a fresh focused native matrix ran against commit `bbd85913e8d8dd185ee0c1a95351a82b0ef0cad6` with binary SHA256 `53951c63908bdb4edc7b5ed20ce96c904b0d4d5632e1cc622541683649e3ae05`.

That 53-check matrix produced **48 PASS, 2 FAIL, 2 BLOCKED, 1 UNSUPPORTED**. The two failures were real and were fixed rather than waived:

1. recovered drafts were discarded when startup replaced the corpus with `BLOODMAIL_FIXTURE=10000`;
2. malformed base64 MIME was imported as an empty message instead of producing an import error.

The fixes landed in `63bf9d1b7bd2ca3ca3d93995944e1943c7a1bc24`. A focused live retest of that exact code revision, binary SHA256 `6c0761195166b291b2024024c6e7547542f64471ab8fd6fff24bf40efc2b5160`, produced **4 PASS, 0 FAIL, 0 BLOCKED**:

| Final check | Result | Evidence |
|---|---|---|
| Corrupt primary state plus valid backup with `BLOODMAIL_FIXTURE=10000`; restart and edit recovered draft | PASS | `assets/linux-draft-recovery-10k.png` |
| Import `fixtures/mime/malformed.eml` | PASS — exact notice `MIME import blocked: Malformed base64 plain-text body`; no malformed message is searchable/selectable | `assets/linux-mime-malformed-blocked.png` |
| Import `fixtures/mime/multipart-safe.eml` | PASS — decoded subject/body and `mime-notes.txt` attachment render | `assets/linux-mime-safe-import-retest.png` |
| Continuous 10k virtual scrolling after startup-order fix | PASS — wheel scroll advances continuously and selected reader remains stable offscreen | `assets/linux-virtual-scroll-10k.png` |

The final application-code revision is `f827aa0cdc6b6adc57488c101372c96cbd69a53a` with native binary SHA256 `8aab04fdefeecbd6b914aee09dd74e82e5325a1c67c6c7bcdd5e0fffeb3661fd`. It adds stable thread-id scroll-anchor preservation, scrolls successful MIME imports to the selected imported conversation, removes the obsolete pagination facade, and enforces nested MIME part header bounds. Documentation/test-only commits after that revision do not change application code unless explicitly noted.

The full 53-check matrix was then run again against final application-code revision `f827aa0cdc6b6adc57488c101372c96cbd69a53a`, binary SHA256 `8aab04fdefeecbd6b914aee09dd74e82e5325a1c67c6c7bcdd5e0fffeb3661fd`. Final result: **50 PASS, 0 FAIL, 2 BLOCKED, 1 UNSUPPORTED**. All feasible failures found during validation were fixed before that final run. The complete row-level matrix is committed in [`validation-final-linux.md`](validation-final-linux.md). Remaining explicitly non-pass items are platform/instrumentation limits rather than known product defects:

| Area | Final status | Evidence/limit |
|---|---|---|
| Exact event-to-visible scroll latency decomposition | BLOCKED | VNC/computer harness has no correlated input/frame timestamps; immediate captures showed updated rows, but no millisecond paint claim is made |
| Exact render-node/allocation counters | UNSUPPORTED | Blood 0.0.26 exposes no public frame-node/allocation diagnostic to application code; bounded logical realized rows are regression-tested instead |
| Live IME/non-ASCII committed input | BLOCKED | available Linux VNC input injection cannot prove IME/non-ASCII committed input; composition/commit routing and Unicode editing logic are automated-tested but live IME is not claimed |
| macOS native runtime | BLOCKED | no macOS machine available |
| Windows native runtime | BLOCKED | no Windows machine available |
| Real Gmail/IMAP/OAuth/send | UNSUPPORTED by design | upstream TLS/cryptography remain unaudited; no network account access is enabled |

The automated validation for the prior final revision was `blood check` pass, `blood lint` zero findings, `blood test` 86/86 pass, `blood build` pass, and `blood bench` ten benchmark entry points. The December 30 hardening pass is reported in the new final section below with 105/105 tests and raw evidence. Performance raw results and soak methodology are in `docs/performance.md` and `scripts/`.


## December 30 hardening final validation

A targeted 42-row native matrix at `4f2b863` produced 38 PASS, 1 FAIL, 2 BLOCKED, and 1 UNSUPPORTED. The one FAIL was a real virtual-list anchor bug: search preservation used the first overscan row instead of the actual viewport anchor. It was fixed in `23828d2`; a focused live retest against that working-tree binary SHA256 `5cca39959eaad645084ef9ad9a33785e308ed8c9801b286508e05e5e806a909b` passed 6/6 rows. Final application commit `cdf367b07e6ccf37582caddee20fc259b82c49be` adds line-aware multipart parsing after parser hardening in `59e7d49` and composer Ctrl/Cmd+Enter routing in `ee00e0d`; final binary SHA256 is `0a9ede3367206c267bff32862c84de347238f28913e7008e1ee9a3f549032b3f`. A focused final-binary native smoke passed 8/8 rows, covering exact hash, line-aware MIME boundaries, malformed padding blocking, invalid and valid Ctrl+Enter behavior, plain-Enter newline preservation, and final-binary search anchoring; it is recorded separately rather than claiming a full-matrix rerun at that SHA. Final status: no known native product failures in the targeted matrix, with IME and exact input-to-paint decomposition still BLOCKED by platform/instrumentation limits and exact render-node/allocation counters UNSUPPORTED in Blood 0.0.26. The row-level final report is in [`validation-dec30-linux.md`](validation-dec30-linux.md); raw evidence is committed in `../evidence/2026-12-30-linux/`.
