# BloodMail December 30 targeted native regression matrix

Commit: `4f2b8630b39b58aa96afde7cbca232b9beeb9475`  
Binary: `/home/ubuntu/repos/Mail/bloodmail`  
Binary SHA256: `8ddfd6e1139338996de540ce6c4f7081a731e6ba531ae4c79b15e0b21b830153` (matched exactly; no rebuild needed)  
Data: deterministic synthetic fixtures only; no real mailbox, credentials, OAuth, or network use.  
Isolation: `BLOODMAIL_CONFIG=/tmp/bloodmail-dec30.prefs`, `BLOODMAIL_STATE=/tmp/bloodmail-dec30.state`  
Primary viewport: maximized native window `2560x1795` physical px.

## Summary

42 targeted rows: **38 PASS**, **1 FAIL**, **2 BLOCKED**, **1 UNSUPPORTED**.

General gate, included but clearly not counted as native interaction proof: **Blood tests 97/97 PASS**, **blood check PASS** (`gate.txt`).

### Failure requiring application-code changes

**Search/clear-search stable thread anchoring is broken.** Before search, conversation 48 was selected and rows roughly 42-61 were visible. Searching `conversation 4` kept both visible anchor candidates such as 42 and selected 48 in the result set while removing many rows above them, but the rebuilt list showed rows roughly 412-429; neither 42 nor 48 was visible. Clearing restored a continuous list, but around rows 410-427 rather than the original anchor region. Evidence: `005_anchor_before_search_conv48.png`, `007_anchor_search_broad_not_visible.png`, `008_clear_search_restored_wrong_anchor.png`.

Code inspection points at a likely indexing mismatch: `ui.VList.from` is constructed with `front=64`, while `rebuild_thread_vlist` probes `s.thread_entry_ids[row]` using `old_shown.first` directly as a zero-based entry index. If `shown()` indexes include the virtual front offset, the anchor lookup misses and falls back to the stale pixel offset. This needs application-code verification/fixing.

## Matrix

| # | Check | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Verify binary hash | Exact requested SHA256 | `8ddfd6e1139338996de540ce6c4f7081a731e6ba531ae4c79b15e0b21b830153` matched | PASS | `binary-hash.txt` |
| 2 | Verify application commit | Exact requested commit | `4f2b8630b39b58aa96afde7cbca232b9beeb9475` matched | PASS | `commit.txt` |
| 3 | Launch default 1000 fixture | Three-pane shell renders without overlap; no pagination controls | Dark shell rendered; no Next/Previous/page controls | PASS | `shots/001_launch_1000_default.png` |
| 4 | Inspect 1000 fixture count | Deterministic large corpus | `910` inbox rows / `305` unread | PASS | `shots/001_launch_1000_default.png` |
| 5 | Wheel scroll 1000 fixture | Continuous row movement | Rows changed continuously from top into roughly 3-20 | PASS | `shots/002_wheel_scroll_1000.png` |
| 6 | Inspect 1000 visible sequence | No obvious duplicates/unexpected gaps | No duplicates; gaps matched Archive/Sent filtering rules | PASS | `shots/002_wheel_scroll_1000.png` |
| 7 | Click thread then deep-scroll | Reader selection remains stable | Conversation 9 stayed selected while rows roughly 12-31 were visible | PASS | `shots/003_selection_stable_deep_scroll_1000.png` |
| 8 | Single Down at 1000 | Selection advances and scrolls into view | Conversation 10 selected and brought into view | PASS | `shots/004_single_down_scrolls_into_view.png` |
| 9 | Repeated Down at 1000 | Selection moves offscreen then scrolls into view | Conversation 48 selected/visible in rows roughly 42-61 | PASS | `shots/005_anchor_before_search_conv48.png` |
| 10 | Search preserving anchor while rows above are removed | Anchor remains visible/anchored | FAIL: `conversation 4` results showed rows roughly 412-429; selected 48 and nearby anchor 42 were not visible | FAIL | `shots/005_anchor_before_search_conv48.png`, `shots/007_anchor_search_broad_not_visible.png` |
| 11 | Clear search after rebuild | Continuous unfiltered list restores | Continuous list restored, but at wrong rows roughly 410-427 because anchor was lost | PASS with defect note | `shots/008_clear_search_restored_wrong_anchor.png` |
| 12 | Standard variable-height rows | Long content bounded without overlap/clipping | Snippets wrapped/truncated within bounded rows; no overlap observed | PASS | `shots/001_launch_1000_default.png`, `shots/crop_variable_rows_standard.png` |
| 13 | Zoom/compact variable-height rows | Row metrics scale without overlap/clipping | At 130% zoom and compact density rows remained bounded/legible with ellipses, no overlap | PASS | `shots/013_zoom_130_variable_rows.png`, `shots/014_density_compact_zoom130.png`, `shots/crop_variable_rows_zoom130.png` |
| 14 | Settings accessibility rows | High contrast and Text zoom rows exist | Both rows appeared with Off/100% defaults | PASS | `shots/009_settings_accessibility_rows.png` |
| 15 | High contrast in dark | Visible accessible palette change | High contrast On produced visibly stronger dark-theme contrast | PASS | `shots/010_high_contrast_dark.png` |
| 16 | High contrast in light | Visible accessible palette change | Light high-contrast mode rendered with stronger contrast | PASS | `shots/011_high_contrast_light.png` |
| 17 | Text zoom 115 | Typography/row metrics visibly change | Zoom row showed 115%; list rows/metrics changed | PASS | `shots/012_zoom_115_light_highcontrast.png` |
| 18 | Text zoom 130 | Typography/row metrics visibly change | Zoom row showed 130%; list rows/metrics changed further | PASS | `shots/013_zoom_130_variable_rows.png` |
| 19 | Density cycling | Density still affects row metrics | Compact density visibly tightened rows at 130% zoom | PASS | `shots/014_density_compact_zoom130.png` |
| 20 | Accessibility persistence across restart | v3 prefs persist high contrast/zoom/theme/density | Restart restored Light, Compact, High contrast On, 130% | PASS | `prefs-before-restart.txt`, `shots/015_accessibility_persisted_restart.png` |
| 21 | Backwards v2 preference defaults | Missing high_contrast/zoom default safely | v2 prefs opened with High contrast Off and Text zoom 100% | PASS | `shots/035_v2_prefs_backward_defaults.png` |
| 22 | Safe checked-in MIME fixture | Import succeeds accurately | `Offline MIME!test import fixture` imported; body and `mime-notes.txt` 55 B rendered | PASS | `shots/017_safe_mime_import.png` |
| 23 | Checked-in malformed plain-text fixture | Accurate import-blocking error | Exact notice `MIME import blocked: Malformed base64 plain-text body`; count stayed 910 | PASS | `shots/022_malformed_plaintext_blocked.png` |
| 24 | HTML fallback sanitization | No script/style/form source or remote URLs in fallback | Fallback showed `safe label`, `Visible hardening body`, `Second & line`; no script/style/form/URL source visible | PASS | `shots/034_advanced_mime_two_attachments_decoded_sizes.png` |
| 25 | Encoded traversal filename/hex encoded-word | Filename normalizes correctly | Encoded `../../secret.txt` payload displayed as `secret.txt` | PASS | `shots/034_advanced_mime_two_attachments_decoded_sizes.png` |
| 26 | Base64 attachment decoded size | Size uses decoded bytes | `secret.txt` displayed `5 B` for `AAECAwQ=` | PASS | `shots/034_advanced_mime_two_attachments_decoded_sizes.png` |
| 27 | Quoted-printable attachment decoded size/name | Size uses decoded bytes; traversal normalized | `evil.png` displayed `4 B` for `=89=50=4E=47`; total attachment size `9 B` | PASS | `shots/034_advanced_mime_two_attachments_decoded_sizes.png` |
| 28 | Malformed attachment encoding | Accurate import-blocking error | Exact notice `MIME import blocked: Malformed base64 attachment bad.pdf`; count stayed 910 | PASS | `shots/024_malformed_attachment_blocked.png` |
| 29 | Invalid recipient send attempt | Send blocked, validation accurate | Validation appeared; disabled Send click did not close composer or send | PASS | `shots/018_invalid_composer_before_send.png`, `shots/020_invalid_send_click_blocked.png` |
| 30 | Invalid send lifecycle preservation | Persisted recovery state is not emptied | State file retained recipient/subject/body hex after invalid attempt | PASS | `state-before-invalid-send.txt`, `state-after-invalid-send.txt`, `shots/020_invalid_send_click_blocked.png` |
| 31 | Valid fixture send completion/idempotence | Completes once; immediate double-click does not duplicate | Sent view selected, toast completed locally, account card `1 outgoing sent` after double-click | PASS | `shots/021_valid_send_completed_once.png` |
| 32 | Abrupt-kill draft recovery | Same isolated state recovers edited draft | After `pkill -9`, relaunch showed `Abrupt recovery` draft/body in Drafts | PASS | `shots/025_draft_before_abrupt_kill.png`, `shots/026_abrupt_kill_recovery.png` |
| 33 | Backup draft recovery | `.bak` recovers after primary corruption | Corrupt primary plus valid backup restored same draft | PASS | `state-abrupt-valid.txt`, `shots/027_backup_recovery.png` |
| 34 | Launch 50000 fixture | Large deterministic corpus loads | `45436` inbox rows / `15146` unread rendered | PASS | `shots/028_launch_50000.png` |
| 35 | Wheel scroll 50000 fixture | Continuous row movement | Rows changed continuously into roughly 3-20 | PASS | `shots/029_wheel_scroll_50000.png` |
| 36 | Keyboard navigation 50000 | Selection advances/scrolls into view | Conversation 39 selected/visible in rows roughly 32-51 after repeated Down | PASS | `shots/030_keyboard_scroll_50000.png` |
| 37 | Inspect 50000 visible sequence | No obvious duplicates/unexpected gaps | No duplicates; gaps matched deterministic mailbox projections | PASS | `shots/029_wheel_scroll_50000.png`, `shots/030_keyboard_scroll_50000.png` |
| 38 | IME/Cyrillic injection | Objective proof only if platform supports it | BLOCKED: computer injection entered nothing; `xdotool type` produced ASCII substitution `na`; direct `Cyrillic_PE` keysym did not commit/replace selection. No IME claim | BLOCKED | `shots/031_unicode_computer_injection_none.png`, `shots/032_unicode_xdotool_substitution.png`, `shots/033_unicode_keysym_no_commit.png`, `diagnostic-and-input-limitations.txt` |
| 39 | Exact input-to-paint latency | Exact ms only with correlated timestamps | BLOCKED: harness has no correlated input/frame timestamps; VNC repaint can lag 1-2s. Immediate post-scroll captures were qualitatively updated | BLOCKED | `diagnostic-and-input-limitations.txt`, recording |
| 40 | Exact render-node/allocation counters | Public diagnostic if available | UNSUPPORTED: no application-level UI/binary diagnostic exposes these counters | UNSUPPORTED | `diagnostic-and-input-limitations.txt` |
| 41 | General automated test gate | Available Blood tests pass | `97/97` passed; not counted as native UI proof | PASS | `gate.txt` |
| 42 | General check gate | Blood check passes | `ok: check` | PASS | `gate.txt` |
