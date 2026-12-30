# Focused final smoke — e03cbf7

Date: 2026-12-30
Binary: `/tmp/bloodmail-final-e03cbf7`
SHA256 before/after: `876347c5426f2587e2b1f3218855e489009a44385f91b15eee0ac4219eb0fb4e`
Source: `e03cbf74eb025825128cb612a4b0562be00c6714`
Recording: `/home/ubuntu/screencasts/rec-4cb4c7ee-466a-4d1d-b633-88a1c22a8f27/rec-4cb4c7ee-466a-4d1d-b633-88a1c22a8f27-edited.mp4`
Screenshots: `/tmp/bloodmail-final-e03-evidence/shots/`

Synthetic deterministic fixtures only. No real accounts, credentials, network, OAuth, or sends.

Result count: **5 PASS, 0 FAIL, 0 BLOCKED**.

| # | Check | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Exact binary hash stability | Match supplied SHA256 before/after | Start/end hash `876347c5426f2587e2b1f3218855e489009a44385f91b15eee0ac4219eb0fb4e` | PASS | `binary-sha-start.txt`, `binary-sha-end.txt` |
| 2 | 100k inbox load | Deterministic large fixture loads | 100k scaled fixture loaded with threaded reader | PASS | `shots/001-inbox-100k.png` |
| 3 | Mixed-case exact search | ASCII case-insensitive exact search still works | Mixed-case `sCaLeD CoNveRSaTioN 98765` found `Scaled conversation 98765` | PASS | `shots/002-mixedcase-exact-search.png` |
| 4 | Lazy body fallback search | Body term still finds correct result | `Deterministic synthetic body 98765` found the same correct thread | PASS | `shots/003-body-fallback-search.png` |
| 5 | Cancel control sanity | Refresh exposes real Cancel while syncing | Refresh showed syncing state with visible Cancel control | PASS | `shots/004-refresh-cancel-visible.png` |

## Notes

- This was intentionally a focused smoke, not a repeat of the full matrix.
- No defects requiring code changes were found.
