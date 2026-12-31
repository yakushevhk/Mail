# BloodMail final small defect retest

Candidate binary: `/tmp/bloodmail`  
SHA256 before/after: `4deea5ed6369f9d78edc3284d35aedb8daeb4623de4894484a999454cb3a4218`  
Environment: native Blood X11 on `DISPLAY :0`, isolated synthetic `BLOODMAIL_STATE`/`BLOODMAIL_CONFIG`; no real accounts, credentials, network mail, OAuth, external content, or real sends.

Recording: `final-retest/physical-retest.mp4`

| # | Area | Physical verification | Result | Evidence |
|---:|---|---|---|---|
| 1 | Binary identity | Candidate SHA256 matched before and after testing | PASS | `final-retest/evidence/sha-before.txt`, `final-retest/evidence/sha-after.txt` |
| 2 | Narrow top sender metadata | At 320px, top sender metadata is one ellipsized line with no mid-token split | PASS | `final-retest/shots/001-narrow-conversation-card.png` |
| 3 | Narrow embedded sender metadata | Embedded Ada Lovelace conversation card uses stacked metadata and ellipsizes `<ada@bloodmail.dev>` without `.de`/`v>` or another mid-token split | PASS | `final-retest/shots/001-narrow-conversation-card.png` |
| 4 | Compact toolbar smoke | Resized compact reader still shows readable two-row text actions without truncation | PASS | `final-retest/shots/002-compact-toolbar.png` |
| 5 | Compact Forward action | Forward opens correctly prefilled composer | PASS | `final-retest/shots/003-forward-composer-open.png` |
| 6 | Composer input isolation | Reproduced prior root click positions `(984,272)` and `(1054,272)` inside Forward composer over hidden compact toolbar; background star/read state and unread count did not change and no background action toast appeared | PASS | `final-retest/shots/004-after-modal-click-positions.png` |
| 7 | Compact Star/Read smoke | Direct compact Star and Read actions outside composer still toggled correct conversation state | PASS | `final-retest/shots/006-compact-star-read-smoke.png` |
| 8 | Default toolbar smoke | Default 1280 Reply action opened correctly prefilled Reply composer | PASS | `final-retest/shots/007-default-reply-smoke.png` |

## Counts

- PASS: 8
- FAIL: 0
- BLOCKED: 0
- Total rows: 8

No source files or git state were modified.
