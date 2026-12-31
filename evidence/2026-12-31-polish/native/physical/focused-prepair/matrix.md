# BloodMail exact-final focused physical regression matrix

Exact binary: `/tmp/bloodmail`  
SHA256 before/after: `55de08cbffd5f392365a2131b47ecc70c88a8ff0cc34a71f562f36ff42ec1957`  
Exact source checkout observed: `adccf2b9f59475720f54e4522ca19ecb1afb2f03`  
Environment: native Blood X11 on `DISPLAY :0`, isolated synthetic `BLOODMAIL_STATE`/`BLOODMAIL_CONFIG`; optional `BLOODMAIL_FIXTURE=50000` for the large-corpus instance. No real accounts, credentials, network mail, OAuth, external content, or real sends.

Recording: `/home/ubuntu/screencasts/rec-a986dd4d-de7e-4d15-8f29-16cf8df29bfe/rec-a986dd4d-de7e-4d15-8f29-16cf8df29bfe-edited.mp4`

| # | Area | Physical verification | Result | Evidence |
|---:|---|---|---|---|
| 1 | Binary identity | SHA256 matched required exact-final value after testing | PASS | `focused-prepair/evidence/final-sha.txt` |
| 2 | Isolation | Three instances ran with isolated synthetic state/config; large instance used fixture 50000 | PASS | `focused-prepair/evidence/processes-before-cleanup.txt` |
| 3 | Default reader toolbar | Default 1280 reader keeps one-row textual Reply/Reply all/Forward/Starred/Read/Trash without truncation | PASS | `focused-prepair/shots/001-default-1280-one-row-actions.png` |
| 4 | Resized reader toolbar | Config file with `list_width=500` produces compact two-row readable text actions at 1280, no `Re...`/`Fo...`/`Tr...` truncation | PASS | `focused-prepair/shots/002-wide-list-compact-two-row-actions.png`; initial config copy `focused-prepair/evidence/initial-wide-prefs.txt` |
| 5 | Width persistence note | Runtime geometry measured as the app maximum 480px despite configured 500px; compact behavior still matched the requested regression path | PASS | `focused-prepair/shots/002-wide-list-compact-two-row-actions.png` |
| 6 | Compact Reply | Reply opens correctly prefilled composer | PASS | `focused-prepair/shots/003-wide-reply-composer.png` |
| 7 | Compact Reply all | Reply all opens correctly prefilled composer with additional recipient in Cc | PASS | `focused-prepair/shots/004-wide-replyall-composer.png` |
| 8 | Compact Forward | Forward opens correctly prefilled composer with `Fwd:` subject and validation | PASS | `focused-prepair/shots/005-wide-forward-composer.png` |
| 9 | Compact Star | Star action toggles correct conversation state when clicked directly outside any composer | PASS | `focused-prepair/shots/042-wide-star-read-direct.png` |
| 10 | Compact Read | Read action toggles correct conversation state when clicked directly outside any composer | PASS | `focused-prepair/shots/042-wide-star-read-direct.png` |
| 11 | Compact Label | Label action applies local Product label and exposes Undo | PASS | `focused-prepair/shots/008-wide-label-action.png` |
| 12 | Compact More | More button opens readable actions menu | PASS | `focused-prepair/shots/009-wide-more-menu.png` |
| 13 | Compact Archive | Archive removes selected conversation and exposes Undo | PASS | `focused-prepair/shots/011-wide-archive-undo.png` |
| 14 | Undo | Undo restores archived conversation/local action | PASS | `focused-prepair/shots/012-wide-archive-undo-restored.png` |
| 15 | Splitter | Dragging separator changes list geometry and persists `list_width=416` | PASS | `focused-prepair/shots/013-wide-splitter-after-drag.png`; `focused-prepair/evidence/wide-prefs-after-drag.txt` |
| 16 | Splitter actions | After drag, reader actions remain coherent/readable with no truncation as width mode changes | PASS | `focused-prepair/shots/013-wide-splitter-after-drag.png` |
| 17 | Narrow inbox | 320px true single-pane inbox renders controlled rows and bottom navigation | PASS | `focused-prepair/shots/014-narrow-320-inbox.png` |
| 18 | Narrow reader | Opening a 320px row enters single-pane reader with reachable bottom actions | PASS | `focused-prepair/shots/015-narrow-320-reader.png` |
| 19 | Narrow back | Back returns to narrow inbox list | PASS | `focused-prepair/shots/016-narrow-320-back-list.png` |
| 20 | Narrow composer | New composer opens at 320px with attachment control and Send demo reachable | PASS | `focused-prepair/shots/017-narrow-320-composer.png` |
| 21 | Narrow sender hierarchy | 320px reader breaks sender address mid-token as `<ada@bloodmail.de` / `v>` instead of ellipsizing or clean wrapping | FAIL | `focused-prepair/shots/015-narrow-320-reader.png` |
| 22 | Composer modal isolation | While Forward composer/discard confirmation was open, clicks inside the composer at positions over the hidden compact toolbar toggled background conversation star/read state; modal input is not isolated | FAIL | `focused-prepair/shots/006-wide-star-toggled.png`, `focused-prepair/shots/007-wide-read-toggled.png` |
| 23 | 50k load | 50k deterministic fixture loads with `999+` badges and correct initial row/reader correspondence | PASS | `focused-prepair/shots/018-50k-initial.png` |
| 24 | 50k PageDown | Twenty PageDown presses cross far beyond 128 row indices; selected `Scaled conversation 197` matches reader subject/sender/body | PASS | `focused-prepair/shots/019-50k-after-20-pagedown.png` |
| 25 | 50k row identity | Clicking visible `Scaled conversation 190` opens exactly that row, not another memoized row | PASS | `focused-prepair/shots/020-50k-open-row190.png` |
| 26 | 50k star identity | Starring row 190 applies star to row 190 in list and reader | PASS | `focused-prepair/shots/021-50k-row190-starred.png` |
| 27 | 50k read identity | Read/unread toggle applies to row 190 and updates correct count/state | PASS | `focused-prepair/shots/022-50k-row190-unread-toggle.png` |
| 28 | 50k PageUp | Twenty PageUp presses return to correct `Scaled conversation 0` row/reader correspondence | PASS | `focused-prepair/shots/023-50k-after-pageup.png` |
| 29 | 50k exact search | Exact search `Scaled conversation 12345` finds correct single row | PASS | `focused-prepair/shots/024-50k-exact-search.png` |
| 30 | 50k search open | Selecting exact result opens correct `Scaled conversation 12345` reader | PASS | `focused-prepair/shots/025-50k-exact-search-open.png` |
| 31 | 50k distant state | Star/read toggles on widely separated row 12345 affect that exact row | PASS | `focused-prepair/shots/026-50k-row12345-star-read.png` |
| 32 | Compose typing | Valid recipient, subject, and multiline body type correctly; plain Enter newline preserved | PASS | `focused-prepair/shots/027-compose-valid-multiline.png` |
| 33 | Mock send | Ctrl+Enter sends locally once into synthetic Sent; no real send/network | PASS | `focused-prepair/shots/028-mock-send-exactly-once.png` |
| 34 | Draft save | Save draft stores synthetic draft locally | PASS | `focused-prepair/shots/029-draft-save.png` |
| 35 | Draft resume | Draft opens reader with Edit draft action | PASS | `focused-prepair/shots/030-draft-resume.png` |
| 36 | Draft edit | Edit draft resumes recipient/subject in composer | PASS | `focused-prepair/shots/031-draft-edit-resumed.png` |
| 37 | Attachment preview | Attachment Preview opens local safe preview | PASS | `focused-prepair/shots/033-attachment-preview.png` |
| 38 | Attachment export arm | Export requires explicit confirmation/armed state | PASS | `focused-prepair/shots/034-attachment-export-armed.png` |
| 39 | Attachment export | Confirm export writes local synthetic file and shows truthful completion | PASS | `focused-prepair/shots/035-attachment-export-complete.png`; `focused-prepair/evidence/export-file.txt` |
| 40 | Settings | Theme and density controls physically toggle to System/Compact | PASS | `focused-prepair/shots/037-settings-theme-density-toggled.png` |
| 41 | Loading | Syncing state shows deterministic loading banner with Cancel | PASS | `focused-prepair/shots/038-syncing-loading.png` |
| 42 | Cancel | Cancel stops fixture sync before applying a page | PASS | `focused-prepair/shots/039-sync-cancelled.png` |
| 43 | Offline | Offline state renders truthful local-fixture banner | PASS | `focused-prepair/shots/040-offline-state.png` |
| 44 | Retry | Reconnect in offline state remains truthful/local-only rather than pretending real network recovery | PASS | `focused-prepair/shots/041-offline-reconnect-truthful.png` |

## Counts

- PASS: 42
- FAIL: 2
- BLOCKED: 0
- Total rows: 44

## Failure reproduction details

### FAIL row 21 — narrow sender address mid-token wrap

1. Launch exact binary with isolated synthetic state/config.
2. Resize native window to exactly 320x800.
3. Open the first design-review thread.
4. Observe sender address in reader: `<ada@bloodmail.de` then `v>` on the next line.
5. Expected under the owner's no broken-word truncation standard: preserve hierarchy with ellipsis or a clean break, not a mid-token `dev` split.

Evidence: `focused-prepair/shots/015-narrow-320-reader.png`

### FAIL row 22 — composer modal does not isolate pointer input

1. Use a 1280px window with compact two-row reader actions.
2. Open Forward composer for the design-review thread.
3. Close it once so the discard confirmation appears, or leave composer/discard visible.
4. Click inside the visible composer at root positions corresponding to hidden background compact-toolbar Star/Read controls (root approximately `(984,272)` and `(1054,272)` in this run).
5. The app visibly toggles background conversation state while the composer remains open: first `Conversation unstarred`, then `Marked conversation read`.
6. Expected: composer/discard modal should capture or ignore clicks inside its own surface and must not activate occluded background message controls.

Evidence:
- `focused-prepair/shots/006-wide-star-toggled.png`
- `focused-prepair/shots/007-wide-read-toggled.png`

## Notes

- Configured `list_width=500` loaded through the application clamp as a 480px list. This still exercised the intended compact two-row reader-toolbar path. The later physical drag persisted `list_width=416` and remained coherent.
- No source files, git state, or PR state were modified.
