# BloodMail final native validation matrix

> Historical point-in-time matrix for the first continuous-virtualization/offline-core revision. It is superseded for current offline-polish status by [`validation-offline-polish-linux.md`](validation-offline-polish-linux.md).

Commit: `f827aa0cdc6b6adc57488c101372c96cbd69a53a`  
Binary: locally built `./bloodmail`  
Binary SHA256: `8aab04fdefeecbd6b914aee09dd74e82e5325a1c67c6c7bcdd5e0fffeb3661fd` (1,752,280 bytes)  
Build/test context: existing rebuilt binary matched the requested hash; automated context `86/86` Blood tests passed in the validation artifact bundle. Automated tests are not counted as native UI checks.  
Data: deterministic synthetic fixtures only; no real mailbox, credential, OAuth, or network use.  
Primary viewport: maximized native window, `2560x1795` physical px. Compact viewport: `900x1450` physical px.

## Summary

53 focused native checks: **50 PASS**, **0 FAIL**, **2 BLOCKED**, **1 UNSUPPORTED**.

No defect requiring application-code fixing was observed in this run. Exact scroll-latency decomposition remains **BLOCKED** by the input/frame timestamp limitations of the VNC/computer-use harness. Exact render-node/allocation counters remain **UNSUPPORTED** because this application revision exposes no public UI/binary diagnostic surface for them (`diagnostic-counter-search.txt`). IME/non-ASCII committed input remains **BLOCKED** because Unicode injection did not reach the native field reliably; no IME claim is made.

Notable verified improvements since `bbd8591`:

- Safe MIME import now scrolls the selected imported conversation into view in the 10k list as well as showing it in the reader (`010_safe_mime_import_visible.png`).
- Malformed MIME is blocked with the exact accurate error and creates no selectable imported message (`011_malformed_blocked_notice.png`, `012_malformed_absent_zero_results.png`).
- Backup draft recovery works with both default and 10k fixtures (`033_draft_recovered_default.png`, `034_draft_recovered_10k.png`).
- Deep-scroll row anchor and selection survived fixture refresh (`006_fixture_sync_anchor_preserved.png`).

Evidence filenames refer to the raw validation artifact bundle captured during the run. Key window captures are committed in `assets/`; the complete matrix is retained here for auditability rather than claiming platform support beyond Linux.

## Matrix

| # | Action | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Verify current HEAD binary | Exact requested binary hash | Hash matched `8aab04fdefeecbd6b914aee09dd74e82e5325a1c67c6c7bcdd5e0fffeb3661fd` | PASS | `binary-sha.txt` |
| 2 | Launch default System theme | Dark-fallback three-pane shell renders | Dark inbox/list/reader/actions rendered without overlap | PASS | `001_dark_10k_initial.png` |
| 3 | Launch `BLOODMAIL_FIXTURE=10000` | Large deterministic corpus loads | `9088` inbox rows / `3030` unread shown | PASS | `001_dark_10k_initial.png` |
| 4 | Inspect large list chrome | Continuous virtual list, no pagination controls | No Next/Previous/page controls; continuous rows shown | PASS | `001_dark_10k_initial.png` |
| 5 | Wheel scroll over list | Rows change continuously | Rows changed continuously from the top range into rows roughly 4-25 | PASS | `002_after_wheel_scroll.png` |
| 6 | Inspect visible large-fixture sequence | No duplicates/unexpected missing rows | No duplicates; gaps such as 16/28/33 matched deterministic Archive/Sent projection rules | PASS | `003_selection_stable_deep_scroll.png`, `005_keyboard_scroll_to_index.png` |
| 7 | Click a visible thread | Reader selects clicked thread | Click selected `Scaled conversation 9` | PASS | `003_selection_stable_deep_scroll.png` |
| 8 | Scroll selected thread offscreen | Selection remains stable | Reader remained `Scaled conversation 9` while rows roughly 15-38 were visible | PASS | `003_selection_stable_deep_scroll.png` |
| 9 | Immediate post-scroll capture | Repaint is visibly prompt | Rows were already updated in the immediate computer-tool capture after wheel input | PASS | `002_after_wheel_scroll.png` |
| 10 | Single Down key | Selection advances one thread | Conversation 9 advanced to conversation 10 and was brought into view | PASS | `004_single_down_scrolled_selected_into_view.png` |
| 11 | Repeat Down enough to leave viewport | Selection scrolls into view | Conversation 48 became selected and visible in rows roughly 41-63 | PASS | `005_keyboard_scroll_to_index.png` |
| 12 | Open Settings | Centered settings overlay | Centered settings overlay opened | PASS | `007_light_settings.png` |
| 13 | Cycle System to Light | Light theme renders | Light theme rendered with readable inbox/reader/settings | PASS | `007_light_settings.png` |
| 14 | Cycle Light to Dark | Explicit dark theme renders | Dark theme rendered | PASS | `009_dark_settings_compact_density.png` |
| 15 | Cycle density | Density states apply visibly | Compact density reduced row spacing while remaining legible | PASS | `008_light_compact_density.png`, `009_dark_settings_compact_density.png` |
| 16 | Measure exact event-to-visible scroll latency | Exact milliseconds/decomposition if feasible | BLOCKED: harness exposes no correlated input/frame timestamps; exact value cannot be separated from 1-2s VNC/input repaint lag | BLOCKED | recording, `002_after_wheel_scroll.png` |
| 17 | Count exact render nodes/allocations | Public diagnostic/counter if available | UNSUPPORTED: no application-level public UI/binary diagnostic exposes these counters in this revision | UNSUPPORTED | `diagnostic-counter-search.txt` |
| 18 | Click fixture refresh icon | Fixture-only sync proceeds locally and preserves anchor | Toast showed `Fixture sync page 50/512 · 50 changes · 48 active · completed locally`; rows 41-63/selected 48 remained anchored | PASS | `006_fixture_sync_anchor_preserved.png` |
| 19 | Search large fixture | Matching threads filter correctly | `Scaled conversation 49` produced accurate substring results including 49/490-series matches | PASS | `013_search_results.png` |
| 20 | Search impossible string | Accurate zero-result state | `No results for this search` rendered for `zzzznotfound` | PASS | `014_zero_results.png` |
| 21 | Clear zero-result search | Inbox and reader restore | Inbox restored and conversation 0 was selected | PASS | `015_zero_search_restored.png` |
| 22 | Mark read selected starred thread | Read changes without clearing star | Unread count dropped 3030→3029; row star remained | PASS | `016_read_star_independent.png` |
| 23 | Archive selected thread | Thread leaves Inbox and selection coherently advances | Conversation 0 left Inbox; conversation 1 selected; inbox total dropped 9088→9087 | PASS | `017_archive_result.png` |
| 24 | Import default local MIME fixture | Success notice appears | `Imported local MIME fixture offline` toast appeared | PASS | `010_safe_mime_import_visible.png` |
| 25 | Inspect imported subject | Encoded-word subject decodes accurately | `Offline MIME!test import fixture` rendered | PASS | `010_safe_mime_import_visible.png` |
| 26 | Inspect imported plain body | Quoted-printable body decodes accurately | Both deterministic plain-text lines rendered | PASS | `010_safe_mime_import_visible.png` |
| 27 | Inspect imported attachment | Attachment metadata appears accurately | `mime-notes.txt`, `text/plain`, `55 B` rendered | PASS | `010_safe_mime_import_visible.png` |
| 28 | Import malformed fixture with bad base64 | Accurate import-blocking error; no imported message | Exact notice `MIME import blocked: Malformed base64 plain-text body`; `malformed fixture` search returned no results | PASS | `011_malformed_blocked_notice.png`, `012_malformed_absent_zero_results.png` |
| 29 | Open composer with Ctrl+N | Composer opens | Docked composer opened | PASS | `018_recipient_chip.png` |
| 30 | Type valid recipient plus comma | Recipient tokenizes into chip | Chip rendered without raw duplicate text | PASS | `018_recipient_chip.png` |
| 31 | Remove recipient chip | Chip removal works | Clicking chip `x` removed recipient and validation returned | PASS | `019_recipient_chip_removed.png` |
| 32 | Type ASCII body | Text appears in custom editor | `abc` appeared on first line | PASS | `020_ascii_multiline_body.png` |
| 33 | Press Enter in body | Newline inserted | `def` appeared on second line | PASS | `020_ascii_multiline_body.png` |
| 34 | Home/type/End/type | Line-local caret movement works | Produced expected `S`/`E` line-boundary insertions | PASS | `021_home_end_up_down.png`, `body_arrows_crop.png` |
| 35 | Up/type/Down/type | Vertical caret movement works | Final visible state matched deterministic expected `abcU` / `SdefD` caret-before-`E` behavior | PASS | `021_home_end_up_down.png`, `body_arrows_crop.png` |
| 36 | Shift+Left twice | Selection is created | Status reported `Selection · 2 bytes` | PASS | `022_shift_selection.png` |
| 37 | Ctrl+C then paste after collapse | Copy/paste uses internal clipboard | Selected `fD` duplicated at the caret, producing the expected visible duplicated sequence | PASS | `023_copy_paste.png`, `copypaste_crop.png` |
| 38 | Ctrl+X selected text | Cut removes selection | Selected duplicated `fD` was removed visibly | PASS | `024_cut_removed.png` |
| 39 | Ctrl+V after cut | Paste restores cut text | Cut `fD` content was restored visibly | PASS | `025_paste_restored.png` |
| 40 | Ctrl+Z after paste | Undo removes paste | Paste was undone and text returned to pre-paste state | PASS | `026_undo_removed_paste.png` |
| 41 | Ctrl+Y after undo | Redo restores paste | Redo restored the pasted text | PASS | `027_redo_restored.png`, `undo_redo_crop.png` |
| 42 | Ctrl+A | Whole body selected | Status reported `Selection · 13 bytes`, matching the deterministic body length | PASS | `028_select_all.png`, `select_all_crop.png` |
| 43 | Close dirty composer | Confirmation appears | `Discard this unsent demo draft?` confirmation appeared | PASS | `029_dirty_close_confirmation.png` |
| 44 | Choose Keep editing | Composer/content remain | Confirmation closed and composer stayed open with content | PASS | `030_keep_editing.png` |
| 45 | Choose Discard after reopening confirmation | Composer closes | Composer closed without corrupting underlying reader/list | PASS | `031_discard_closed.png` |
| 46 | Click Save draft | Draft is saved locally | Drafts showed `Edit matrix`; toast `Draft saved locally` appeared | PASS | `032_draft_saved.png` |
| 47 | Corrupt primary state and restart default fixture | `.bak` draft recovery works | Recovered `Edit matrix` draft appeared in Drafts with correct body | PASS | `033_draft_recovered_default.png` |
| 48 | Same corrupted-primary test with `BLOODMAIL_FIXTURE=10000` | Same recovery should work | Recovered `Edit matrix` draft appeared in Drafts under the 10k fixture | PASS | `034_draft_recovered_10k.png` |
| 49 | Edit recovered draft | Composer repopulates draft | Recipient chip, subject, and multiline body repopulated | PASS | `035_recovered_draft_editor.png` |
| 50 | Resize to compact width | Compact list fills window | Compact list filled the 900x1450 physicalpx window without the prior blank-right-region defect | PASS | `036_compact_list.png` |
| 51 | Select thread in compact / Back | Reader replaces list and Back returns | Conversation 3 reader replaced list; Back returned to the list with selection preserved | PASS | `037_compact_reader.png` |
| 52 | Restore maximized | Large layout returns balanced | Maximized three-pane layout restored with conversation 3 selected | PASS | `038_maximized_restored.png` |
| 53 | IME/Unicode committed-input validation | Objective non-ASCII/IME proof if injection supports it | BLOCKED: Cyrillic injection did not reach/search the native field reliably; no IME or non-ASCII committed-input claim made | BLOCKED | `039_unicode_injection_blocked.png` |

## Honest caveats

- Durable state writes create backup and verified temporary files, but Blood 0.0.26 exposes no filesystem rename/delete API. The implementation therefore does not claim atomic rename durability and may leave `.tmp` sidecars.
- Discard currently closes the composer without corrupting list/reader state. Interaction with a previously autosaved draft remains product-ambiguous and should be specified before claiming polished draft-discard semantics; this was not counted as a failure because the expected retention behavior was not defined for this validation pass.
- Native system clipboard integration is not claimed. Composer copy/cut/paste evidence covers the documented application-local clipboard.
