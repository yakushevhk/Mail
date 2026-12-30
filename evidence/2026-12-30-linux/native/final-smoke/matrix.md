# Final-binary focused native smoke

Commit: `cdf367b07e6ccf37582caddee20fc259b82c49be`  
Binary: `/home/ubuntu/repos/Mail/bloodmail`  
SHA256: `0a9ede3367206c267bff32862c84de347238f28913e7008e1ee9a3f549032b3f` — exact match; no rebuild.  
Data: synthetic fixtures only; isolated config/state. User-supplied automated gate was not rerun here: check pass, lint 0, tests 105/105, build pass.

| # | Check | Result | Evidence |
|---:|---|---|---|
| 1 | Exact final binary hash | PASS | `binary-hash.txt` |
| 2 | Boundary-inline MIME import | PASS — subject `Boundary text regression`; body preserved `before --native-boundary inside ordinary text` and `after`; `notes.txt` attachment appeared | `shots/001_boundary_import_body_attachment.png` |
| 3 | Noncanonical attachment padding blocks import | PASS — exact notice `MIME import blocked: Malformed base64 attachment bad.pdf` | `shots/002_noncanonical_padding_blocked_notice.png` |
| 4 | Blocked malformed fixture leaves no imported thread | PASS — search for `Noncanonical padding regression` returned no results | `shots/003_noncanonical_padding_no_imported_thread.png` |
| 5 | Invalid composer Ctrl+Enter | PASS — composer stayed open with validation; body state hex remained `616263` (`abc`), proving no extra newline | `shots/004_invalid_composer_before_ctrl_enter.png`, `shots/005_invalid_ctrl_enter_blocked_no_newline.png`, `state-before-invalid-ctrlenter.bin`, `state-after-invalid-ctrlenter.bin` |
| 6 | Valid composer Ctrl+Enter | PASS — composer closed, Sent selected, toast reported local completion, account evidence showed exactly `1 outgoing sent` | `shots/006_valid_ctrl_enter_one_outgoing_sent.png`, `shots/006b_one_outgoing_sent_crop.png` |
| 7 | Plain Enter remains newline regression smoke | PASS — visible two-line body; persisted body hex `610a62` (`a\nb`) | `shots/010_plain_enter_newline.png` |
| 8 | Final-binary anchor smoke | PASS — rows 23-42 before search; `conversation 2` kept row 23 pinned at top; clear restored continuous rows 23-41 | `shots/007_anchor_before_rows23-42.png`, `shots/008_anchor_search_conversation2_pinned.png`, `shots/009_anchor_clear_restored_rows23-41.png` |

Totals: **8 PASS / 0 FAIL / 0 BLOCKED**.
