# Native screenshot atlas

All captures are real Linux native windows rendered by the Blood application. They use deterministic synthetic fixtures and isolated preference/state files. No real mailbox content, credentials, or personal data appears. The committed images are cropped only to remove the external desktop panel and losslessly recompressed.

The full row-level atlas is in [`../evidence/2026-12-30-polish/native/shots/`](../evidence/2026-12-30-polish/native/shots/) and the final Undo addendum atlas is in [`../evidence/2026-12-30-polish/native/undo-addendum/shots/`](../evidence/2026-12-30-polish/native/undo-addendum/shots/).




## January 2 calendar/design round

These captures are exact-final native windows for validation binary SHA256 `b61fe9e37a6131fef1df469f03b9764734ac5d65f299fcfb0dd5516b6c8229e2`. Calendar interactions were driven by real keyboard input: Ctrl/Cmd+2 opened Calendar, `M`/`D` switched modes, and Down selected a fixture event. Static captures cover 320/390/480/768/1280/1440/1920 in both themes; interaction captures cover the requested 320/480/768/1280/1920 set in both themes. Raw files are in [`../evidence/2027-01-02-calendar-design/native/`](../evidence/2027-01-02-calendar-design/native/) and the validation report is [`validation-calendar-design-jan02-linux.md`](validation-calendar-design-jan02-linux.md).

| Mailbox static evidence | Capture |
|---|---|
| 320 dark with compact truthful label chips | ![320 dark](../evidence/2027-01-02-calendar-design/native/static/static-after-320-dark.png) |
| 480 light responsive mailbox | ![480 light](../evidence/2027-01-02-calendar-design/native/static/static-after-480-light.png) |
| 1280 dark three-pane mailbox | ![1280 dark](../evidence/2027-01-02-calendar-design/native/static/static-after-1280-dark.png) |
| 1920 light desktop mailbox | ![1920 light](../evidence/2027-01-02-calendar-design/native/static/static-after-1920-light.png) |

| Calendar interaction evidence | Capture |
|---|---|
| 320 dark compact week agenda | ![Week 320 dark](../evidence/2027-01-02-calendar-design/native/interactions/calendar-week-320-dark.png) |
| 320 dark compact month indicators | ![Month 320 dark](../evidence/2027-01-02-calendar-design/native/interactions/calendar-month-320-dark.png) |
| 1280 light week agenda | ![Week 1280 light](../evidence/2027-01-02-calendar-design/native/interactions/calendar-week-1280-light.png) |
| 1280 dark keyboard-selected day detail | ![Day detail 1280 dark](../evidence/2027-01-02-calendar-design/native/interactions/calendar-day-detail-1280-dark.png) |
| 1920 dark wide week grid | ![Week 1920 dark](../evidence/2027-01-02-calendar-design/native/interactions/calendar-week-1920-dark.png) |
| 1920 light wide month grid | ![Month 1920 light](../evidence/2027-01-02-calendar-design/native/interactions/calendar-month-1920-light.png) |

## January 2 renderer-floor/content-surface round

These are real native windows for validation binary SHA256 `56b62bab6a89bc43128e35993e64e8bb6a693f36605f1803cf2a82b9eb717635`. They show the first scoped visual-design slice: a prominent sidebar compose action, truthful plain-`N` shortcut, neutral host-clear workspace surfaces, and stronger sender/subject scan hierarchy. Static width/theme captures were made on isolated Xvfb to avoid racing the measurement display; they are real application windows, not mockups. Raw files are in [`../evidence/2027-01-02-render-floor/native/`](../evidence/2027-01-02-render-floor/native/) and the validation report is [`validation-render-floor-jan02-linux.md`](validation-render-floor-jan02-linux.md).

| Width/theme | Capture |
|---|---|
| 320 dark | ![320 dark](../evidence/2027-01-02-render-floor/native/static-after-320-dark.png) |
| 320 light | ![320 light](../evidence/2027-01-02-render-floor/native/static-after-320-light.png) |
| 480 dark | ![480 dark](../evidence/2027-01-02-render-floor/native/static-after-480-dark.png) |
| 480 light | ![480 light](../evidence/2027-01-02-render-floor/native/static-after-480-light.png) |
| 768 dark | ![768 dark](../evidence/2027-01-02-render-floor/native/static-after-768-dark.png) |
| 768 light | ![768 light](../evidence/2027-01-02-render-floor/native/static-after-768-light.png) |
| 1280 dark | ![1280 dark](../evidence/2027-01-02-render-floor/native/static-after-1280-dark.png) |
| 1280 light | ![1280 light](../evidence/2027-01-02-render-floor/native/static-after-1280-light.png) |
| 1920 dark | ![1920 dark](../evidence/2027-01-02-render-floor/native/static-after-1920-dark.png) |
| 1920 light | ![1920 light](../evidence/2027-01-02-render-floor/native/static-after-1920-light.png) |

| Interaction evidence | Capture |
|---|---|
| Plain `N` opens the composer after list focus | ![Plain N composer](../evidence/2027-01-02-render-floor/native/plain-n-compose-proof.png) |

## January 2 product-quality/capacity round

These captures are exact-final native windows for application commit `6a5d367d118722f202e7e3777a875b5d8c7444e8` and binary SHA256 `d7652e352a7d6b65e0d8cbad9d3afe798a7fc0bbff38b299a2593ddc8b09615b`. Round-start before captures are retained under `native/superseded-prefinal8/static-before/`; final10 captures are in `native/static-after/`. The exact final10 atlas covers 320/390/480/768/1280/1440/1920 px in dark and light. Lossless pixel comparisons, hashes, drivers, crops, and row-level status are in [`../evidence/2027-01-02-product-quality/native/`](../evidence/2027-01-02-product-quality/native/). The contaminated superseded pre-final8 768-light capture is excluded from final verdicts. Because the static capture fixture is the unchanged resident mock corpus rather than a realistic lazy corpus, the final10 static width/theme PNGs are byte-identical to the final8 static captures; the interaction atlas below is what proves the realistic reader fix.

| Width/theme | Round-start before | Exact final10 |
|---|---|---|
| 320 dark | ![320 dark before](../evidence/2027-01-02-product-quality/native/superseded-prefinal8/static-before/static-before-320-dark.png) | ![320 dark final](../evidence/2027-01-02-product-quality/native/static-after/static-after-320-dark.png) |
| 320 light | ![320 light before](../evidence/2027-01-02-product-quality/native/superseded-prefinal8/static-before/static-before-320-light.png) | ![320 light final](../evidence/2027-01-02-product-quality/native/static-after/static-after-320-light.png) |
| 480 dark | ![480 dark before](../evidence/2027-01-02-product-quality/native/superseded-prefinal8/static-before/static-before-480-dark.png) | ![480 dark final](../evidence/2027-01-02-product-quality/native/static-after/static-after-480-dark.png) |
| 480 light | ![480 light before](../evidence/2027-01-02-product-quality/native/superseded-prefinal8/static-before/static-before-480-light.png) | ![480 light final](../evidence/2027-01-02-product-quality/native/static-after/static-after-480-light.png) |
| 768 dark | ![768 dark before](../evidence/2027-01-02-product-quality/native/superseded-prefinal8/static-before/static-before-768-dark.png) | ![768 dark final](../evidence/2027-01-02-product-quality/native/static-after/static-after-768-dark.png) |
| 768 light | ![768 light before](../evidence/2027-01-02-product-quality/native/superseded-prefinal8/static-before/static-before-768-light.png) | ![768 light final](../evidence/2027-01-02-product-quality/native/static-after/static-after-768-light.png) |
| 1280 dark | ![1280 dark before](../evidence/2027-01-02-product-quality/native/superseded-prefinal8/static-before/static-before-1280-dark.png) | ![1280 dark final](../evidence/2027-01-02-product-quality/native/static-after/static-after-1280-dark.png) |
| 1280 light | ![1280 light before](../evidence/2027-01-02-product-quality/native/superseded-prefinal8/static-before/static-before-1280-light.png) | ![1280 light final](../evidence/2027-01-02-product-quality/native/static-after/static-after-1280-light.png) |
| 1920 dark | ![1920 dark before](../evidence/2027-01-02-product-quality/native/superseded-prefinal8/static-before/static-before-1920-dark.png) | ![1920 dark final](../evidence/2027-01-02-product-quality/native/static-after/static-after-1920-dark.png) |
| 1920 light | ![1920 light before](../evidence/2027-01-02-product-quality/native/superseded-prefinal8/static-before/static-before-1920-light.png) | ![1920 light final](../evidence/2027-01-02-product-quality/native/static-after/static-after-1920-light.png) |

| Product-quality evidence | Capture |
|---|---|
| 100% sidebar-footer crop before footer fix | ![Sidebar before](../evidence/2027-01-02-product-quality/native/evidence/crop-768-dark-sidebar-prefinal8.png) |
| 100% sidebar-footer crop after footer fix | ![Sidebar after](../evidence/2027-01-02-product-quality/native/evidence/crop-768-dark-sidebar-after.png) |
| 100% wide sidebar-footer crop after footer fix | ![Wide sidebar after](../evidence/2027-01-02-product-quality/native/evidence/crop-1920-dark-footer-after.png) |
| 100% recipient-chip crop at 320px | ![Recipient crop](../evidence/2027-01-02-product-quality/native/evidence/crop-recipient-overflow-320-100.png) |
| 100% long-search crop at 768px | ![Search crop](../evidence/2027-01-02-product-quality/native/evidence/crop-long-search-768-100.png) |
| 100% realistic-250k result crop | ![250k result crop](../evidence/2027-01-02-product-quality/native/evidence/crop-realistic-250k-search-100.png) |
| 100% realistic-250k reader crop after fix | ![250k reader crop](../evidence/2027-01-02-product-quality/native/evidence/crop-realistic-250k-reader-after-100.png) |
| Before fix: selected realistic row had an empty reader | ![Realistic empty reader before](../evidence/2027-01-02-product-quality/native/evidence/realistic100k-keyboard-selection-empty-reader.png) |
| Long mixed Cyrillic/RTL search controlled at 320px | ![Long search 320](../evidence/2027-01-02-product-quality/native/shots/final-long-search-320.png) |
| Long mixed Cyrillic/RTL search controlled at 768px | ![Long search 768](../evidence/2027-01-02-product-quality/native/shots/final-long-search-768.png) |
| Wrapped recipient chips at 320px | ![Recipients 320](../evidence/2027-01-02-product-quality/native/shots/final-recipient-overflow-320.png) |
| Wrapped recipient chips at 768px | ![Recipients 768](../evidence/2027-01-02-product-quality/native/shots/final-recipient-overflow-768.png) |
| Draft survives process restart and resumes in composer | ![Restart draft](../evidence/2027-01-02-product-quality/native/shots/draft-recovery-resumed-after-restart.png) |
| Malformed MIME import is rejected truthfully | ![Malformed MIME](../evidence/2027-01-02-product-quality/native/shots/mime-import-malformed-error.png) |
| Responsive search at 480px (isolated real X11 Xvfb capture) | ![Search 480](../evidence/2027-01-02-product-quality/native/shots/ux-search-480.png) |
| Responsive compose at 480px (isolated real X11 Xvfb capture) | ![Compose 480](../evidence/2027-01-02-product-quality/native/shots/ux-compose-480.png) |
| Realistic 100k positive search | ![100k search](../evidence/2027-01-02-product-quality/native/shots/realistic-100k-positive-search.png) |
| Realistic 250k positive search | ![250k search](../evidence/2027-01-02-product-quality/native/shots/realistic-250k-positive-search.png) |

| Workflow evidence | Capture |
|---|---|
| Desktop three-pane workflow | ![Desktop workflow](../evidence/2027-01-02-product-quality/native/shots/workflow-desktop-initial.png) |
| Composer workflow | ![Composer](../evidence/2027-01-02-product-quality/native/shots/composer-open.png) |
| Multi-select bulk actions | ![Bulk actions](../evidence/2027-01-02-product-quality/native/shots/ux-bulk-actions-desktop.png) |
| Settings/accessibility controls after scrolling | ![Settings](../evidence/2027-01-02-product-quality/native/shots/settings-scrolled.png) |
| Offline fixture state | ![Offline](../evidence/2027-01-02-product-quality/native/shots/offline-banner.png) |
| Sync failure state | ![Failure](../evidence/2027-01-02-product-quality/native/shots/failure-banner.png) |
| Empty account at 320px | ![Empty account](../evidence/2027-01-02-product-quality/native/shots/narrow-empty-account.png) |
| Corrected Trash folder scope | ![Trash folder](../evidence/2027-01-02-product-quality/native/shots/folder-trash.png) |
| Resumed draft in composer | ![Draft resumed](../evidence/2027-01-02-product-quality/native/shots/draft-resumed.png) |
| Local demo send completed into Sent | ![Sent draft](../evidence/2027-01-02-product-quality/native/shots/composer-send-demo.png) |

## January 2 UX/accessibility round

These captures are exact-final native windows for application commit `53f278231fc8ed9b087dd06c6531964e84c16fa8` and binary SHA256 `44504dd945cc819f8ba461956610cbf251e7647b1b6fd8dd3d7ee0c4cdbacdad`. Static before captures use exact prior validation binary `bfe2c74162372fd41d19bea392dc11f2a67a5e93c6bc7923189d1bd68a71bc79`. The intentional static visual delta is removal of passive empty reader attachment chrome; focus, compact multi-select, responsive compose/search, and narrow empty/error copy-layout evidence is in interaction captures. Raw hashes, pixel-difference data, drivers, and row-level status are in [`../evidence/2027-01-02-ux-accessibility/native/`](../evidence/2027-01-02-ux-accessibility/native/).

| Width/theme | Before | After |
|---|---|---|
| 320 dark | ![320 dark before](../evidence/2027-01-02-ux-accessibility/native/static-before/static-before-320-dark.png) | ![320 dark after](../evidence/2027-01-02-ux-accessibility/native/static-after/static-after-320-dark.png) |
| 320 light | ![320 light before](../evidence/2027-01-02-ux-accessibility/native/static-before/static-before-320-light.png) | ![320 light after](../evidence/2027-01-02-ux-accessibility/native/static-after/static-after-320-light.png) |
| 390 dark | ![390 dark before](../evidence/2027-01-02-ux-accessibility/native/static-before/static-before-390-dark.png) | ![390 dark after](../evidence/2027-01-02-ux-accessibility/native/static-after/static-after-390-dark.png) |
| 390 light | ![390 light before](../evidence/2027-01-02-ux-accessibility/native/static-before/static-before-390-light.png) | ![390 light after](../evidence/2027-01-02-ux-accessibility/native/static-after/static-after-390-light.png) |
| 768 dark | ![768 dark before](../evidence/2027-01-02-ux-accessibility/native/static-before/static-before-768-dark.png) | ![768 dark after](../evidence/2027-01-02-ux-accessibility/native/static-after/static-after-768-dark.png) |
| 768 light | ![768 light before](../evidence/2027-01-02-ux-accessibility/native/static-before/static-before-768-light.png) | ![768 light after](../evidence/2027-01-02-ux-accessibility/native/static-after/static-after-768-light.png) |
| 1280 dark | ![1280 dark before](../evidence/2027-01-02-ux-accessibility/native/static-before/static-before-1280-dark.png) | ![1280 dark after](../evidence/2027-01-02-ux-accessibility/native/static-after/static-after-1280-dark.png) |
| 1280 light | ![1280 light before](../evidence/2027-01-02-ux-accessibility/native/static-before/static-before-1280-light.png) | ![1280 light after](../evidence/2027-01-02-ux-accessibility/native/static-after/static-after-1280-light.png) |
| 1440 dark | ![1440 dark before](../evidence/2027-01-02-ux-accessibility/native/static-before/static-before-1440-dark.png) | ![1440 dark after](../evidence/2027-01-02-ux-accessibility/native/static-after/static-after-1440-dark.png) |
| 1440 light | ![1440 light before](../evidence/2027-01-02-ux-accessibility/native/static-before/static-before-1440-light.png) | ![1440 light after](../evidence/2027-01-02-ux-accessibility/native/static-after/static-after-1440-light.png) |
| 1920 dark | ![1920 dark before](../evidence/2027-01-02-ux-accessibility/native/static-before/static-before-1920-dark.png) | ![1920 dark after](../evidence/2027-01-02-ux-accessibility/native/static-after/static-after-1920-dark.png) |
| 1920 light | ![1920 light before](../evidence/2027-01-02-ux-accessibility/native/static-before/static-before-1920-light.png) | ![1920 light after](../evidence/2027-01-02-ux-accessibility/native/static-after/static-after-1920-light.png) |

| UX/accessibility evidence | Capture |
|---|---|
| Complete compact bulk actions at 1280px | ![Compact bulk actions](../evidence/2027-01-02-ux-accessibility/native/shots/ux-bulk-actions-desktop.png) |
| Complete compact bulk actions at 320px | ![Narrow bulk actions](../evidence/2027-01-02-ux-accessibility/native/shots/ux-bulk-actions-320.png) |
| Visible focused action | ![Focused action](../evidence/2027-01-02-ux-accessibility/native/shots/ux-focus-action-crop3x.png) |
| Visible focused thread row | ![Focused thread row](../evidence/2027-01-02-ux-accessibility/native/shots/ux-focus-thread-row-crop3x.png) |
| Enter activates focused row | ![Enter row activation](../evidence/2027-01-02-ux-accessibility/native/shots/ux-enter-activates-focused-row.png) |
| Responsive search at 320px | ![Search 320](../evidence/2027-01-02-ux-accessibility/native/shots/ux-search-320.png) |
| Responsive search at 1920px | ![Search 1920](../evidence/2027-01-02-ux-accessibility/native/shots/ux-search-1920.png) |
| Responsive compose at 320px | ![Compose 320](../evidence/2027-01-02-ux-accessibility/native/shots/ux-compose-320.png) |
| Responsive compose at 1920px | ![Compose 1920](../evidence/2027-01-02-ux-accessibility/native/shots/ux-compose-1920.png) |
| Space activates focused row | ![Space row activation](../evidence/2027-01-02-ux-accessibility/native/shots/ux-space-activates-focused-row.png) |
| Narrow empty account copy | ![Narrow empty account](../evidence/2027-01-02-ux-accessibility/native/shots/narrow-empty-account.png) |
| Concise failure banner | ![Failure banner](../evidence/2027-01-02-ux-accessibility/native/shots/failure-banner.png) |
| Offline fixture state | ![Offline banner](../evidence/2027-01-02-ux-accessibility/native/shots/offline-banner.png) |

| Exact-final workflow evidence | Capture |
|---|---|
| Unified inbox and reader | ![Unified inbox workflow](../evidence/2027-01-02-ux-accessibility/native/shots/workflow-desktop-initial.png) |
| Reply composer | ![Reply composer](../evidence/2027-01-02-ux-accessibility/native/shots/workflow-reply-composer.png) |
| Reply-all composer | ![Reply-all composer](../evidence/2027-01-02-ux-accessibility/native/shots/workflow-replyall-composer.png) |
| Forward composer | ![Forward composer](../evidence/2027-01-02-ux-accessibility/native/shots/workflow-forward-composer.png) |
| Draft resumed | ![Draft resumed](../evidence/2027-01-02-ux-accessibility/native/shots/draft-resumed.png) |
| Archive Undo | ![Archive undo](../evidence/2027-01-02-ux-accessibility/native/shots/workflow-archive-undo.png) |
| Trash Undo | ![Trash undo](../evidence/2027-01-02-ux-accessibility/native/shots/workflow-trash-undo.png) |
| Account switching | ![Work account](../evidence/2027-01-02-ux-accessibility/native/shots/account-work.png) |
| Empty account | ![Empty account](../evidence/2027-01-02-ux-accessibility/native/shots/account-empty.png) |
| Settings | ![Settings](../evidence/2027-01-02-ux-accessibility/native/shots/settings-scrolled.png) |
| Attachment export | ![Attachment export](../evidence/2027-01-02-ux-accessibility/native/shots/workflow-attachment-export-complete.png) |
| Realistic 100k search | ![Realistic 100k search](../evidence/2027-01-02-ux-accessibility/native/shots/realistic-100k-positive-search.png) |


## January 2 first-content/UX round

These captures are exact-final native windows for application commit `4b31dee8d74f93f06a592ecbbaa63e3959dfa62d` and binary SHA256 `bfe2c74162372fd41d19bea392dc11f2a67a5e93c6bc7923189d1bd68a71bc79`. They cover the refreshed 114-row physical matrix; raw hashes are in [`../evidence/2027-01-02-first-content/native/evidence/shots-sha256.txt`](../evidence/2027-01-02-first-content/native/evidence/shots-sha256.txt).

| Unified inbox | Reply composer | Forward composer |
|---|---|---|
| ![Unified inbox](../evidence/2027-01-02-first-content/native/shots/workflow-desktop-initial.png) | ![Reply composer](../evidence/2027-01-02-first-content/native/shots/workflow-reply-composer.png) | ![Forward composer](../evidence/2027-01-02-first-content/native/shots/workflow-forward-composer.png) |

| Draft resumed | Archive Undo | Search |
|---|---|---|
| ![Draft resumed](../evidence/2027-01-02-first-content/native/shots/draft-resumed.png) | ![Archive undo](../evidence/2027-01-02-first-content/native/shots/workflow-archive-undo.png) | ![Search](../evidence/2027-01-02-first-content/native/shots/workflow-search-exact.png) |

| Narrow inbox | Narrow dirty-composer confirmation | Realistic 100k search |
|---|---|---|
| ![Narrow inbox](../evidence/2027-01-02-first-content/native/shots/narrow-inbox.png) | ![Narrow discard confirmation](../evidence/2027-01-02-first-content/native/shots/narrow-composer-close-confirm.png) | ![Realistic 100k search](../evidence/2027-01-02-first-content/native/shots/realistic-100k-positive-search.png) |

| Settings | Offline state | Failure state |
|---|---|---|
| ![Settings](../evidence/2027-01-02-first-content/native/shots/settings-scrolled.png) | ![Offline state](../evidence/2027-01-02-first-content/native/shots/offline-banner.png) | ![Failure state](../evidence/2027-01-02-first-content/native/shots/failure-banner.png) |

## Core workflow

| Unified inbox/thread | Search results | Composer |
|---|---|---|
| ![Unified inbox](../evidence/2026-12-30-polish/native/shots/001_unified_inbox_threaded_reader.png) | ![Search results](../evidence/2026-12-30-polish/native/shots/014_search_results.png) | ![Composer](../evidence/2026-12-30-polish/native/shots/023_compose_new.png) |

| Attachment export | Draft recovery | Offline retry |
|---|---|---|
| ![Attachment export](../evidence/2026-12-30-polish/native/shots/022_export_confirm_armed.png) | ![Draft recovery](../evidence/2026-12-30-polish/native/shots/029_recovered_draft_body.png) | ![Offline retry](../evidence/2026-12-30-polish/native/shots/036_offline_retry_no_fake_complete.png) |

## Theme parity and accessibility

| Light settings | Light high contrast, 130% zoom, compact | Dark high contrast, 130% zoom, compact |
|---|---|---|
| ![Light theme](../evidence/2026-12-30-polish/native/shots/040_light_theme_settings.png) | ![Light high contrast](../evidence/2026-12-30-polish/native/shots/041_light_highcontrast_zoom130_compact.png) | ![Dark high contrast](../evidence/2026-12-30-polish/native/shots/042_dark_highcontrast_zoom130_compact.png) |

## Scale and compact layout

| Small window | 50k continuous scrolling | 100k continuous scrolling |
|---|---|---|
| ![Small window](../evidence/2026-12-30-polish/native/shots/044_small_window_compact_layout.png) | ![50k scrolling](../evidence/2026-12-30-polish/native/shots/049_fixture_50k_wheel_continuous.png) | ![100k scrolling](../evidence/2026-12-30-polish/native/shots/052_fixture_100k_wheel_continuous.png) |

## Final targeted Undo addendum

| Single-label Undo | Bulk Undo | 100k Undo |
|---|---|---|
| ![Label undo](../evidence/2026-12-30-polish/native/undo-addendum/shots/021_label_undo_restored.png) | ![Bulk undo](../evidence/2026-12-30-polish/native/undo-addendum/shots/025_bulk_undo_restored_selection_cleared.png) | ![100k undo](../evidence/2026-12-30-polish/native/undo-addendum/shots/034_100k_undo_restored.png) |


## Responsive width matrix

These captures use exact X11 client geometry at 1280, 768, and 320 pt widths. They are real native windows; committed derivatives are cropped/enlarged for review readability as disclosed in [`../evidence/2026-12-30-responsive/native/SCREENSHOT_PROCESSING.txt`](../evidence/2026-12-30-responsive/native/SCREENSHOT_PROCESSING.txt).

| 1280 three-pane | 768 compact | 320 icon rail/list |
|---|---|---|
| ![1280 three-pane](../evidence/2026-12-30-responsive/native/focused-de5a4a8/shots/1280_001_wide_chrome_regression_crop2x.png) | ![768 compact](../evidence/2026-12-30-responsive/native/shots/768_002_sidebar_list_adapted_crop2x.png) | ![320 list](../evidence/2026-12-30-responsive/native/focused-de5a4a8/shots/320_001_two_row_chrome_crop4x.png) |

| 320 reader | 320 composer | 100k exact search |
|---|---|---|
| ![320 reader](../evidence/2026-12-30-responsive/native/shots/320_002_reader_open_two_row_actions_crop4x.png) | ![320 composer](../evidence/2026-12-30-responsive/native/focused-de5a4a8/shots/320_004_composer_no_overlap_crop4x.png) | ![100k exact search](../evidence/2026-12-30-responsive/native/focused-7d2efe6/shots/1280_007_specific_exact_settled_crop2x.png) |

## Product-polish before/after

The December 30 product-polish round compared the previously accepted responsive UI (`7d2efe6`) with the denser true-black/light product UI at the same core widths. Before images are the prior committed native captures; after images are unmodified real native window crops from the exact-width/product matrices. Width semantics and the unavoidable 2560px display clamp are documented in [`validation-product-linux.md`](validation-product-linux.md).

| Width/theme | Before | After |
|---|---|---|
| Wide dark inbox | ![Before wide dark](../evidence/2026-12-30-responsive/native/shots/1280_014_dark_theme_crop2x.png) | ![After dense dark](../evidence/2026-12-30-product/native/shots-after/after-dark-1280.png) |
| Wide light inbox | ![Before wide light](../evidence/2026-12-30-responsive/native/shots/1280_013_light_theme_crop2x.png) | ![After dense light](../evidence/2026-12-30-product/native/shots-after/after-light-1280.png) |
| 768 compact reader | ![Before 768](../evidence/2026-12-30-responsive/native/shots/768_001_reader_initial_compact_crop2x.png) | ![After 768](../evidence/2026-12-30-product/native/shots-after/responsive-768-reader-light.png) |
| 320 narrow list | ![Before 320](../evidence/2026-12-30-responsive/native/shots/320_001_exact_geometry_iconrail_list_crop4x.png) | ![After 320](../evidence/2026-12-30-product/native/shots-after/responsive-320-list-dark.png) |

Additional exact-final captures cover the flattened multiline Sent preview, unified account card, truthful empty account, keyboard read/unread, PageDown paging, composer validation/send, attachment export confirmation, offline retry, high contrast/density/zoom, and continuous 50k scrolling in [`../evidence/2026-12-30-product/native/`](../evidence/2026-12-30-product/native/).


## December 30 product/security milestone

These six captures are the required real native evidence set for the loopback-transport/product milestone. Application pixels are unedited; files are committed directly from the testing captures.

| Dark inbox | Light inbox | Composer/reply all |
|---|---|---|
| ![Dark inbox](../evidence/2026-12-30-milestone1940/native/shots/001-dark-inbox.png) | ![Light inbox](../evidence/2026-12-30-milestone1940/native/shots/017-light-inbox.png) | ![Reply-all composer](../evidence/2026-12-30-milestone1940/native/shots/003-reply-all.png) |

| Narrow 320 composer | Error state | Settings |
|---|---|---|
| ![Narrow composer](../evidence/2026-12-30-milestone1940/native/shots/032-dark-320-composer.png) | ![Error state](../evidence/2026-12-30-milestone1940/native/shots/020-failed-state.png) | ![Settings](../evidence/2026-12-30-milestone1940/native/shots/016-settings-dark.png) |

| Uncertain outgoing | Refresh cancellation | Exact final 100k search |
|---|---|---|
| ![Uncertain outgoing](../evidence/2026-12-30-milestone1940/native/shots/021-uncertain-outgoing.png) | ![Refresh cancelled](../evidence/2026-12-30-milestone1940/native/shots/024-refresh-cancelled.png) | ![100k mixed-case search](../evidence/2026-12-30-milestone1940/native/final-e03-smoke/shots/002-mixedcase-exact-search.png) |

## December 30 Outlook-inspired redesign

Corrected exact-final redesign before/after pairs are full native windows at exact physical widths, composed side-by-side without generated mockups. They were captured at application SHA `3aedb9a` with binary SHA256 `f1757315a6568cb64a7d534c6bc4afc468fd1f5dded02c9b8467c66df82be191`. Provenance and row-level evidence are in [`validation-redesign-linux.md`](validation-redesign-linux.md).

| 320 dark before/after | 768 dark before/after | 1280 light before/after |
|---|---|---|
| ![320 dark redesign comparison](../evidence/2026-12-30-redesign/native/final-shots/final3aed-side-320-dark.png) | ![768 dark redesign comparison](../evidence/2026-12-30-redesign/native/final-shots/final3aed-side-768-dark.png) | ![1280 light redesign comparison](../evidence/2026-12-30-redesign/native/final-shots/final3aed-side-1280-light.png) |

| Compact badges and split account rows | 320 dark final rows | 390 light final rows |
|---|---|---|
| ![Compact badges](../evidence/2026-12-30-redesign/native/final-shots/final3aed-100k-badge-ceiling.png) | ![320 dark final](../evidence/2026-12-30-redesign/native/final-shots/static-final3aed-dark-320.png) | ![390 light final](../evidence/2026-12-30-redesign/native/final-shots/static-final3aed-light-390.png) |

| Earlier workflow search | Earlier workflow settings | Earlier offline/retry |
|---|---|---|
| ![Search](../evidence/2026-12-30-redesign/native/final-shots/final3-exact-search-12345.png) | ![Settings](../evidence/2026-12-30-redesign/native/final-shots/workflow-settings-final.png) | ![Offline retry](../evidence/2026-12-30-redesign/native/final-shots/workflow-offline-retry-final.png) |

The workflow captures in the last row were physically exercised at earlier redesign SHAs and are labeled in the matrix; the exact-final supplement refreshed the responsive geometry and visual-defect evidence affected by the last commits.

## December 31 polish/performance before/after atlas

Exact-final physical captures use application commit `6e43d0c39f164dc4bf4693e04a9fc9c91278d091` and binary SHA-256 `597b968d848aa89e62f3bfda3a2f62b121e8332c851affd2ee5cbbd5cd203fa3`. Before captures are exact baseline `3aedb9a`; after captures are exact final native windows at physical X11 widths. Raw before/after PNG pairs for every width/theme are in [`../evidence/2026-12-31-polish/native/pairs/`](../evidence/2026-12-31-polish/native/pairs/). These are real captures, not generated mockups.

| Width/theme | Before | After |
|---|---|---|
| 320 dark | ![320 dark before](../evidence/2026-12-31-polish/native/pairs/before-320-dark.png) | ![320 dark after](../evidence/2026-12-31-polish/native/pairs/after-320-dark.png) |
| 390 light | ![390 light before](../evidence/2026-12-31-polish/native/pairs/before-390-light.png) | ![390 light after](../evidence/2026-12-31-polish/native/pairs/after-390-light.png) |
| 768 dark | ![768 dark before](../evidence/2026-12-31-polish/native/pairs/before-768-dark.png) | ![768 dark after](../evidence/2026-12-31-polish/native/pairs/after-768-dark.png) |
| 1280 light | ![1280 light before](../evidence/2026-12-31-polish/native/pairs/before-1280-light.png) | ![1280 light after](../evidence/2026-12-31-polish/native/pairs/after-1280-light.png) |
| 1440 dark | ![1440 dark before](../evidence/2026-12-31-polish/native/pairs/before-1440-dark.png) | ![1440 dark after](../evidence/2026-12-31-polish/native/pairs/after-1440-dark.png) |

Comprehensive exact-final workflow evidence — narrow navigation/composer, desktop panes/resizing, search states, sync cancellation, settings/accessibility, offline/error states, attachments/import/export, virtual labels, undo, keyboard paging, and memo identity — is in [`../evidence/2026-12-31-polish/native/physical/comprehensive-6e43/shots/`](../evidence/2026-12-31-polish/native/physical/comprehensive-6e43/shots/) with row-level status in [`../evidence/2026-12-31-polish/native/physical/comprehensive-6e43/matrix.md`](../evidence/2026-12-31-polish/native/physical/comprehensive-6e43/matrix.md). Additional focused exact-final regression captures are in [`../evidence/2026-12-31-polish/native/physical/exact-final/shots/`](../evidence/2026-12-31-polish/native/physical/exact-final/shots/).

## December 31 transport-readiness exact captures

These are real native X11 captures for exact application commit `27d446a7eaf9f5f4c2400087321125701b0fe2f7`, binary SHA-256 `3d5efed7173d44ad6c86e219e807f034de409aedcd617061f9b186d4464f2c15`. Static before captures use exact prior application commit `6e43d0c39f164dc4bf4693e04a9fc9c91278d091`. The pairs are expected to look visually identical because this milestone intentionally changed transport readiness, search/indexing, allocation behavior, fixture embedding, and idle polling rather than making another cosmetic pass. Full provenance and the 107-row matrix are in [`../evidence/2026-12-31-transport-readiness/native/`](../evidence/2026-12-31-transport-readiness/native/).

| 320 dark before/after | 390 light before/after | 768 dark before/after |
|---|---|---|
| ![320 dark before](../evidence/2026-12-31-transport-readiness/native/static-before/static-before-320-dark.png) ![320 dark after](../evidence/2026-12-31-transport-readiness/native/static-after/static-after-320-dark.png) | ![390 light before](../evidence/2026-12-31-transport-readiness/native/static-before/static-before-390-light.png) ![390 light after](../evidence/2026-12-31-transport-readiness/native/static-after/static-after-390-light.png) | ![768 dark before](../evidence/2026-12-31-transport-readiness/native/static-before/static-before-768-dark.png) ![768 dark after](../evidence/2026-12-31-transport-readiness/native/static-after/static-after-768-dark.png) |

| Interaction evidence | Evidence |
|---|---|
| Refresh cancellation | ![Refresh cancelled](../evidence/2026-12-31-transport-readiness/native/shots/rail-refresh-cancel.png) |
| Embedded MIME import | ![MIME import](../evidence/2026-12-31-transport-readiness/native/shots/mime-import-embedded-success.png) |
| Unified account/folders | ![Unified account](../evidence/2026-12-31-transport-readiness/native/shots/account-unified.png) |
| Composer/draft/send flow | ![Composer](../evidence/2026-12-31-transport-readiness/native/shots/composer-attachment.png) |
| Narrow single-pane | ![Narrow inbox](../evidence/2026-12-31-transport-readiness/native/shots/narrow-inbox.png) |
| Settings/light theme | ![Light settings](../evidence/2026-12-31-transport-readiness/native/shots/settings-theme-light.png) |


## December 31 next-performance exact captures

These are real native X11 captures for exact application commit `37f4d45994eeb56ea36d1d5c79729d33d8fc46c6`, binary SHA-256 `71211ba6cb0a6638b3c5c956fabebe2349f09013fe723d0f1d37094f22661b13`. Static before captures use exact prior application commit `27d446a7eaf9f5f4c2400087321125701b0fe2f7`. The pairs are expected to look visually identical because this round changed virtual-list representation, row realization, and overscan rather than visual design. All 12 width/theme pairs at 320/390/768/1280/1440/1920 in dark and light are byte-identical before/after; raw PNGs are in [`../evidence/2026-12-31-next-performance/native/`](../evidence/2026-12-31-next-performance/native/).

| 1920 dark final | 320 light final | 768 dark final |
|---|---|---|
| ![1920 dark](../evidence/2026-12-31-next-performance/native/static-after/static-after-1920-dark.png) | ![320 light](../evidence/2026-12-31-next-performance/native/static-after/static-after-320-light.png) | ![768 dark](../evidence/2026-12-31-next-performance/native/static-after/static-after-768-dark.png) |

| 1k virtual scroll | Evidence |
|---|---|
| Initial viewport | ![1k initial](../evidence/2026-12-31-next-performance/native/shots/virtual-1k-initial.png) |
| Deep PageDown viewport | ![1k deep scroll](../evidence/2026-12-31-next-performance/native/shots/virtual-1k-deep.png) |
| Exact search open after scrolling | ![1k search open](../evidence/2026-12-31-next-performance/native/shots/virtual-1k-search-open.png) |

The virtual-scroll captures are the important regression evidence for reduced trailing overscan: rows fill the visible list through the bottom edge in initial, paged, and deep-scroll states, and exact search can open a conversation after scrolling without a blank or stale list viewport.

## January 1 startup/render/UX exact captures

These are real native X11 captures for exact application commit `225c29adfea1c60afaeb33e528e0cb9b415956bb`, binary SHA-256 `be617d4db1946f2711c79c259bcb5f7849626fe8d1f287435fc6a624348a42bf`. Static before captures use exact prior application commit `bec41946af332955ae52dd3413b3d3909f0e4f33`. Differences are intentional and localized: compact list timestamps and more legible narrow bottom-navigation typography. Raw PNGs, hashes, pixel-difference boxes, drivers, and row-level status are in [`../evidence/2027-01-01-startup-render-ux/native/`](../evidence/2027-01-01-startup-render-ux/native/).

| 320 dark final | 390 light final | 768 dark final |
|---|---|---|
| ![320 dark](../evidence/2027-01-01-startup-render-ux/native/static-after/static-after-320-dark.png) | ![390 light](../evidence/2027-01-01-startup-render-ux/native/static-after/static-after-390-light.png) | ![768 dark](../evidence/2027-01-01-startup-render-ux/native/static-after/static-after-768-dark.png) |

| 1280 dark final | 1440 dark final | 1920 light final |
|---|---|---|
| ![1280 dark](../evidence/2027-01-01-startup-render-ux/native/static-after/static-after-1280-dark.png) | ![1440 dark](../evidence/2027-01-01-startup-render-ux/native/static-after/static-after-1440-dark.png) | ![1920 light](../evidence/2027-01-01-startup-render-ux/native/static-after/static-after-1920-light.png) |

| UX/performance evidence | Capture |
|---|---|
| Positive realistic 100k indexed owner query | ![Realistic positive indexed query](../evidence/2027-01-01-startup-render-ux/native/shots/realistic-100k-positive-search.png) |
| Exact scaled virtual search after scrolling | ![Scaled indexed query](../evidence/2027-01-01-startup-render-ux/native/shots/virtual-1k-search-open.png) |
| Composer recipient chip | ![Composer recipient](../evidence/2027-01-01-startup-render-ux/native/shots/composer-valid-recipient-chip.png) |
| Narrow single-pane inbox and bottom navigation | ![Narrow inbox](../evidence/2027-01-01-startup-render-ux/native/shots/narrow-inbox.png) |
| Narrow discard confirmation | ![Narrow discard confirmation](../evidence/2027-01-01-startup-render-ux/native/shots/narrow-composer-close-confirm.png) |

## January 1 posting-memory exact captures

These are real native X11 captures for exact application commit `bec41946af332955ae52dd3413b3d3909f0e4f33`, binary SHA-256 `85dfbbb6887ff7cb185161ce7c2a7e517182f4ef1b0ebc2cf314d9ebaf9a06ae`. Static before captures use exact prior application commit `108e5393d1259050e747eb6c81f513cc9c2b8cc8`. All 12 width/theme pairs at 320/390/768/1280/1440/1920 in dark and light are expected to be byte-identical before/after because this round changed posting storage, exact search evaluation, startup ordering, and memory behavior rather than visual design. Raw PNGs, drivers, hashes, and row-level status are in [`../evidence/2027-01-01-posting-memory/native/`](../evidence/2027-01-01-posting-memory/native/).

| 320 dark final | 390 light final | 768 dark final |
|---|---|---|
| ![320 dark](../evidence/2027-01-01-posting-memory/native/static-after/static-after-320-dark.png) | ![390 light](../evidence/2027-01-01-posting-memory/native/static-after/static-after-390-light.png) | ![768 dark](../evidence/2027-01-01-posting-memory/native/static-after/static-after-768-dark.png) |

| 1280 dark final | 1440 dark final | 1920 light final |
|---|---|---|
| ![1280 dark](../evidence/2027-01-01-posting-memory/native/static-after/static-after-1280-dark.png) | ![1440 dark](../evidence/2027-01-01-posting-memory/native/static-after/static-after-1440-dark.png) | ![1920 light](../evidence/2027-01-01-posting-memory/native/static-after/static-after-1920-light.png) |

| Posting-memory evidence | Capture |
|---|---|
| Positive realistic 100k indexed owner query | ![Realistic positive indexed query](../evidence/2027-01-01-posting-memory/native/shots/realistic-100k-positive-search.png) |
| Exact scaled virtual search after scrolling | ![Scaled indexed query](../evidence/2027-01-01-posting-memory/native/shots/virtual-1k-search-open.png) |
| Composer recipient chip | ![Composer recipient](../evidence/2027-01-01-posting-memory/native/shots/composer-valid-recipient-chip.png) |
| Narrow discard confirmation | ![Narrow discard confirmation](../evidence/2027-01-01-posting-memory/native/shots/narrow-composer-close-confirm.png) |
| Narrow Drafts scope after discard | ![Narrow discard drafts](../evidence/2027-01-01-posting-memory/native/shots/narrow-discard-drafts-scope.png) |

## January 1 general-index exact captures

These are real native X11 captures for exact application commit `108e5393d1259050e747eb6c81f513cc9c2b8cc8`, binary SHA-256 `8a98658b6ce268c64e5ef5a2b588214f8de33d9e566e40180b1fcdd3ef437f94`. Static before captures use exact prior application commit `37f4d45994eeb56ea36d1d5c79729d33d8fc46c6`. All 12 width/theme pairs at 320/390/768/1280/1440/1920 in dark and light are byte-identical before/after because this round changed search indexing, startup overlap, and memory behavior rather than visual design. Raw PNGs, drivers, and row-level status are in [`../evidence/2027-01-01-general-index/native/`](../evidence/2027-01-01-general-index/native/).

| 320 dark final | 390 light final | 768 dark final |
|---|---|---|
| ![320 dark](../evidence/2027-01-01-general-index/native/static-after/static-after-320-dark.png) | ![390 light](../evidence/2027-01-01-general-index/native/static-after/static-after-390-light.png) | ![768 dark](../evidence/2027-01-01-general-index/native/static-after/static-after-768-dark.png) |

| 1280 dark final | 1440 dark final | 1920 light final |
|---|---|---|
| ![1280 dark](../evidence/2027-01-01-general-index/native/static-after/static-after-1280-dark.png) | ![1440 dark](../evidence/2027-01-01-general-index/native/static-after/static-after-1440-dark.png) | ![1920 light](../evidence/2027-01-01-general-index/native/static-after/static-after-1920-light.png) |

| General-search evidence | Capture |
|---|---|
| Positive realistic 100k indexed owner query | ![Realistic positive indexed query](../evidence/2027-01-01-general-index/native/shots/realistic-100k-positive-search.png) |
| Exact scaled virtual search after scrolling | ![Scaled indexed query](../evidence/2027-01-01-general-index/native/shots/virtual-1k-search-open.png) |
| Composer recipient chip and corrected placeholder | ![Composer recipient](../evidence/2027-01-01-general-index/native/shots/composer-valid-recipient-chip.png) |
| Narrow discard confirmation | ![Narrow discard confirmation](../evidence/2027-01-01-general-index/native/shots/narrow-composer-close-confirm.png) |
| Narrow Drafts scope after discard | ![Narrow discard drafts](../evidence/2027-01-01-general-index/native/shots/narrow-discard-drafts-scope.png) |

The query capture is a real native typed interaction. The cropped timing evidence in `perf/query-captures/` additionally proves visible pixel changes, while the full screenshot above shows the resulting positive row context.


## Scope and limitations


- Text zoom scales list/reader typography, row padding, date headers, and row metrics. It is not yet a universal chrome/UI-control scale.
- System theme remains a documented Dark fallback because Blood 0.0.26 exposes no OS theme query.
- Captures are Linux/VNC evidence only; they do not claim macOS or Windows runtime validation.
