# Focused PageUp/PageDown retest — dc1aeff

Date: 2026-12-30
Binary: `/tmp/bloodmail-product-dc1aeff`
Expected hash file: `/tmp/bloodmail-product-dc1aeff.sha256`
Actual/expected SHA256: `5f2898cd110b5e904f5242c84e955095716c02c69124db13f6f134880cc788bd`
Fixture: isolated synthetic `BLOODMAIL_FIXTURE=50000`
Recording: `/home/ubuntu/screencasts/rec-e1ff5b56-5476-4537-b25f-57d76364bd69/rec-e1ff5b56-5476-4537-b25f-57d76364bd69-edited.mp4`
Screenshots: `/tmp/bloodmail-product-evidence/native/paged-retest-shots/`

The two passive dc1aeff soak windows/processes were moved aside only and were not closed or disturbed.

Result count: **6 PASS, 0 FAIL**.

| # | Action | Expected | Actual | Result | Evidence |
|---:|---|---|---|---|---|
| 1 | Compare binary with `.sha256` file | Exact match | Both were `5f2898cd110b5e904f5242c84e955095716c02c69124db13f6f134880cc788bd` | PASS | `paged-retest-hash-end.txt` |
| 2 | Launch isolated 50k instance | Large fixture loads without touching soaks | Separate instance loaded deterministic 50k fixture; soak windows remained open | PASS | `paged-retest-shots/001-baseline-top.png` |
| 3 | Press PageDown at top | Visibly page forward continuously | Selection/reader advanced from conversation 0 to 9; visible rows stayed ordered/continuous | PASS | `paged-retest-shots/002-pagedown-to-9.png` |
| 4 | Press PageUp | Visibly page backward | Selection/reader returned to conversation 0 and top rows 0–7 were visible | PASS | `paged-retest-shots/003-pageup-returned-top.png` |
| 5 | Press PageUp again at start | Clamp at start | Top selection/rows remained at conversation 0–7; no negative/out-of-range jump | PASS | `paged-retest-shots/003-pageup-returned-top.png` |
| 6 | Press PageDown twice | Repeated paging remains continuous | Selection/reader advanced to conversation 19; visible rows 12–19 remained ordered with no duplicates or gaps | PASS | `paged-retest-shots/004-two-pagedowns-to-19.png` |

## Note

End clamping was not conclusively tested: jumping to the 50k end was not quick enough for a clean focused retest, and a search-assisted attempt left focus/scroll interpretation ambiguous. Start clamping was directly verified.
