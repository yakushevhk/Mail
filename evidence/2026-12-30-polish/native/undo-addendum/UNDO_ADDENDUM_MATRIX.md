# BloodMail final undo addendum matrix

Date: 2026-12-30
Commit/branch HEAD: `addfee96b8f547aa677a5aa66bb6167db19a6797`
Binary: `/home/ubuntu/repos/Mail/bloodmail`
Expected/actual SHA256 before and after: `10a02d6994e4d88133787e1e3370f8f58c04336a6a5d99556fdfce2927855fb2`
Recording: `session recording attachment (not committed; see validation report)`
Screenshots: `shots/`

Isolation: synthetic deterministic fixtures only; isolated `BLOODMAIL_CONFIG=/tmp/bloodmail-undo.prefs`, `BLOODMAIL_STATE=/tmp/bloodmail-undo.state`, disposable export path under ``. No real accounts, credentials, OAuth, network mail, or real sends.

Result count: **15 PASS, 0 FAIL, 0 BLOCKED**.

Input-lag note: separate computer-use round trips sometimes took about 6–7 seconds, as long as the 6.5-second Undo notice. Initial mistimed Undo clicks therefore expired before delivery; those were input-harness timing misses, not application failures. Valid evidence below was gathered by batching the action and visible Undo click into one input sequence or clicking immediately, then allowing repaint to settle.

| # | Check | Result | Evidence / notes |
|---:|---|---|---|
| 1 | Exact binary hash before testing | PASS | `binary-sha-start.txt` = expected `10a02d6994e4d88133787e1e3370f8f58c04336a6a5d99556fdfce2927855fb2` |
| 2 | Exact binary hash after testing | PASS | `binary-sha-end.txt` = same hash |
| 3 | Revision and drift gate | PASS | `git-head.txt` exactly `addfee96b8f547aa677a5aa66bb6167db19a6797`; start/end status only docs/evidence files (`README.md`, docs files, `docs/validation-dec30-linux.md`, `evidence/2026-12-30-polish/`). No app-code drift. |
| 4 | Single star action then actual visible Undo | PASS | `shots/011_star_action_undo_visible.png`, `shots/012_star_undo_toast_zoom.png`, `shots/013_star_undo_restored.png`; unstarred row restored to starred, `Local action undone` observed |
| 5 | Single mark-read action then actual visible Undo | PASS | `shots/014_mark_read_action_undo_visible.png`, `shots/015_mark_read_undo_restored.png`; unread count returned from 3 to 4 |
| 6 | Single archive action then actual visible Undo | PASS | `shots/016_archive_action_undo_visible.png`, `shots/017_archive_undo_restored.png`; design thread restored to Inbox, count returned to 6 |
| 7 | Single trash action then actual visible Undo | PASS | `shots/018_trash_action_undo_visible.png`, `shots/019_trash_undo_restored.png`; design thread restored to Inbox |
| 8 | Product-label action then actual visible Undo | PASS | `shots/020_label_action_undo_visible.png`, `shots/021_label_undo_restored.png`; Product count went 2→1 after removal and restored to 2 after Undo |
| 9 | Bulk select two rows | PASS | `shots/023_bulk_two_selected_valid.png`; two rows visibly checked with `2 selected` and bulk action bar |
| 10 | Bulk Trash action then actual visible Undo | PASS | `shots/024_bulk_trash_action_undo_visible.png`, `shots/025_bulk_undo_restored_selection_cleared.png`; both checked rows disappeared after bulk trash and were restored after Undo |
| 11 | Bulk selection behavior after Undo | PASS | `shots/025_bulk_undo_restored_selection_cleared.png`; rows restored, selection remained cleared rather than phantom-checked, selection fallback coherent |
| 12 | Search smoke | PASS | `shots/026_search_results.png`; `design` narrowed list to the design conversation |
| 13 | Clear-search smoke | PASS | `shots/027_search_clear_restored.png`; continuous full inbox restored |
| 14 | Offline refresh/no-fake-completion smoke | PASS | `shots/028_offline_state_settings.png`, `shots/029_offline_refresh_retry_no_fake_complete.png`; Offline survived refresh with `Fixture sync offline; retry in 33s`, no fabricated completion |
| 15 | 100k continuous scroll, visible-row star Undo, bounded memory | PASS | `shots/030_100k_top.png`, `shots/031_100k_wheel_continuous.png`, `shots/032_100k_visible_conv12_selected.png`, `shots/033_100k_star_action_undo_visible.png`, `shots/034_100k_undo_restored.png`, `rss-summary.txt` |

## 100k VmRSS sample

Exact `/proc/<pid>/status` VmRSS values for pid 163309:

- Before action: **349076 KiB** at `1798627725795`
- While Undo notice visible: **349132 KiB** around `1798627740764`
- After Undo: **349092 KiB** around `1798627745008`
- After notice expiry: **349088 KiB** around `1798627755427`

Deltas: +56 KiB while visible versus before; +16 KiB after undo versus before; +12 KiB after expiry versus before. This is allocator-noise scale and does not indicate full-corpus snapshot growth. Raw monitor: `rss-monitor.log`; summary: `rss-summary.txt`.

## Defects found

None. No application-code changes are needed based on this addendum.
