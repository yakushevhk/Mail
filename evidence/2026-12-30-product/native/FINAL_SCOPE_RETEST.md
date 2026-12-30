# Final scope confirmation — 696d287

Date: 2026-12-30
Binary: `/tmp/bloodmail-product-696d287`
Expected hash file: `/tmp/bloodmail-product-696d287.sha256`
Actual/expected SHA256: `9fb7507b0458d0f27fb74ac71be03d5897d75ae08ee9099e39e0b1fef995f4f8`
Recording: `/home/ubuntu/screencasts/rec-a8e05271-6908-49d8-a01e-b9656a4543fd/rec-a8e05271-6908-49d8-a01e-b9656a4543fd-edited.mp4`
Screenshots: `/tmp/bloodmail-product-evidence/native/final-scope-shots/`

Synthetic offline fixture data only. The two passive soak windows/processes for this exact binary were moved aside only and were not closed or disturbed.

Result count: **6 PASS, 0 FAIL**.

| # | Action | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Compare binary with `.sha256` file | Exact match | Both were `9fb7507b0458d0f27fb74ac71be03d5897d75ae08ee9099e39e0b1fef995f4f8` | PASS | `../final-scope-hash-end.txt` |
| 2 | Open account switcher area | Empty Fixture account appears | Empty Fixture / `empty@bloodmail.dev` entry appeared with the synthetic accounts | PASS | `final-scope-shots/001-empty-fixture-zero-state.png` |
| 3 | Select Empty Fixture | Truthful zero-conversation empty state with actionable copy | `No conversations` appeared with copy explaining the account has no fixture conversations and suggesting account switch/local MIME import; reader showed `No conversation selected` plus Compose demo action | PASS | `final-scope-shots/001-empty-fixture-zero-state.png` |
| 4 | Select Unified inbox | Normal unified mail restores | Unified row highlighted; normal conversation list and reader returned | PASS | `final-scope-shots/002-unified-card-normal-mail.png` |
| 5 | Inspect restored account card | Card says `Unified inbox` and `3 synthetic fixture accounts`, not Empty Fixture | Zoom inspection confirmed exactly `Unified inbox` / `3 synthetic fixture accounts` | PASS | `final-scope-shots/002-unified-card-normal-mail.png` |
| 6 | Press PageDown in normal unified list | Selection visibly pages | Selection/reader moved to `Illustrations for empty states` at the lower end of the visible unified list | PASS | `final-scope-shots/003-pagedown-normal-unified.png` |

No defects found in this final-scope confirmation.
