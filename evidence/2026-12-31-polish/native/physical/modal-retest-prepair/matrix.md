# BloodMail compact defect-fix retest

Candidate binary: `/tmp/bloodmail`  
SHA256 before/after: `d96ccf4e562b264e78a9aff47a7c08f8ba3834903dfee2bf15687cab54050df1`  
Environment: native Blood X11 on `DISPLAY :0`, isolated synthetic `BLOODMAIL_STATE`/`BLOODMAIL_CONFIG`; no real accounts, credentials, network mail, OAuth, external content, or real sends.

Recording: `/home/ubuntu/screencasts/rec-cfb7ad7b-710a-4eb7-8281-438bd5aacfe4/rec-cfb7ad7b-710a-4eb7-8281-438bd5aacfe4-edited.mp4`

| # | Area | Physical verification | Result | Evidence |
|---:|---|---|---|---|
| 1 | Binary identity | Candidate SHA256 matched before and after testing | PASS | `modal-retest-prepair/evidence/sha-before.txt`, `modal-retest-prepair/evidence/sha-after.txt` |
| 2 | Compact toolbar precondition | Persisted width config produced readable compact two-row actions with no `Re...`/`Fo...`/`Tr...` truncation | PASS | `modal-retest-prepair/shots/001-compact-before-modal-click-test.png` |
| 3 | Compact Forward action | Forward toolbar action opened correctly prefilled Forward composer | PASS | `modal-retest-prepair/shots/002-forward-composer-open.png` |
| 4 | Composer input isolation | Reproduced prior root click positions `(984,272)` and `(1054,272)` inside Forward composer over hidden compact toolbar; background star/unread state and unread count did not change and no background action toast appeared | PASS | `modal-retest-prepair/shots/003-after-prior-modal-click-positions.png` |
| 5 | Composer controls remain usable | Recipient field accepted `valid@example.net`; body accepted typed text; Send demo enabled after valid recipient | PASS | `modal-retest-prepair/shots/004-composer-typing-works.png` |
| 6 | Composer close flow | Close control exposed discard confirmation for edited composer | PASS | `modal-retest-prepair/shots/005-composer-discard-confirm.png` |
| 7 | Composer close completion | Discard closed composer and returned to reader without damaging list/reader state | PASS | `modal-retest-prepair/shots/006-composer-closed.png` |
| 8 | Compact Star/Read regression | Direct compact Star and Read clicks outside composer still toggled correct conversation state | PASS | `modal-retest-prepair/shots/007-compact-star-read-still-work.png` |
| 9 | Narrow top metadata | 320px top sender metadata is now a single ellipsized line rather than a multi-line text-box wrap | PASS | `modal-retest-prepair/shots/008-narrow-sender-ellipsized.png` |
| 10 | Narrow full sender metadata | The embedded conversation card still breaks Ada's address as `<ada@bloodmail.de` / `v>` at 320px; the exact prior `.de`/`v>` mid-token defect remains in that sender metadata | FAIL | `modal-retest-prepair/shots/008-narrow-sender-ellipsized.png` |
| 11 | Default toolbar | Default 1280 reader still shows non-truncated one-row textual actions | PASS | `modal-retest-prepair/shots/009-default-toolbar.png` |
| 12 | Default Reply action | Default Reply toolbar action opens correctly prefilled Reply composer | PASS | `modal-retest-prepair/shots/010-default-reply-action.png` |

## Counts

- PASS: 11
- FAIL: 1
- BLOCKED: 0
- Total rows: 12

## Remaining failure reproduction

1. Launch `/tmp/bloodmail` with isolated synthetic state/config.
2. Resize the native window to 320x800.
3. Open the design-review thread.
4. Observe that the top Mina Hart sender metadata is correctly ellipsized, but the embedded Ada Lovelace conversation card still renders `<ada@bloodmail.de` on one line and `v>` on the next line.
5. Expected under the requested retest: no `.de`/`v>` mid-token split in narrow sender metadata.

Evidence: `modal-retest-prepair/shots/008-narrow-sender-ellipsized.png`

No source files or git state were modified.
