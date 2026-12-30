# Focused final retest — 4ca5eb5

Date: 2026-12-30
Binary: `/tmp/bloodmail-final-4ca5eb5`
SHA256 before/after: `0668dac261e01e90cdd4333d6a06cf43ea95686e4366ca4cd6d57da22f3cc418`
Source: `4ca5eb5d1e57853e10ac79dd6915fd7ad96e758f`
Recording: `/home/ubuntu/screencasts/rec-af1c7bcf-8912-4f7a-adf4-76e921afdef2/rec-af1c7bcf-8912-4f7a-adf4-76e921afdef2-edited.mp4`
Screenshots: `/tmp/bloodmail-final-evidence/shots/`

Synthetic deterministic fixtures only. No real accounts, credentials, network, OAuth, or sends.

Result count: **9 PASS, 0 FAIL, 0 BLOCKED**.

| # | Check | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Exact binary hash | Match supplied SHA256 | Start/end hash `0668dac261e01e90cdd4333d6a06cf43ea95686e4366ca4cd6d57da22f3cc418` | PASS | `binary-sha-start.txt`, `binary-sha-end.txt` |
| 2 | Normal inbox load | Core fixture loads polished inbox/thread | Normal unified inbox and threaded reader loaded | PASS | `shots/001-normal-inbox.png` |
| 3 | Reply All self-exclusion | Active account excluded from recipients | Reply All showed Mina in To and team in Cc; active `ada@bloodmail.dev` was not present | PASS | `shots/002-reply-all-excludes-self.png` |
| 4 | Cross-account completion isolation | Work queued send must not submit while personal active | After fast switching to personal, notice said `Demo send remains queued for its original account; no cross-account submit was attempted` | PASS | `shots/003-cross-account-queued-isolated.png` |
| 5 | Reconcile after switching back | Returning to work completes/reconciles queued operation | Switching back to work triggered completion; notice `Demo send completed locally; nothing left this device` and work Sent rows appeared | PASS | `shots/004-cross-account-reconciled-after-return.png` |
| 6 | 100k fixture load | Large deterministic corpus loads | 100k scaled fixture loaded with large folder counts | PASS | `shots/005-100k-loaded.png` |
| 7 | Mixed-case exact 100k search | ASCII case-insensitive exact search matches | Mixed-case query `sCaLeD CoNveRSaTioN 98765` found `Scaled conversation 98765` exactly | PASS | `shots/006-100k-mixedcase-exact-search.png` |
| 8 | Async refresh Cancel affordance | Syncing state shows real Cancel | Refresh showed `Refreshing deterministic demo data…` with visible Cancel | PASS | `shots/007-refresh-cancel-visible.png` |
| 9 | Cancel execution | Cancellation prevents page application | Direct timed native input produced `Fixture sync cancelled before applying a page` | PASS | `shots/008-refresh-cancelled.png` |

## Notes

- Cross-account timing is intentionally tight because completion fires after 650 ms. The first computer-tool attempt was too slow to switch before completion; a direct timed native X11 input sequence reproduced the intended race and proved the isolation behavior. I do not count the slower harness attempt as an app failure.
- No defects requiring code changes were found in this focused retest.
