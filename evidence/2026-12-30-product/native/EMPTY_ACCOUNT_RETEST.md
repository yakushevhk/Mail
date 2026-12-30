# Focused Empty Fixture account retest — 79aa7dd

Date: 2026-12-30
Binary: `/tmp/bloodmail-product-79aa7dd`
Expected hash file: `/tmp/bloodmail-product-79aa7dd.sha256`
Actual/expected SHA256: `f41704a2a1a06d17a6713fb36e2a92d7b9c921db4d48413dcc713f4e1a6871df`
Recording: `/home/ubuntu/screencasts/rec-c49d2a81-58a6-4e00-bd45-7f8661e338c9/rec-c49d2a81-58a6-4e00-bd45-7f8661e338c9-edited.mp4`
Screenshots: `/tmp/bloodmail-product-evidence/native/empty-retest-shots/`

Synthetic offline fixture data only. The two passive soak windows/processes for this binary were moved aside only and were not closed or disturbed.

Result count: **7 PASS, 0 FAIL**.

| # | Action | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Compare binary with `.sha256` file | Exact match | Both were `f41704a2a1a06d17a6713fb36e2a92d7b9c921db4d48413dcc713f4e1a6871df` | PASS | `../empty-retest-hash-end.txt` |
| 2 | Open account switcher area | Empty Fixture account appears deterministically | `empty@bloodmail.dev` / Empty Fixture entry appeared below the normal accounts | PASS | `empty-retest-shots/001-account-switcher-normal-mail.png` |
| 3 | Select Empty Fixture | Truthful zero-conversation empty state | Header/counts showed zero unread/zero conversations; list displayed `No conversations` | PASS | `empty-retest-shots/002-empty-fixture-zero-state.png` |
| 4 | Inspect empty-state copy | Actionable account-empty copy, not zero-result search copy | Copy said the account has no fixture conversations and offered switching accounts or importing a local MIME fixture | PASS | `empty-retest-shots/002-empty-fixture-zero-state.png` |
| 5 | Inspect reader/selection after switching to Empty Fixture | No stale selected conversation or old reader remains | Reader changed to `No conversation selected` with an actionable Compose demo button | PASS | `empty-retest-shots/002-empty-fixture-zero-state.png` |
| 6 | Switch back to Unified inbox | Normal mail restores | Unified inbox row highlighted and normal conversation list/reader returned | PASS | `empty-retest-shots/003-switch-back-normal-mail.png` |
| 7 | Spot-check PageDown in separate isolated 50k instance | PageDown still visibly pages | PageDown advanced selection/reader from `Scaled conversation 0` to `Scaled conversation 9` with continuous rows | PASS | `empty-retest-shots/004-pagedown-50k.png` |

## Observation

After switching from Empty Fixture back to Unified inbox, normal mail restored correctly, but the sidebar header still displayed `Empty Fixture` while `Unified inbox` was highlighted. This may reflect the current account identity remaining independent of unified scope, but if Unified is expected to restore the prior/default account identity too, that behavior needs a product decision. I did not count it as a failure because the requested mail/list/reader restoration was correct.

## Soak interference

The two original passive soak processes for `/tmp/bloodmail-product-79aa7dd` remained alive; only their windows were moved aside. Isolated additional instances used separate `/tmp` config/state files.
