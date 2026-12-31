# BloodMail exact-final focused regression — `6e43d0c`

Binary: `/tmp/bloodmail`  
SHA256 before/after: `597b968d848aa89e62f3bfda3a2f62b121e8332c851affd2ee5cbbd5cd203fa3`  
Source HEAD observed: `6e43d0c39f164dc4bf4693e04a9fc9c91278d091`  
Environment: native Blood X11 on `DISPLAY :0`, isolated synthetic `BLOODMAIL_STATE`/`BLOODMAIL_CONFIG`; 50k instance used `BLOODMAIL_FIXTURE=50000`. No real accounts, credentials, network mail, OAuth, external content, or real sends.

Recording: `physical-validation.mp4`

| # | Area | Physical verification | Result | Evidence |
|---:|---|---|---|---|
| 1 | Binary identity | Exact SHA256 matched before and after testing | PASS | `evidence/sha-before.txt`, `evidence/sha-after.txt` |
| 2 | Narrow top sender metadata | 320px top sender metadata remains one ellipsized line with no token split | PASS | `shots/001-narrow-sender-fixed.png` |
| 3 | Narrow embedded sender metadata | Embedded Ada Lovelace conversation card remains stacked/ellipsized with no `.de`/`v>` or other mid-token split | PASS | `shots/001-narrow-sender-fixed.png` |
| 4 | Compact toolbar | Resized compact reader still shows readable two-row text actions without truncation | PASS | `shots/002-compact-toolbar.png` |
| 5 | Compact Forward | Forward opens correctly prefilled composer | PASS | `shots/003-forward-after-prior-click-positions.png` |
| 6 | Composer input isolation | Reproduced prior root positions `(984,272)` and `(1054,272)` inside Forward composer; background star/read state and unread count did not change and no background action toast appeared | PASS | `shots/003-forward-after-prior-click-positions.png` |
| 7 | Composer usability | Recipient and body typing work; Send becomes enabled; composer close/discard path returned to reader | PASS | `shots/004-composer-usability.png`, `shots/005-compact-star-read-actions.png` |
| 8 | Compact Star/Read | Direct compact Star and Read actions outside composer still toggle correct state | PASS | `shots/005-compact-star-read-actions.png` |
| 9 | Default toolbar | Default 1280 reader still shows non-truncated one-row textual actions | PASS | `shots/006-default-toolbar.png` |
| 10 | Default Reply | Default Reply opens correctly prefilled composer | PASS | `shots/007-default-reply.png` |
| 11 | 50k initial memo identity | Initial `Scaled conversation 0` list row matches reader subject/sender/body | PASS | `shots/008-50k-initial-product-count.png` |
| 12 | Product virtual count | Product sidebar badge is `999+`; selecting Product shows exactly `10000` total and `3334` unread from virtual default labels | PASS | `shots/009-product-filter-virtual-rows.png` |
| 13 | Product virtual filtering | Product filter lists scaled rows 0, 5, 10, 15, 20, 25, 30, 35 — the virtual every-fifth defaults | PASS | `shots/009-product-filter-virtual-rows.png` |
| 14 | Product per-row toggle | Toggling Product on row 0 removes only that row: count becomes `9999`, row 0 disappears, and rows 5/10/15 remain | PASS | `shots/011-product-label-removed-row0.png` |
| 15 | Product undo | Undo restores count to `10000`; after scrolling back to top row 0 is visible and selected with correct reader correspondence | PASS | `shots/012-product-label-undo-restored.png`, `shots/013-product-label-undo-row0-visible.png` |
| 16 | 32-slot memo paging | Repeated PageDown in the 50k corpus reaches `Scaled conversation 936`; list subject/sender and reader subject/sender/body correspond correctly after memo-slot reuse | PASS | `shots/014-50k-memo-after-pagedown.png` |
| 17 | Memo click identity | Clicking visible `Scaled conversation 897` opens exactly that row, not another reused memo row | PASS | `shots/015-50k-memo-click-row897.png` |
| 18 | Distant exact search | Exact search `Scaled conversation 12345` opens the correct scaled conversation with correct subject/sender/body | PASS | `shots/013-50k-exact-search-12345.png` |

## Counts

- PASS: 18
- FAIL: 0
- BLOCKED: 0
- Total rows: 18

## Notes

- During testing, an initial slow manual undo click was repeated because toast lifetime made the timing ambiguous. The final evidence rows above used a fresh 50k instance and a rapid deterministic sequence: remove label, immediately click Undo, verify count restoration, then scroll to top and verify row 0 visibly restored.
- No source files or git state were modified.
