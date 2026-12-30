# Native screenshot atlas

All captures are real Linux native windows rendered by the Blood application. They use deterministic synthetic fixtures and isolated preference/state files. No real mailbox content, credentials, or personal data appears. The committed images are cropped only to remove the external desktop panel and losslessly recompressed.

The full row-level atlas is in [`../evidence/2026-12-30-polish/native/shots/`](../evidence/2026-12-30-polish/native/shots/) and the final Undo addendum atlas is in [`../evidence/2026-12-30-polish/native/undo-addendum/shots/`](../evidence/2026-12-30-polish/native/undo-addendum/shots/).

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

## Scope and limitations

- Text zoom scales list/reader typography, row padding, date headers, and row metrics. It is not yet a universal chrome/UI-control scale.
- System theme remains a documented Dark fallback because Blood 0.0.26 exposes no OS theme query.
- Captures are Linux/VNC evidence only; they do not claim macOS or Windows runtime validation.
