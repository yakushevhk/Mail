# BloodMail final patched-build native interaction matrix

Date: 2026-12-30
Branch HEAD: `ac240adab30ed64b9813be5ca4b11c9f402c970f`
Application/runtime commit under test: `7452509` (`Preserve explicit sync states and harden corrupt state recovery`); the later `ac240ad` is workflow-only per the handoff.
Binary: `/home/ubuntu/repos/Mail/bloodmail`
Expected/actual SHA256 at start and end: `4abd3772aa838d1397125fe7b95ab74ea9cba12121838fa8723b25a070b6a700`
Hash evidence: `binary-sha-start.txt`, `binary-sha-end.txt`, `binary-sha-final-after-all.txt`
Source-drift evidence: `git-status-start.txt`, `git-status-end.txt` — only pre-existing docs modifications (`README.md`, `docs/architecture.md`, `docs/development.md`, `docs/security.md`); no application-code drift observed.
Recording: `session recording attachment (not committed; see validation report)`
Screenshots: `shots/`

Isolation: synthetic deterministic fixtures only; `BLOODMAIL_CONFIG=/tmp/bloodmail-final.prefs`, `BLOODMAIL_STATE=/tmp/bloodmail-final.state`, MIME fixture `/tmp/bloodmail-dec30-validation/boundary-inline.eml`, export target `exported-notes.txt`. No real accounts, credentials, OAuth, network mail, or real sends were used.

Result count: **55 PASS, 0 FAIL, 0 BLOCKED, 1 UNSUPPORTED** across the rows below.

VNC note: input/repaint sometimes lagged by roughly 1–2 seconds. I waited for repaint and re-captured before classifying results. One late supplemental Ctrl+Enter keypress during the 100k/offline-send setup did not appear to reach the composer; the already-recorded valid Ctrl+Enter send had passed at the normal fixture, and the supplemental offline send was completed through the visible Send button.

| # | Check | Result | Evidence / notes |
|---:|---|---|---|
| 1 | Exact binary hash at launch | PASS | `binary-sha-start.txt` = expected `4abd3772aa838d1397125fe7b95ab74ea9cba12121838fa8723b25a070b6a700` |
| 2 | Exact binary hash after all testing | PASS | `binary-sha-final-after-all.txt` = same hash |
| 3 | Source revision/drift gate | PASS | HEAD exactly `ac240adab30ed64b9813be5ca4b11c9f402c970f`; status only pre-existing docs modifications. No stop condition triggered. |
| 4 | Default launch renders without overlap and no pagination controls | PASS | `shots/001_unified_inbox_threaded_reader.png` |
| 5 | Unified inbox plus threaded reader | PASS | `shots/001_unified_inbox_threaded_reader.png`; two-message design conversation visible |
| 6 | Work-account switching/scoping | PASS | `shots/002_work_account_scope.png` |
| 7 | Personal-account switching/scoping | PASS | `shots/003_personal_account_scope.png` |
| 8 | Unread folder/filter | PASS | `shots/004_unread_filter.png` |
| 9 | Row-targeted star action exposes visible Undo | PASS | `shots/005_row_star_undo_visible.png` |
| 10 | Actual visible Undo click restores starred state | PASS | `shots/006_undo_restored_star.png`; notice `Local action undone`, Starred count returned to 2. This was clicked while the 6.5s notice was visible. |
| 11 | Single mark-read action | PASS | `shots/007_mark_read_action.png` |
| 12 | Single custom-label action | PASS | `shots/008_product_label_removed.png`; Product label removed from design thread |
| 13 | Single archive action | PASS | `shots/009_archive_action_inbox.png` |
| 14 | Archive folder scope | PASS | `shots/010_archive_folder.png` |
| 15 | Single trash action | PASS | `shots/011_trash_action_inbox.png` |
| 16 | Trash folder scope | PASS | `shots/012_trash_folder.png` |
| 17 | Starred/flag folder scope | PASS | `shots/013_starred_folder.png` |
| 18 | Search results in continuous list | PASS | `shots/014_search_results.png` |
| 19 | Search no-results state | PASS | `shots/015_search_no_results.png` |
| 20 | Clear search restores continuous inbox | PASS | `shots/016_clear_search_restored.png` |
| 21 | Bulk select multiple rows | PASS | `shots/017_bulk_two_selected.png`; two rows selected and bulk action bar visible |
| 22 | Explicit Clear selection | PASS | `shots/018_clear_selection.png`; selection cleared without archiving/trashing rows |
| 23 | Boundary-inline MIME import succeeds | PASS | `shots/019_mime_import_boundary.png`; subject `Boundary text regression`, body preserved around literal boundary text |
| 24 | Attachment preview | PASS | `shots/020_attachment_preview.png`; decoded local fixture content visible |
| 25 | Explicit export confirmation | PASS | `shots/022_export_confirm_armed.png`; `Confirm local export` armed state visible before confirmation |
| 26 | Exact exported attachment bytes | PASS | `shots/021_attachment_exported_notice.png`, `export-evidence.txt`; exactly 15 bytes `attachment body`, SHA256 `baebb75e3b75608ff9c4483c5c93ae00b989a63378a9d0831fecc26f8c75f90e` |
| 27 | Compose new message | PASS | `shots/023_compose_new.png` |
| 28 | Invalid recipient Ctrl+Enter blocked and does not insert newline | PASS | `shots/024_invalid_composer_before_ctrlenter.png`, `shots/025_invalid_ctrlenter_blocked.png`; composer stayed open, validation remained, body remained one-line `abc` |
| 29 | Valid Ctrl+Enter demo send exactly once | PASS | `shots/026_valid_ctrlenter_sent_once.png`; one new outgoing sent/account evidence, completion notice says nothing left device |
| 30 | Plain Enter still inserts newline | PASS | `shots/027_plain_enter_newline_autosave.png`; body visibly `a` newline `b` |
| 31 | Draft autosave | PASS | `shots/027_plain_enter_newline_autosave.png`; `Draft autosaved locally` toast |
| 32 | Abrupt-kill draft recovery | PASS | `shots/028_drafts_folder_after_kill.png`, `shots/029_recovered_draft_body.png`; recovered `(No subject)` draft body `a`/`b` |
| 33 | Corrupt-primary valid-backup recovery | PASS | `shots/030_corrupt_primary_backup_recovery.png`, `draft-state-evidence.txt` |
| 34 | Corrupt primary self-heals on next valid write | PASS | `shots/031_edit_recovered_draft_autosave.png`, `draft-state-evidence.txt`; primary rewritten valid with body hex `610a6263` |
| 35 | Reply composer prefill | PASS | `shots/032_reply_composer.png` |
| 36 | Reply-all composer prefill | PASS | `shots/033_reply_all_composer.png`; Cc prefill visible |
| 37 | Forward composer prefill | PASS | `shots/034_forward_composer.png` |
| 38 | Offline sync state survives refresh; no fake completion | PASS | `shots/035_offline_state_before_refresh.png`, `shots/036_offline_retry_no_fake_complete.png`; notice `Fixture sync offline; retry in 33s`, status remains Offline |
| 39 | Sync-failed state survives refresh; no fake completion | PASS | `shots/037_sync_failed_retry_preserved.png`; status remains `Sync failed`, retry notice only |
| 40 | Auth-required state survives refresh; no fabricated IMAP progress | PASS | `shots/038_auth_required_retry_preserved.png`; status remains `Auth required`, retry notice only |
| 41 | Offline demo send retry/error state | PASS | `shots/054_offline_send_retry_queued.png`; one outgoing queued with retry in 30s, not claimed sent. Supplemental capture after the main recording had been stopped. |
| 42 | Settings account/privacy rows | PASS | `shots/039_settings_accounts_rows.png` |
| 43 | Settings shortcuts and diagnostics | PASS | `shots/043_settings_shortcuts_diagnostics.png`; provider boundary/diagnostics visible |
| 44 | Light theme | PASS | `shots/040_light_theme_settings.png` |
| 45 | Dark theme parity | PASS | `shots/042_dark_highcontrast_zoom130_compact.png` |
| 46 | High contrast control causes visible change | PASS | `shots/041_light_highcontrast_zoom130_compact.png`, `shots/042_dark_highcontrast_zoom130_compact.png` |
| 47 | Text zoom through 130% | PASS | same screenshots; Text zoom `130%` visible and row/reader metrics changed |
| 48 | Compact density | PASS | same screenshots; Density `Compact` visible and rows remained legible without overlap |
| 49 | Accessibility/display preferences persist across restart | PASS | `final.prefs` contains v3 dark/compact/high_contrast/zoom=130; post-restart fixture screenshots retain those metrics |
| 50 | Small-window compact layout | PASS | `shots/044_small_window_compact_layout.png`; narrow window remained usable without overlap |
| 51 | 1k fixture continuous wheel scrolling | PASS | `shots/045_fixture_1k_top.png`, `shots/046_fixture_1k_wheel_continuous.png`; rows advanced continuously without duplicates |
| 52 | 1k keyboard navigation | PASS | `shots/047_fixture_1k_keyboard_down.png`; Down selected conversation 1 and scrolled it into view |
| 53 | 50k fixture continuous wheel scrolling | PASS | `shots/048_fixture_50k_top.png`, `shots/049_fixture_50k_wheel_continuous.png`; rows advanced continuously at 50k scale |
| 54 | 50k keyboard navigation | PASS | `shots/050_fixture_50k_keyboard_down.png` |
| 55 | 100k fixture continuous wheel scrolling and keyboard navigation | PASS | `shots/051_fixture_100k_top.png`, `shots/052_fixture_100k_wheel_continuous.png`, `shots/053_fixture_100k_keyboard_down.png` |
| 56 | Separate black-white theme beyond Light/Dark/System | UNSUPPORTED | No separate black-white theme control exists in this build; settings expose only System/Light/Dark. Light and dark parity were tested in rows 44–45. |

## Defects found

None requiring application-code changes in this final patched binary.

## Caveats

- Undo was carefully click-tested for the row-targeted star action. Archive/read/trash/label actions themselves were exercised, but their individual undo paths were not separately clicked; they share the same visible undo mechanism.
- The offline-send retry row is supplemental screenshot evidence captured after the main recording was stopped. All other rows above through 100k scrolling are within the recorded session.
- No IME, macOS, or Windows support is claimed.
