# BloodMail redesign physical interaction matrix

Date: 2026-12-30  
Redesign source: `99bffd63b27e3733aef7fd655422c52a1aae61b5`  
Redesign binary: `/tmp/bloodmail-redesign6`  
Redesign SHA256 before/after: `7d7574bf13460c758ca369070497928e68c74f11b7612cca987900d8b74f54cd`  
Baseline binary: `/tmp/bloodmail-final-e03cbf7`  
Baseline SHA256 before/after: `876347c5426f2587e2b1f3218855e489009a44385f91b15eee0ac4219eb0fb4e`  
Recording: `/home/ubuntu/screencasts/rec-8b8b41d6-84de-4b98-96eb-a7bb19e4a041/rec-8b8b41d6-84de-4b98-96eb-a7bb19e4a041-edited.mp4`  
Screenshots: `/tmp/mail-redesign/testing/shots/`  
Geometry evidence: `/tmp/mail-redesign/testing/evidence/static-geometry.txt`

Synthetic deterministic fixtures only. No real accounts, credentials, network, OAuth, secrets, or sends.

**Result count: 91 PASS / 4 FAIL / 1 BLOCKED (96 rows).**

`blood check` passed. `blood test` executed 160/160 passing tests in this checkout. The request mentions preserving 155/155; the current branch actually reports 160/160, so I am reporting the exact observed count rather than forcing the older number.

## Row-level matrix

| # | Check | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Redesign binary hash stability | Exact supplied hash before/after | `7d7574bf13460c758ca369070497928e68c74f11b7612cca987900d8b74f54cd` before/after | PASS | `evidence/binary-sha-start.txt`, `evidence/binary-sha-end.txt` |
| 2 | Baseline binary hash stability | Exact supplied hash before/after | `876347c5426f2587e2b1f3218855e489009a44385f91b15eee0ac4219eb0fb4e` before/after | PASS | `evidence/binary-sha-start.txt`, `evidence/binary-sha-end.txt` |
| 3 | Blood check | `blood check` passes | `ok: check` | PASS | `evidence/blood-check.log` |
| 4 | Blood tests | Automated tests pass | 160/160 passed | PASS | `evidence/blood-test.log` |
| 5 | Exact physical 320 width | wmctrl width exactly 320 | `320x800` recorded | PASS | `evidence/static-geometry.txt`, `shots/static-redesign-dark-320.png` |
| 6 | Exact physical 390 width | wmctrl width exactly 390 | `390x800` recorded | PASS | `evidence/static-geometry.txt`, `shots/static-redesign-dark-390.png` |
| 7 | Exact physical 768 width | wmctrl width exactly 768 | `768x800` recorded | PASS | `evidence/static-geometry.txt`, `shots/static-redesign-dark-768.png` |
| 8 | Exact physical 1280 width | wmctrl width exactly 1280 | `1280x800` recorded | PASS | `evidence/static-geometry.txt`, `shots/static-redesign-dark-1280.png` |
| 9 | Exact physical 1440 width | wmctrl width exactly 1440 | `1440x800` recorded | PASS | `evidence/static-geometry.txt`, `shots/static-redesign-dark-1440.png` |
| 10 | Full-window capture dimensions | Captures are full exact windows, not partial crops | Static images identify as exact widths x 800 | PASS | `evidence/image-dimensions.txt` |
| 11 | 320 dark inbox fit | Narrow inbox usable without horizontal overflow | Search, rows, and bottom toolbar fit | PASS | `shots/static-redesign-dark-320.png`, `shots/side-320-dark.png` |
| 12 | 320 light inbox fit | Narrow light inbox usable | Search, rows, and bottom toolbar fit | PASS | `shots/static-redesign-light-320.png`, `shots/side-320-light.png` |
| 13 | 390 dark inbox fit | Narrow inbox usable | Rows and controls fit | PASS | `shots/static-redesign-dark-390.png`, `shots/side-390-dark.png` |
| 14 | 390 light inbox fit | Narrow light inbox usable | Rows and controls fit | PASS | `shots/static-redesign-light-390.png`, `shots/side-390-light.png` |
| 15 | 768 dark responsive layout | Compact layout remains usable | List/rail compressed but usable | PASS | `shots/static-redesign-dark-768.png`, `shots/side-768-dark.png` |
| 16 | 768 light responsive layout | Compact light layout remains usable | List/rail compressed but usable | PASS | `shots/static-redesign-light-768.png`, `shots/side-768-light.png` |
| 17 | 1280 dark hierarchy | Navigation/list/reader hierarchy visible | Three-region hierarchy visible | PASS | `shots/static-redesign-dark-1280.png`, `shots/side-1280-dark.png` |
| 18 | 1280 light hierarchy | Navigation/list/reader hierarchy visible | Three-region hierarchy visible | PASS | `shots/static-redesign-light-1280.png`, `shots/side-1280-light.png` |
| 19 | 1440 dark hierarchy | Wide layout uses space without overlap | Navigation/list/reader visible | PASS | `shots/static-redesign-dark-1440.png`, `shots/side-1440-dark.png` |
| 20 | 1440 light hierarchy | Wide light layout uses space without overlap | Navigation/list/reader visible | PASS | `shots/static-redesign-light-1440.png`, `shots/side-1440-light.png` |
| 21 | True-black dark theme | Dark UI is true-black style, not low-contrast gray mockup | Dense true-black surfaces visible | PASS | `shots/static-redesign-dark-1280.png` |
| 22 | Light-theme legibility | Light theme remains legible | Light surfaces/text readable | PASS | `shots/static-redesign-light-1280.png` |
| 23 | Navigation rail and folder unread badges | Rail/folder badges visible | Folder rows and numeric badges visible | PASS | `shots/static-redesign-dark-1280.png` |
| 24 | Sender/avatar initials | Rows show senders and avatar initials | Avatar initials and sender names visible | PASS | `shots/static-redesign-dark-1280.png` |
| 25 | Subject/preview/date hierarchy | Rows show subject, preview, date | Dense row hierarchy visible | PASS | `shots/static-redesign-dark-1280.png` |
| 26 | Unread/bold independent of selection | Unread styling does not depend only on selection | Unread dot/bold visible on selected row after `u` | PASS | `shots/workflow-star-unread.png` |
| 27 | Account email text wrapping | Account emails should ellipsize or wrap at sane boundaries | Emails visibly break mid-word (`ada@bl oodmail .dev`, `ada@wor k.exampl e`) at 1280 | **FAIL** | `shots/workflow-search-exact.png`, `shots/static-redesign-dark-1280.png` |
| 28 | 50k fixture load | Large deterministic corpus loads | 50k redesign instance loaded | PASS | `shots/static-redesign-dark-1280.png` |
| 29 | Search accepts input | Typed query appears | Query text/chip appeared | PASS | `shots/workflow-search-exact.png` |
| 30 | Exact search result | Exact synthetic thread found | `Scaled conversation 12345` found | PASS | `shots/workflow-search-exact.png` |
| 31 | Broad search result set | Broader query returns multiple matching rows | `scaled conversation 123` returned multiple rows | PASS | recording |
| 32 | Search highlighting | Matches visually distinguished | Matched subjects used accent/highlight styling | PASS | `shots/workflow-search-zoom.png` |
| 33 | Clear search | Clearing removes query input | Input/chip cleared | PASS | recording |
| 34 | Post-clear list continuity | Clearing does not blank/duplicate list | Continuous rows remained around selected item | PASS | recording |
| 35 | Keyboard Down selection | Down moves selected row | Selection advanced to next scaled conversation | PASS | recording |
| 36 | Enter/thread open | Enter/selection opens reader | Reader opened selected thread | PASS | `shots/static-redesign-dark-1280.png` |
| 37 | Thread subject in reader | Reader shows correct subject | Correct thread subject displayed | PASS | `shots/static-redesign-dark-1280.png` |
| 38 | Thread body in reader | Reader shows deterministic body text | Body rendered | PASS | `shots/static-redesign-dark-1280.png` |
| 39 | Thread collapse | Collapse hides older messages | `1 older messages hidden` appeared | PASS | `shots/workflow-thread-collapsed.png` |
| 40 | Thread expand affordance | Collapsed thread offers Expand | Expand button visible | PASS | `shots/workflow-thread-collapsed.png` |
| 41 | Reply composer opens | Reply action opens composer | Reply composer opened | PASS | `shots/workflow-reply-composer.png` |
| 42 | Reply recipient prefill | Reply recipient prefilled | Sender chip prefilled in To | PASS | `shots/workflow-reply-composer.png` |
| 43 | Multiline reply body | Body accepts multiline text | Two lines typed into reply body | PASS | recording |
| 44 | Draft autosave notice | Local draft autosave appears | `Draft autosaved locally` appeared | PASS | recording |
| 45 | Ctrl+Enter mock send | Valid reply sends once locally | Composer closed and Sent opened | PASS | `shots/workflow-send-mock-sent.png` |
| 46 | Sent row | Sent list contains sent reply | Sent row visible | PASS | `shots/workflow-send-mock-sent.png` |
| 47 | Reply All composer opens | Reply-all action opens composer | Reply-all composer opened | PASS | `shots/workflow-replyall-self-excluded.png` |
| 48 | Reply All To recipient | Original sender in To | `mina@anomaly.example` in To | PASS | `shots/workflow-replyall-self-excluded.png` |
| 49 | Reply All Cc recipient | Team recipient preserved in Cc | `team@bloodmail.dev` in Cc | PASS | `shots/workflow-replyall-self-excluded.png` |
| 50 | Reply All excludes active self | Active account absent from recipients | No `ada@bloodmail.dev` recipient chip visible | PASS | `shots/workflow-replyall-self-excluded.png` |
| 51 | Escape discard confirmation | Escape on dirty composer offers discard/keep choice | Inline discard confirmation appeared | PASS | recording |
| 52 | Discard closes composer | Discard abandons composer | Composer closed | PASS | recording |
| 53 | Forward composer opens | Forward action opens composer | Forward composer opened | PASS | `shots/workflow-forward-validation.png` |
| 54 | Forward subject prefill | Forwarded subject is prefilled | `Fwd:` subject visible | PASS | `shots/workflow-forward-validation.png` |
| 55 | Missing-recipient validation | Empty recipient cannot send | Validation message visible | PASS | `shots/workflow-forward-validation.png` |
| 56 | Invalid recipient rejection | Invalid address rejected | `not-an-email` remained invalid; no send | PASS | recording |
| 57 | Invalid draft preserved | Rejection preserves draft text/recipient | Draft remained open with invalid recipient | PASS | recording |
| 58 | Valid recipient accepted | Valid synthetic recipient accepted | `forwardtest@example.com` accepted | PASS | recording |
| 59 | Forward mock send | Forward sends locally | Sent list opened after Ctrl+Enter | PASS | recording |
| 60 | Archive action | Archive removes/archives selected conversation | Archived notice appeared | PASS | recording |
| 61 | Undo notice | Archive exposes Undo | Undo action visible in notice | PASS | recording |
| 62 | Undo restoration | Undo restores local action | `Local action undone` appeared | PASS | recording |
| 63 | Star toggle | `s` stars selected row | Star indicator appeared | PASS | `shots/workflow-star-unread.png` |
| 64 | Unread toggle | `u` marks row unread | Unread notice and state appeared | PASS | `shots/workflow-star-unread.png` |
| 65 | Unread dot/bold rendering | Unread state visibly distinct | Blue dot/bold row visible | PASS | `shots/workflow-star-unread.png` |
| 66 | First multi-select selection | Row checkbox selects first conversation | `1 selected` appeared | PASS | recording |
| 67 | Second multi-select selection | Second row can join selection | `2 selected` appeared | PASS | `shots/workflow-multiselect.png` |
| 68 | Bulk action bar | Multi-select exposes bulk actions | Bulk bar with archive/read/star/trash/label controls appeared | PASS | `shots/workflow-multiselect.png` |
| 69 | Bulk star action | Bulk star applies to selected conversations | `Starred selected conversations` notice appeared | PASS | recording |
| 70 | Personal account switch | Selecting personal account switches mailbox | Personal account became active and counts changed | PASS | `shots/workflow-account-personal.png` |
| 71 | Empty Fixture account | Empty account is selectable | Empty Fixture became active | PASS | `shots/workflow-empty-account.png` |
| 72 | Empty-account truthful state | Zero conversations truthfully shown with actionable copy | `No conversations` and guidance shown | PASS | `shots/workflow-empty-account.png` |
| 73 | Empty account clears stale reader | No stale selected thread remains | Reader showed `No conversation selected` | PASS | `shots/workflow-empty-account.png` |
| 74 | Unified restore | Unified selection restores unified mail | Unified inbox restored | PASS | recording |
| 75 | Settings open | Gear opens settings | Settings panel opened | PASS | `shots/workflow-settings-dark.png` |
| 76 | Theme cycle to System | Theme control cycles | Dark changed to System | PASS | recording |
| 77 | Theme cycle to Light | Theme control applies light theme | Entire app became light | PASS | `shots/workflow-settings-light.png` |
| 78 | Density control | Density cycles | Comfortable changed to Compact | PASS | `shots/workflow-settings-accessibility.png` |
| 79 | High-contrast control | High contrast toggles | Off changed to On | PASS | `shots/workflow-settings-accessibility.png` |
| 80 | Zoom control | Text zoom cycles | 100% changed to 115% | PASS | `shots/workflow-settings-accessibility.png` |
| 81 | Escape ordering in settings | Escape closes settings before underlying views | Settings closed; underlying reader stayed open | PASS | recording |
| 82 | Offline fixture state | Sync-state control reaches Offline | Settings/status showed Offline | PASS | recording |
| 83 | Offline banner and Reconnect | Offline state exposes truthful banner/action | `Offline demo mode · local fixture only` and Reconnect visible | PASS | `shots/workflow-offline-banner.png` |
| 84 | Offline retry honesty | Retry does not fake account recovery | Completion notice appeared while explicit Offline state remained | PASS | recording |
| 85 | Failure banner | Failed sync state is visible | `Demo sync failure state · local data remains available` shown | PASS | `shots/workflow-sync-failure.png` |
| 86 | Narrow reader back | Narrow reader back control returns to list | Bottom/back control returned to list | PASS | `shots/workflow-320-list.png` |
| 87 | Narrow bottom toolbar | Bottom toolbar exists at 320 | Menu/compose/unified/refresh/settings icons visible | PASS | `shots/narrow-bottom-zoom.png` |
| 88 | Narrow search | Search accepts/filters at 320 | `design` query found design thread | PASS | recording |
| 89 | Narrow full-width composer | Compose opens full width at 320 | New-message composer filled width | PASS | `shots/workflow-320-composer-collapsed.png` |
| 90 | Narrow Cc/Bcc expansion | Cc/Bcc collapsed row expands | Separate Cc and Bcc rows appeared | PASS | `shots/workflow-320-composer-cc-bcc.png` |
| 91 | Composer synthetic attachment | Synthetic attachment can be added | `demo-attachment-1.txt` and Remove appeared | PASS | `shots/workflow-320-composer-overflow.png` |
| 92 | Narrow recipient validation | Invalid/empty recipient validation visible | Validation copy visible at bottom | PASS | `shots/workflow-320-composer-overflow.png` |
| 93 | Narrow composer vertical fit | Send control must remain fully visible at 320x800 | Bottom blue send control was clipped to a thin strip after attachment/validation content | **FAIL** | `shots/workflow-320-composer-overflow.png` |
| 94 | Attachment Preview button | Preview opens preview UI | Repeated direct clicks on Preview produced no visible change | **FAIL** | `shots/workflow-cancel-nonfunctional.png` shows same attachment row; recording |
| 95 | Attachment export UI | Export confirmation reachable | Could not reach export because Preview did not open | **BLOCKED** | recording |
| 96 | Refresh Cancel execution | Cancel cancels syncing state | Reproducible direct clicks on visible Cancel left status/banner as Syncing | **FAIL** | `shots/workflow-cancel-nonfunctional.png` |

## Confirmed defects requiring product/code attention

1. **Account emails break mid-word in the redesigned navigation.** At physical 1280 width, the account list renders strings such as `ada@bl oodmail .dev` and `ada@wor k.exampl e`. This violates the requested no broken-word truncation standard. Evidence: `shots/workflow-search-exact.png`, `shots/static-redesign-dark-1280.png`.
2. **Attachment `Preview` appears nonfunctional.** In the core fixture thread `Gmail history checkpoints`, the attachment row `sync-plan.pdf` renders with a Preview button, but repeated computer-tool and direct `xdotool` clicks produced no visible preview or state change. Consequently export UI could not be reached. Evidence: recording; attachment row also visible in `shots/workflow-cancel-nonfunctional.png`.
3. **320px composer bottom overflow/clipping.** At exact physical `320x800`, after expanding Cc/Bcc and adding the synthetic attachment, the bottom send control is clipped to a thin blue strip. Evidence: `shots/workflow-320-composer-overflow.png`.
4. **Visible refresh `Cancel` did not execute.** With a manually cycled Syncing fixture state and no modal/draft prompt blocking input, repeated computer-tool and direct native clicks on the visible Cancel control left `Demo · Syncing` and `Refreshing deterministic demo data…` unchanged. Evidence: `shots/workflow-cancel-nonfunctional.png`, recording.

## Evidence index

- Before/after side-by-side pairs, exact physical widths and both themes:
  - `shots/side-320-dark.png`, `shots/side-320-light.png`
  - `shots/side-390-dark.png`, `shots/side-390-light.png`
  - `shots/side-768-dark.png`, `shots/side-768-light.png`
  - `shots/side-1280-dark.png`, `shots/side-1280-light.png`
  - `shots/side-1440-dark.png`, `shots/side-1440-light.png`
- Static contact sheet: `shots/redesign-static-contact-sheet.jpg`
- Geometry: `evidence/static-geometry.txt`, `evidence/geometry-workflow-1280.txt`, `evidence/geometry-workflow-320.txt`
- Automated gates: `evidence/blood-check.log`, `evidence/blood-test.log`
- Full screenshot set: `shots/`

## Honest gaps

- I did not perform a complete Tab-order/focus-ring audit.
- I did not test corrupt state/draft recovery.
- I did not claim live IME support.
- Attachment export is blocked by the Preview defect rather than independently failed.
- The exact input-to-present latency was not measured.
