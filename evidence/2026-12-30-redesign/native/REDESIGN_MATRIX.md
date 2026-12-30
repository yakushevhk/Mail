# BloodMail final redesign physical matrix

Date: 2026-12-30  
Final3aed source: `3aedb9a75ee673038ccdf53deb2e9cf86eddc2f4`  
Final3aed binary: `/tmp/bloodmail-redesign-final-3aedb9a`  
Final3aed SHA256 before/after: `f1757315a6568cb64a7d534c6bc4afc468fd1f5dded02c9b8467c66df82be191`  
Final3 source: `2e6aa3506085266aeeb42917cdec2bba08a31efb`  
Final3 binary: `/tmp/bloodmail-redesign-final3`  
Final3 SHA256 before/after: `7c4b5455e45c18f4d9b9048412f33e0a425754c9920096ea492adb8c05cfc590`  
Final2 source: `35e93fa108f2256999569c6dc5b53a0721f78f4d`  
Final2 binary: `/tmp/bloodmail-redesign-final2`  
Final2 SHA256 before/after: `60d1481e20f8b57145871ff9897100dfed4e14ce2677bfbde23cc1cd76a44237`  
Prior final source: `9972c516595d24f5f928702a3b1b50b2ccc1fed9`  
Prior final binary: `/tmp/bloodmail-redesign-final`  
Prior final SHA256 before/after: `84400f9559b96236a15e43e81b68481ab94b5971f8a9efc5dacf7a440ea6f4f6`  
Baseline binary: `/tmp/bloodmail-final-e03cbf7`  
Baseline SHA256 before/after: `876347c5426f2587e2b1f3218855e489009a44385f91b15eee0ac4219eb0fb4e`  
Final3aed corrected recording: `/home/ubuntu/screencasts/rec-14a04864-f2f8-4448-9d9b-e5dbc6190e3d/rec-14a04864-f2f8-4448-9d9b-e5dbc6190e3d-edited.mp4`  
Final3aed staged-hash-mismatch recording: `/home/ubuntu/screencasts/rec-e5d81e5f-fa05-4a1f-b7c2-edfcc1556fe1/rec-e5d81e5f-fa05-4a1f-b7c2-edfcc1556fe1-edited.mp4`  
Final3 recording: `/home/ubuntu/screencasts/rec-1418f602-1e5d-4ff7-9574-d1962410c1a3/rec-1418f602-1e5d-4ff7-9574-d1962410c1a3-edited.mp4`  
Final2 recording: `/home/ubuntu/screencasts/rec-51a96de7-bb51-4d77-b284-c1520430c853/rec-51a96de7-bb51-4d77-b284-c1520430c853-edited.mp4`  
Prior recording: `/home/ubuntu/screencasts/rec-8cf81b38-d6ed-4740-bf8d-9c67064f5eac/rec-8cf81b38-d6ed-4740-bf8d-9c67064f5eac-edited.mp4`  
Final screenshots: `/tmp/mail-redesign/testing/final-shots/`  
Geometry evidence: `/tmp/mail-redesign/testing/final-evidence/static-geometry.txt`  
Final3aed geometry evidence: `/tmp/mail-redesign/testing/final3aed-evidence/static-geometry.txt`

Synthetic deterministic fixtures only. No real accounts, credentials, network, OAuth, secrets, or sends.

**Current effective result count: 103 PASS / 0 FAIL / 0 BLOCKED for the original 103-row matrix after superseding row 38 with the final2 fix.**  
Rows 1–38 were physically retested at final SHA `9972c51`; row 38 remained a historical failure there and is transparently preserved below. Rows 39–103 are inherited broad physical interaction coverage from the prior `99bffd6` run. Rows 104–106 were physically retested at final SHA `35e93fa` and confirm the row-38 fix plus two narrow regression checks. Rows 107–110 were physically retested at final SHA `2e6aa35` for the lazy-snippet performance commit. Rows 111–117 are preserved as a staged-hash-mismatch series: they were physically executed against final4/`1cd5836` bits (`b6b47a04…`) after the handoff mislabeled those bits as final `3aedb9a`; they are not exact-final passes. Rows 118–125 were physically retested against the corrected exact final `3aedb9a` binary (`f1757315…`) for account rows, badges, narrow sender/metadata compaction, and refreshed responsive evidence. Including supplemental confirmation rows, the file contains 125 physical row entries: 117 PASS / 0 current FAIL / 0 BLOCKED / 8 superseded historical or staged-hash-mismatch entries.

For the `9972c51` matrix rows, `blood check` passed and `blood test` executed 162/162 passing tests. For final2 `35e93fa`, the supplied local gates were check pass, lint 0, and 163/163 tests. For final3 `2e6aa35`, the supplied local gates were check pass, lint 0, tests 164/164, and exact 100k typed bench 17.440/17.848 ms; physical retest used exact binary hash `7c4b5455e45c18f4d9b9048412f33e0a425754c9920096ea492adb8c05cfc590`. For final `3aedb9a`, the first final3aed series was invalidated by a handoff/staging hash mixup: rows 111–117 used final4/`1cd5836` bits (`b6b47a04…`) and are preserved only as superseded mismatch rows. The corrected exact final binary is SHA256 `f1757315a6568cb64a7d534c6bc4afc468fd1f5dded02c9b8467c66df82be191`; rows 118–125 and all current `final3aed-*` screenshot artifacts are from those exact bits. Superseded rows 111–117 may reference paths that were subsequently overwritten by corrected captures and are retained for provenance rather than as usable evidence.

## Final-SHA retest rows

| # | Check | Expected | Actual | Result | Evidence | Provenance |
|---:|---|---|---|---|---|---|
| 1 | Final redesign binary hash stability | Exact supplied hash before/after | `84400f9559b96236a15e43e81b68481ab94b5971f8a9efc5dacf7a440ea6f4f6` before/after | PASS | `final-evidence/binary-sha-start.txt`, `final-evidence/binary-sha-end.txt` | Retested physically at final SHA 9972c51 |
| 2 | Baseline binary hash stability | Exact supplied baseline hash before/after | `876347c5426f2587e2b1f3218855e489009a44385f91b15eee0ac4219eb0fb4e` before/after | PASS | `final-evidence/binary-sha-start.txt`, `final-evidence/binary-sha-end.txt` | Retested physically at final SHA 9972c51 |
| 3 | Exact application HEAD | Application tree at final SHA | `9972c516595d24f5f928702a3b1b50b2ccc1fed9` | PASS | `final-evidence/git-head.txt` | Retested physically at final SHA 9972c51 |
| 4 | Blood check | `blood check` passes | `ok: check` | PASS | `final-evidence/blood-check.log` | Retested physically at final SHA 9972c51 |
| 5 | Blood tests | Automated suite passes | 162/162 passed | PASS | `final-evidence/blood-test.log` | Retested physically at final SHA 9972c51 |
| 6 | Exact physical 320 width | wmctrl width exactly 320 | `320x800` recorded | PASS | `final-evidence/static-geometry.txt` | Retested physically at final SHA 9972c51 |
| 7 | Exact physical 390 width | wmctrl width exactly 390 | `390x800` recorded | PASS | `final-evidence/static-geometry.txt` | Retested physically at final SHA 9972c51 |
| 8 | Exact physical 768 width | wmctrl width exactly 768 | `768x800` recorded | PASS | `final-evidence/static-geometry.txt` | Retested physically at final SHA 9972c51 |
| 9 | Exact physical 1280 width | wmctrl width exactly 1280 | `1280x800` recorded | PASS | `final-evidence/static-geometry.txt` | Retested physically at final SHA 9972c51 |
| 10 | Exact physical 1440 width | wmctrl width exactly 1440 | `1440x800` recorded | PASS | `final-evidence/static-geometry.txt` | Retested physically at final SHA 9972c51 |
| 11 | Full-window capture dimensions | Captures are full exact windows | Static images identify as exact widths x 800 | PASS | `final-evidence/image-dimensions.txt` | Retested physically at final SHA 9972c51 |
| 12 | 320 dark before/after | Full exact dark windows side-by-side | Baseline/final pair captured | PASS | `final-shots/side-320-dark.png` | Retested physically at final SHA 9972c51 |
| 13 | 320 light before/after | Full exact light windows side-by-side | Baseline/final pair captured | PASS | `final-shots/side-320-light.png` | Retested physically at final SHA 9972c51 |
| 14 | 390 dark before/after | Full exact dark windows side-by-side | Baseline/final pair captured | PASS | `final-shots/side-390-dark.png` | Retested physically at final SHA 9972c51 |
| 15 | 390 light before/after | Full exact light windows side-by-side | Baseline/final pair captured | PASS | `final-shots/side-390-light.png` | Retested physically at final SHA 9972c51 |
| 16 | 768 dark before/after | Full exact dark windows side-by-side | Baseline/final pair captured | PASS | `final-shots/side-768-dark.png` | Retested physically at final SHA 9972c51 |
| 17 | 768 light before/after | Full exact light windows side-by-side | Baseline/final pair captured | PASS | `final-shots/side-768-light.png` | Retested physically at final SHA 9972c51 |
| 18 | 1280 dark before/after | Full exact dark windows side-by-side | Baseline/final pair captured | PASS | `final-shots/side-1280-dark.png` | Retested physically at final SHA 9972c51 |
| 19 | 1280 light before/after | Full exact light windows side-by-side | Baseline/final pair captured | PASS | `final-shots/side-1280-light.png` | Retested physically at final SHA 9972c51 |
| 20 | 1440 dark before/after | Full exact dark windows side-by-side | Baseline/final pair captured | PASS | `final-shots/side-1440-dark.png` | Retested physically at final SHA 9972c51 |
| 21 | 1440 light before/after | Full exact light windows side-by-side | Baseline/final pair captured | PASS | `final-shots/side-1440-light.png` | Retested physically at final SHA 9972c51 |
| 22 | Vector rail icons at wide layout | Original vector icons render without clipping | Vector rail icons visible; no ASCII lettermarks or clipping observed | PASS | `final-shots/workflow-inbox-vector-sender.png` | Retested physically at final SHA 9972c51 |
| 23 | Vector rail icons at 768 compact layout | Vector icons remain aligned at compact width | Compact rail icons visible without overlap in static capture | PASS | `final-shots/static-final-dark-768.png` | Retested physically at final SHA 9972c51 |
| 24 | Sender hierarchy at wide layout | Sender name/address hierarchy split cleanly | Name and address rendered as separate lines without overlap | PASS | `final-shots/workflow-inbox-vector-sender.png` | Retested physically at final SHA 9972c51 |
| 25 | Sender hierarchy at 320 narrow layout | Narrow sender hierarchy remains readable | Name/address wrap as separate lines; no sender clipping observed | PASS | `final-shots/workflow-320-attachment-wrap-defect.png` | Retested physically at final SHA 9972c51 |
| 26 | Account email ellipsizing retest | Prior FAIL fixed: no mid-word account-email wrapping | Account emails ellipsized cleanly in navigation | PASS | `final-shots/workflow-search-50k-account-ellipsis.png` | Retested physically at final SHA 9972c51 |
| 27 | 50k mixed-case search input | Optimized search accepts mixed-case query | Mixed-case query entered at 50k | PASS | `final-shots/workflow-search-50k-account-ellipsis.png` | Retested physically at final SHA 9972c51 |
| 28 | 50k exact search result | Correct exact thread found | `Scaled conversation 12345` found and opened | PASS | `final-shots/workflow-search-50k-account-ellipsis.png` | Retested physically at final SHA 9972c51 |
| 29 | Settings workflow capture | Settings opens at final SHA | Settings panel captured | PASS | `final-shots/workflow-settings-final.png` | Retested physically at final SHA 9972c51 |
| 30 | Offline/error retry workflow | Offline banner and Reconnect render; retry remains honest | Offline banner captured; retry completion did not fake account recovery | PASS | `final-shots/workflow-offline-retry-final.png` | Retested physically at final SHA 9972c51 |
| 31 | Account switch/empty account | Empty account switches and clears stale reader | Truthful zero-conversation state and empty reader shown | PASS | `final-shots/workflow-account-empty-final.png` | Retested physically at final SHA 9972c51 |
| 32 | Thread workflow capture | Thread opens with sender/body hierarchy | Core thread reader captured | PASS | `final-shots/workflow-inbox-vector-sender.png` | Retested physically at final SHA 9972c51 |
| 33 | Attachment Preview retest | Prior FAIL fixed: Preview opens | Synthetic attachment preview dialog opened | PASS | `final-shots/workflow-attachment-preview.png` | Retested physically at final SHA 9972c51 |
| 34 | Attachment export arming retest | Export requires explicit confirmation | First click armed `Confirm local export` | PASS | `final-shots/workflow-attachment-export-armed.png` | Retested physically at final SHA 9972c51 |
| 35 | Attachment export execution retest | Prior BLOCKED now testable and passes | Confirmed export wrote 244-byte `att-001-sync-plan.pdf` | PASS | `final-shots/workflow-attachment-exported.png`, `final-evidence/export-files.txt` | Retested physically at final SHA 9972c51 |
| 36 | Refresh Cancel execution retest | Prior FAIL fixed: Cancel executes | `Fixture sync cancelled before applying a page` appeared and status returned Ready | PASS | `final-shots/workflow-cancel-fixed.png` | Retested physically at final SHA 9972c51 |
| 37 | 320 composer Send fit retest | Prior FAIL fixed: Send fully visible | Send demo remained fully visible with Cc/Bcc expanded and attachment added | PASS | `final-shots/workflow-320-composer-send-fit.png` | Retested physically at final SHA 9972c51 |
| 38 | 320 attachment filename wrapping | Attachment filename should ellipsize or wrap sanely | `sync-plan.pdf` still breaks mid-word as `sync-plan.p` / `df` in the narrow reader | FAIL | `final-shots/workflow-320-attachment-wrap-defect.png` | Retested physically at final SHA 9972c51 |

## Inherited broad physical coverage rows

These rows preserve the prior broad interaction matrix. They were physically executed at `99bffd6`, not re-executed at `9972c51`; final-SHA rows above supersede the four fixed defect categories. Evidence paths refer to the original `shots/` directory.

| # | Check | Expected | Actual | Result | Evidence | Provenance |
|---:|---|---|---|---|---|---|
| 39 | 50k fixture load | Large deterministic corpus loads | 50k redesign instance loaded | PASS | `shots/static-redesign-dark-1280.png` | Inherited physical 99bffd6 run |
| 40 | Search accepts input | Typed query appears | Query text/chip appeared | PASS | `shots/workflow-search-exact.png` | Inherited physical 99bffd6 run |
| 41 | Exact search result | Exact synthetic thread found | `Scaled conversation 12345` found | PASS | `shots/workflow-search-exact.png` | Inherited physical 99bffd6 run |
| 42 | Broad search result set | Broader query returns multiple matching rows | `scaled conversation 123` returned multiple rows | PASS | recording | Inherited physical 99bffd6 run |
| 43 | Search highlighting | Matches visually distinguished | Matched subjects used accent/highlight styling | PASS | `shots/workflow-search-zoom.png` | Inherited physical 99bffd6 run |
| 44 | Clear search | Clearing removes query input | Input/chip cleared | PASS | recording | Inherited physical 99bffd6 run |
| 45 | Post-clear list continuity | Clearing does not blank/duplicate list | Continuous rows remained around selected item | PASS | recording | Inherited physical 99bffd6 run |
| 46 | Keyboard Down selection | Down moves selected row | Selection advanced to next scaled conversation | PASS | recording | Inherited physical 99bffd6 run |
| 47 | Enter/thread open | Enter/selection opens reader | Reader opened selected thread | PASS | `shots/static-redesign-dark-1280.png` | Inherited physical 99bffd6 run |
| 48 | Thread subject in reader | Reader shows correct subject | Correct thread subject displayed | PASS | `shots/static-redesign-dark-1280.png` | Inherited physical 99bffd6 run |
| 49 | Thread body in reader | Reader shows deterministic body text | Body rendered | PASS | `shots/static-redesign-dark-1280.png` | Inherited physical 99bffd6 run |
| 50 | Thread collapse | Collapse hides older messages | `1 older messages hidden` appeared | PASS | `shots/workflow-thread-collapsed.png` | Inherited physical 99bffd6 run |
| 51 | Thread expand affordance | Collapsed thread offers Expand | Expand button visible | PASS | `shots/workflow-thread-collapsed.png` | Inherited physical 99bffd6 run |
| 52 | Reply composer opens | Reply action opens composer | Reply composer opened | PASS | `shots/workflow-reply-composer.png` | Inherited physical 99bffd6 run |
| 53 | Reply recipient prefill | Reply recipient prefilled | Sender chip prefilled in To | PASS | `shots/workflow-reply-composer.png` | Inherited physical 99bffd6 run |
| 54 | Multiline reply body | Body accepts multiline text | Two lines typed into reply body | PASS | recording | Inherited physical 99bffd6 run |
| 55 | Draft autosave notice | Local draft autosave appears | `Draft autosaved locally` appeared | PASS | recording | Inherited physical 99bffd6 run |
| 56 | Ctrl+Enter mock send | Valid reply sends once locally | Composer closed and Sent opened | PASS | `shots/workflow-send-mock-sent.png` | Inherited physical 99bffd6 run |
| 57 | Sent row | Sent list contains sent reply | Sent row visible | PASS | `shots/workflow-send-mock-sent.png` | Inherited physical 99bffd6 run |
| 58 | Reply All composer opens | Reply-all action opens composer | Reply-all composer opened | PASS | `shots/workflow-replyall-self-excluded.png` | Inherited physical 99bffd6 run |
| 59 | Reply All To recipient | Original sender in To | `mina@anomaly.example` in To | PASS | `shots/workflow-replyall-self-excluded.png` | Inherited physical 99bffd6 run |
| 60 | Reply All Cc recipient | Team recipient preserved in Cc | `team@bloodmail.dev` in Cc | PASS | `shots/workflow-replyall-self-excluded.png` | Inherited physical 99bffd6 run |
| 61 | Reply All excludes active self | Active account absent from recipients | No `ada@bloodmail.dev` recipient chip visible | PASS | `shots/workflow-replyall-self-excluded.png` | Inherited physical 99bffd6 run |
| 62 | Escape discard confirmation | Escape on dirty composer offers discard/keep choice | Inline discard confirmation appeared | PASS | recording | Inherited physical 99bffd6 run |
| 63 | Discard closes composer | Discard abandons composer | Composer closed | PASS | recording | Inherited physical 99bffd6 run |
| 64 | Forward composer opens | Forward action opens composer | Forward composer opened | PASS | `shots/workflow-forward-validation.png` | Inherited physical 99bffd6 run |
| 65 | Forward subject prefill | Forwarded subject is prefilled | `Fwd:` subject visible | PASS | `shots/workflow-forward-validation.png` | Inherited physical 99bffd6 run |
| 66 | Missing-recipient validation | Empty recipient cannot send | Validation message visible | PASS | `shots/workflow-forward-validation.png` | Inherited physical 99bffd6 run |
| 67 | Invalid recipient rejection | Invalid address rejected | `not-an-email` remained invalid; no send | PASS | recording | Inherited physical 99bffd6 run |
| 68 | Invalid draft preserved | Rejection preserves draft text/recipient | Draft remained open with invalid recipient | PASS | recording | Inherited physical 99bffd6 run |
| 69 | Valid recipient accepted | Valid synthetic recipient accepted | `forwardtest@example.com` accepted | PASS | recording | Inherited physical 99bffd6 run |
| 70 | Forward mock send | Forward sends locally | Sent list opened after Ctrl+Enter | PASS | recording | Inherited physical 99bffd6 run |
| 71 | Archive action | Archive removes/archives selected conversation | Archived notice appeared | PASS | recording | Inherited physical 99bffd6 run |
| 72 | Undo notice | Archive exposes Undo | Undo action visible in notice | PASS | recording | Inherited physical 99bffd6 run |
| 73 | Undo restoration | Undo restores local action | `Local action undone` appeared | PASS | recording | Inherited physical 99bffd6 run |
| 74 | Star toggle | `s` stars selected row | Star indicator appeared | PASS | `shots/workflow-star-unread.png` | Inherited physical 99bffd6 run |
| 75 | Unread toggle | `u` marks row unread | Unread notice and state appeared | PASS | `shots/workflow-star-unread.png` | Inherited physical 99bffd6 run |
| 76 | Unread dot/bold rendering | Unread state visibly distinct | Blue dot/bold row visible | PASS | `shots/workflow-star-unread.png` | Inherited physical 99bffd6 run |
| 77 | First multi-select selection | Row checkbox selects first conversation | `1 selected` appeared | PASS | recording | Inherited physical 99bffd6 run |
| 78 | Second multi-select selection | Second row can join selection | `2 selected` appeared | PASS | `shots/workflow-multiselect.png` | Inherited physical 99bffd6 run |
| 79 | Bulk action bar | Multi-select exposes bulk actions | Bulk bar with archive/read/star/trash/label controls appeared | PASS | `shots/workflow-multiselect.png` | Inherited physical 99bffd6 run |
| 80 | Bulk star action | Bulk star applies to selected conversations | `Starred selected conversations` notice appeared | PASS | recording | Inherited physical 99bffd6 run |
| 81 | Personal account switch | Selecting personal account switches mailbox | Personal account became active and counts changed | PASS | `shots/workflow-account-personal.png` | Inherited physical 99bffd6 run |
| 82 | Empty Fixture account | Empty account is selectable | Empty Fixture became active | PASS | `shots/workflow-empty-account.png` | Inherited physical 99bffd6 run |
| 83 | Empty-account truthful state | Zero conversations truthfully shown with actionable copy | `No conversations` and guidance shown | PASS | `shots/workflow-empty-account.png` | Inherited physical 99bffd6 run |
| 84 | Empty account clears stale reader | No stale selected thread remains | Reader showed `No conversation selected` | PASS | `shots/workflow-empty-account.png` | Inherited physical 99bffd6 run |
| 85 | Unified restore | Unified selection restores unified mail | Unified inbox restored | PASS | recording | Inherited physical 99bffd6 run |
| 86 | Settings open | Gear opens settings | Settings panel opened | PASS | `shots/workflow-settings-dark.png` | Inherited physical 99bffd6 run |
| 87 | Theme cycle to System | Theme control cycles | Dark changed to System | PASS | recording | Inherited physical 99bffd6 run |
| 88 | Theme cycle to Light | Theme control applies light theme | Entire app became light | PASS | `shots/workflow-settings-light.png` | Inherited physical 99bffd6 run |
| 89 | Density control | Density cycles | Comfortable changed to Compact | PASS | `shots/workflow-settings-accessibility.png` | Inherited physical 99bffd6 run |
| 90 | High-contrast control | High contrast toggles | Off changed to On | PASS | `shots/workflow-settings-accessibility.png` | Inherited physical 99bffd6 run |
| 91 | Zoom control | Text zoom cycles | 100% changed to 115% | PASS | `shots/workflow-settings-accessibility.png` | Inherited physical 99bffd6 run |
| 92 | Escape ordering in settings | Escape closes settings before underlying views | Settings closed; underlying reader stayed open | PASS | recording | Inherited physical 99bffd6 run |
| 93 | Offline fixture state | Sync-state control reaches Offline | Settings/status showed Offline | PASS | recording | Inherited physical 99bffd6 run |
| 94 | Offline banner and Reconnect | Offline state exposes truthful banner/action | `Offline demo mode · local fixture only` and Reconnect visible | PASS | `shots/workflow-offline-banner.png` | Inherited physical 99bffd6 run |
| 95 | Offline retry honesty | Retry does not fake account recovery | Completion notice appeared while explicit Offline state remained | PASS | recording | Inherited physical 99bffd6 run |
| 96 | Failure banner | Failed sync state is visible | `Demo sync failure state · local data remains available` shown | PASS | `shots/workflow-sync-failure.png` | Inherited physical 99bffd6 run |
| 97 | Narrow reader back | Narrow reader back control returns to list | Bottom/back control returned to list | PASS | `shots/workflow-320-list.png` | Inherited physical 99bffd6 run |
| 98 | Narrow bottom toolbar | Bottom toolbar exists at 320 | Menu/compose/unified/refresh/settings icons visible | PASS | `shots/narrow-bottom-zoom.png` | Inherited physical 99bffd6 run |
| 99 | Narrow search | Search accepts/filters at 320 | `design` query found design thread | PASS | recording | Inherited physical 99bffd6 run |
| 100 | Narrow full-width composer | Compose opens full width at 320 | New-message composer filled width | PASS | `shots/workflow-320-composer-collapsed.png` | Inherited physical 99bffd6 run |
| 101 | Narrow Cc/Bcc expansion | Cc/Bcc collapsed row expands | Separate Cc and Bcc rows appeared | PASS | `shots/workflow-320-composer-cc-bcc.png` | Inherited physical 99bffd6 run |
| 102 | Composer synthetic attachment | Synthetic attachment can be added | `demo-attachment-1.txt` and Remove appeared | PASS | `shots/workflow-320-composer-overflow.png` | Inherited physical 99bffd6 run |
| 103 | Narrow recipient validation | Invalid/empty recipient validation visible | Validation copy visible at bottom | PASS | `shots/workflow-320-composer-overflow.png` | Inherited physical 99bffd6 run |

## Final2 `35e93fa` focused retest rows

These rows supersede historical row 38. They were physically executed at exact application SHA `35e93fa108f2256999569c6dc5b53a0721f78f4d` with binary `/tmp/bloodmail-redesign-final2`.

| # | Check | Expected | Actual | Result | Evidence | Provenance |
|---:|---|---|---|---|---|---|
| 104 | 320 attachment filename ellipsis | Filename must not split mid-word; extension and size metadata remain visible | `sync-....pdf`/`sync-…pdf`-style single-line middle ellipsis preserved the `.pdf` extension and `469 KB` size; no mid-word split | PASS | `final-shots/final2-320-attachment-ellipsis.png` | Retested physically at final SHA 35e93fa |
| 105 | 320 attachment Open/Preview | Narrow `Open` action opens attachment preview | Preview dialog opened from the narrow row | PASS | `final-shots/final2-320-attachment-open-preview.png` | Retested physically at final SHA 35e93fa |
| 106 | Narrow composer/wide rail regression sanity | 320 composer Send remains fully visible and wide vector rail icons do not regress | Send demo remained fully visible at 320; wide vector rail icons rendered without clipping | PASS | `final-shots/final2-320-composer-send-fit.png`, `final-shots/final2-wide-vector-rail.png` | Retested physically at final SHA 35e93fa |

## Final3 `2e6aa35` lazy-snippet performance retest rows

These supplemental rows were physically executed at exact application SHA `2e6aa3506085266aeeb42917cdec2bba08a31efb` with binary `/tmp/bloodmail-redesign-final3`. They do not invalidate prior rows.

| # | Check | Expected | Actual | Result | Evidence | Provenance |
|---:|---|---|---|---|---|---|
| 107 | 50k scaled row snippets | Lazy/materialized snippets still render readably in visible rows | Visible scaled rows showed readable `Deterministic synthetic snippet … resize and search fixtures` text, not blanks | PASS | `final-shots/final3-50k-snippets-visible.png` | Retested physically at final SHA 2e6aa35 |
| 108 | Exact scaled search | `Scaled conversation 12345` finds correct row/thread | Exact correct thread was found and opened | PASS | `final-shots/final3-exact-search-12345.png` | Retested physically at final SHA 2e6aa35 |
| 109 | Snippet-text search | `resize and search fixtures` finds multiple rows | Multiple consecutive scaled rows were found | PASS | `final-shots/final3-snippet-search-multiple.png` | Retested physically at final SHA 2e6aa35 |
| 110 | 320 attachment ellipsis regression | Middle-ellipsis attachment fix remains present | Narrow attachment row still showed single-line middle ellipsis preserving `.pdf`, `469 KB`, and `Open` | PASS | `final-shots/final3-320-attachment-ellipsis.png` | Retested physically at final SHA 2e6aa35 |

## Final3aed `3aedb9a` visual/responsive supplement rows

Rows 111–117 are preserved honestly as a staged-hash-mismatch series. They were executed against final4/`1cd5836` bits (`b6b47a04…`) because the prior handoff mislabeled those bits as final `3aedb9a`; they are not exact-final validation rows. Rows 118–125 supersede them using the corrected exact final `3aedb9a` binary SHA256 `f1757315a6568cb64a7d534c6bc4afc468fd1f5dded02c9b8467c66df82be191`. Because corrected captures reused the same output filenames, rows 111–117 are provenance records only; their original mismatch screenshots are not preserved as exact-final evidence.

| # | Check | Expected | Actual | Result | Evidence | Provenance |
|---:|---|---|---|---|---|---|
| 111 | Exact final binary identity | Exact supplied SHA256 before/after | After correcting the local exact-name artifact copy, SHA256 was `b6b47a040511e7ea26fe2155f3acf44307de10cb0a7c5dda4e6012d2c2f7a536` before/after | SUPERSEDED | `final3aed-evidence/binary-sha-start.txt`, `final3aed-evidence/binary-sha-end.txt` | STAGED-HASH MISMATCH: actually final4/1cd5836 bits, not exact final 3aedb9a |
| 112 | 1280 dark account rows | Account rows intentionally split local part/domain without mid-word wrapping | `ada`/`bloodmail.dev`, `ada`/`work.example`, and `empty`/`bloodmail.dev` rendered on clean two-line rows without broken words | SUPERSEDED | `final-shots/static-final3aed-dark-1280.png` | STAGED-HASH MISMATCH: actually final4/1cd5836 bits, not exact final 3aedb9a |
| 113 | 1280 light account rows | Same split-account behavior in light theme | Light theme showed the same clean two-line account rows and compact badges | SUPERSEDED | `final-shots/static-final3aed-light-1280.png` | STAGED-HASH MISMATCH: actually final4/1cd5836 bits, not exact final 3aedb9a |
| 114 | 320 dark narrow sender rows | Sender names do not wrap; priority/attachment metadata is compact | Narrow rows kept senders on one line or ellipsized them; `! High`, `1 file`, and `2 files` metadata compacted without sender wrapping | SUPERSEDED | `final-shots/static-final3aed-dark-320.png` | STAGED-HASH MISMATCH: actually final4/1cd5836 bits, not exact final 3aedb9a |
| 115 | Compact unread badge ceiling | Large unread counts render as compact `999+` badges without overflow | 100k fixture showed compact `999+` folder/account/unified badges with no clipping | SUPERSEDED | `final-shots/final3aed-100k-badge-ceiling.png` | STAGED-HASH MISMATCH: actually final4/1cd5836 bits, not exact final 3aedb9a |
| 116 | Exact-final responsive before/after pairs | Exact physical 320/390/768/1280/1440 dark+light full-window final captures and baseline side pairs | All ten exact-final side pairs were refreshed with full native windows and geometry evidence | SUPERSEDED | `final-shots/final3aed-side-{320,390,768,1280,1440}-{dark,light}.png`, `final3aed-evidence/static-geometry.txt` | STAGED-HASH MISMATCH: actually final4/1cd5836 bits, not exact final 3aedb9a |
| 117 | Exact-final workflow captures | Search, compose validation, attachments, and settings render correctly on exact final bits | Fresh exact-final workflow captures showed search/result, composer validation, attachment row/preview affordance, and settings without clipping | SUPERSEDED | `final-shots/final3aed-workflow-search.png`, `final3aed-workflow-compose.png`, `final3aed-workflow-attachments.png`, `final3aed-workflow-settings.png` | STAGED-HASH MISMATCH: actually final4/1cd5836 bits, not exact final 3aedb9a |


| # | Check | Expected | Actual | Result | Evidence | Provenance |
|---:|---|---|---|---|---|---|
| 118 | Corrected exact final binary identity | Correct exact `3aedb9a` SHA256 before/after | `f1757315a6568cb64a7d534c6bc4afc468fd1f5dded02c9b8467c66df82be191` before/after | PASS | `final3aed-evidence/binary-sha-corrected-start.txt`, `final3aed-evidence/binary-sha-corrected-end.txt` | Retested physically at corrected final SHA 3aedb9a |
| 119 | 1280 dark/light account rows | Split local part/domain rows remain correct on exact final bits | Corrected 1280 dark and light captures show clean two-line account rows without mid-word wrapping | PASS | `final-shots/static-final3aed-dark-1280.png`, `final-shots/static-final3aed-light-1280.png` | Retested physically at corrected final SHA 3aedb9a |
| 120 | 320 dark narrow sender/metadata rows | Sender names do not wrap; metadata compacts below 500px | Senders stayed one-line or ellipsized; priority compacted to `!` and attachment metadata to the compact icon without sender wrapping | PASS | `final-shots/static-final3aed-dark-320.png` | Retested physically at corrected final SHA 3aedb9a |
| 121 | 320 light narrow sender/metadata rows | Same corrected narrow-row behavior in light theme | Light 320 rows showed the same compact metadata and no sender-name wrapping | PASS | `final-shots/static-final3aed-light-320.png` | Retested physically at corrected final SHA 3aedb9a |
| 122 | 390 dark narrow sender/metadata rows | Sender names do not wrap; metadata compacts below 500px | Dark 390 rows showed compact `!`/attachment-icon metadata and no sender-name wrapping | PASS | `final-shots/static-final3aed-dark-390.png` | Retested physically at corrected final SHA 3aedb9a |
| 123 | 390 light narrow sender/metadata rows | Same corrected narrow-row behavior in light theme | Light 390 rows showed compact metadata and no sender-name wrapping | PASS | `final-shots/static-final3aed-light-390.png` | Retested physically at corrected final SHA 3aedb9a |
| 124 | Corrected compact unread badge ceiling | Large counts render as compact `999+` on exact final bits | Corrected 100k fixture showed compact `999+` badges without clipping | PASS | `final-shots/final3aed-100k-badge-ceiling.png`, `final3aed-evidence/geometry-scale-corrected.txt` | Retested physically at corrected final SHA 3aedb9a |
| 125 | Corrected exact-final responsive before/after pairs | Exact physical 320/390/768/1280/1440 dark+light full-window final captures and baseline side pairs | All ten side pairs were refreshed using corrected exact f175 final bits and correct final/baseline window mapping | PASS | `final-shots/final3aed-side-{320,390,768,1280,1440}-{dark,light}.png`, `final3aed-evidence/static-geometry-corrected.txt` | Retested physically at corrected final SHA 3aedb9a |
## Superseded defect status

Historical row 38 accurately records that `9972c51` broke `sync-plan.pdf` mid-word at 320px. Final2 rows 104–106 supersede that failure: the filename now uses middle ellipsis preserving the extension, narrow metadata shows size, and `Open` opens preview. No current confirmed defect was found in this focused final2 retest.

## Fixed categories confirmed at final SHA `9972c51` and final2 `35e93fa`

- Account emails now ellipsize instead of breaking mid-word.
- Attachment Preview opens.
- Attachment export requires explicit confirmation and writes the local synthetic file.
- Refresh Cancel executes and shows the cancellation notice.
- The 320px composer Send control remains fully visible with Cc/Bcc expanded and an attachment added.

## Evidence index

- Corrected exact-final before/after full-window pairs: `final-shots/final3aed-side-{320,390,768,1280,1440}-{dark,light}.png`
- Prior before/after exact full-window pairs: `final-shots/side-{320,390,768,1280,1440}-{dark,light}.png`
- Static contact sheet: `final-shots/final-static-contact-sheet.jpg`
- Workflow captures: `final-shots/workflow-*.png`
- Legacy inherited workflow captures: `shots/`
- Automated gates: `final-evidence/blood-check.log`, `final-evidence/blood-test.log`
- Geometry: `final-evidence/static-geometry.txt`

## Honest gaps

- I did not repeat every inherited interaction at final SHA; inherited rows are explicitly labeled.
- I did not perform a complete Tab-order/focus-ring audit.
- I did not test corrupt state/draft recovery.
- I do not claim live IME support.
- Exact input-to-present search latency was not measured.
- Full before/after side-by-side width/theme pairs were refreshed for exact final `3aedb9a` as `final3aed-side-*`; older pairs remain transparently labeled historical.
- I did not refresh exact-final account-switch, failure/retry, or search/compose/attachment/settings workflow captures in the corrected f175 supplement; those interactions remain covered by inherited rows. The corrected supplement prioritizes the actual narrow-row delta plus account/badge and responsive evidence. Earlier final3aed workflow files captured during the staged-hash mixup were removed rather than presented as exact-final evidence.

