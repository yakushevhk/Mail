# BloodMail December 30 final native validation

> Historical point-in-time report for the earlier December 30 MIME/composer hardening round. It is superseded by [`validation-offline-polish-linux.md`](validation-offline-polish-linux.md); statements about absent CI refer only to that earlier revision, before the Linux regression workflow was added.

Final application-code commit: `cdf367b07e6ccf37582caddee20fc259b82c49be`  
Final validated binary SHA256: `0a9ede3367206c267bff32862c84de347238f28913e7008e1ee9a3f549032b3f`  
Platform: Linux x86_64, X11/VNC, physical display 2560×1920  
Data: deterministic synthetic fixtures only; no real mailbox, OAuth, credentials, network send, or personal data.

Final local automated gate: `blood check` pass, `blood lint` 0 findings, `blood test` 105/105, `blood build` pass. GitHub PR checks are 0 passed / 0 failed / 0 pending / 0 skipped because the repository has no configured CI workflow.

## Summary

Initial targeted matrix at `4f2b863`: **38 PASS / 1 FAIL / 2 BLOCKED / 1 UNSUPPORTED** across 42 native rows.

The single failure was real: search rebuilding used the first overscan row rather than the actual virtual-list viewport anchor, so a broad search could lose the visible thread anchor and jump to unrelated rows. It was fixed in `23828d2` and retested in the live native window.

Focused post-fix matrix at the `23828d2` working-tree binary (`5cca39959eaad645084ef9ad9a33785e308ed8c9801b286508e05e5e806a909b`): **6 PASS / 0 FAIL / 0 BLOCKED**. The later `59e7d49` commit added parser-only MIME hardening and `ee00e0d` fixed composer Ctrl/Cmd+Enter routing; `cdf367b07e6ccf37582caddee20fc259b82c49be` line-aware multipart parsing is the final application change. Final-binary smoke evidence is recorded separately rather than claiming that the entire 42-row matrix was rerun at the final SHA.

Final-binary focused smoke at `cdf367b07e6ccf37582caddee20fc259b82c49be` / SHA256 `0a9ede3367206c267bff32862c84de347238f28913e7008e1ee9a3f549032b3f`: **8 PASS / 0 FAIL / 0 BLOCKED**. It verified the exact final hash, line-aware MIME boundary handling in the real UI, accurate noncanonical-padding import blocking with no imported thread, invalid Ctrl+Enter remaining blocked without inserting a newline, valid Ctrl+Enter sending exactly one fixture message, plain Enter still inserting newlines, and final-binary search-anchor preservation.

Across the revision-specific native evidence there are no known native product failures. The remaining non-pass rows are **2 BLOCKED** platform/instrumentation rows and **1 UNSUPPORTED** diagnostic row carried forward honestly:

| Area | Final status | Reason/evidence |
|---|---|---|
| Continuous 1k/50k scrolling and keyboard navigation | PASS | rows 3-39 in initial matrix, rows 5-6 in retest |
| Stable virtual-list anchor across search/clear | PASS after fix | initial row 10 failed; all 6 focused retest rows passed |
| Bounded variable-height rows, zoom/density | PASS | rows 12-19 |
| High contrast in both themes and v3 persistence | PASS | rows 14-21 |
| Safe/malformed MIME, decoded attachment sizes, traversal normalization, sanitizer | PASS | rows 22-28 |
| Invalid-send draft-state preservation and idempotent fixture send | PASS | rows 29-31 |
| Abrupt-exit and backup-corruption draft recovery | PASS | rows 32-33 |
| Live IME/Cyrillic committed input | BLOCKED | Linux VNC injection did not deliver/commit Cyrillic reliably; no IME claim |
| Exact input-to-paint latency decomposition | BLOCKED | no correlated input/frame timestamps in computer/xdotool/VNC harness |
| Exact render-node/allocation counters | UNSUPPORTED | Blood 0.0.26 exposes no application-level public diagnostic surface for these counters |
| macOS/Windows runtime validation | BLOCKED | no real machines available; no cross-platform runtime claim |

## Raw evidence

Committed raw evidence lives under [`../evidence/2026-12-30-linux/`](../evidence/2026-12-30-linux/):

- [initial targeted matrix](../evidence/2026-12-30-linux/native/targeted-matrix.md)
- [focused anchor retest](../evidence/2026-12-30-linux/native/anchor-retest/matrix.md)
- [advanced MIME fixture](../evidence/2026-12-30-linux/native/advanced-mime.eml)
- [malformed attachment fixture](../evidence/2026-12-30-linux/native/bad-attachment.eml)
- [noncanonical-padding import fixture](../evidence/2026-12-30-linux/native/noncanonical-padding.eml)
- [line-aware boundary fixture](../evidence/2026-12-30-linux/native/boundary-inline.eml)
- [input/diagnostic limitation notes](../evidence/2026-12-30-linux/native/diagnostic-and-input-limitations.txt)
- [paired process CSV](../evidence/2026-12-30-linux/paired-process-n20.csv)
- [15-minute soak CSV](../evidence/2026-12-30-linux/soak-15min.csv)
- [final automated gate output](../evidence/2026-12-30-linux/final-gate.txt)
- [20-sample benchmark output](../evidence/2026-12-30-linux/bench-samples-20.txt)
- [final-binary native smoke matrix](../evidence/2026-12-30-linux/native/final-smoke/matrix.md)

Representative committed screenshots (full-window captures are cropped only to remove the external desktop panel; application content is not edited):

| Search anchor preserved | Advanced MIME hardening | Accessibility persisted |
|---|---|---|
| ![Search anchor preserved](../assets/linux-search-anchor-preserved.png) | ![Advanced MIME](../assets/linux-advanced-mime-decoded-attachments.png) | ![Accessibility persisted](../assets/linux-accessibility-persisted-restart.png) |

| 50k keyboard scrolling | Light high contrast | Dark zoom/roomy contrast |
|---|---|---|
| ![50k keyboard scrolling](../assets/linux-keyboard-scroll-50k.png) | ![Light high contrast](../assets/linux-atlas-light-contrast.png) | ![Dark zoom contrast](../assets/linux-atlas-dark-zoom-roomy.png) |

| Final MIME boundary smoke | Final Ctrl+Enter send smoke | Final search-anchor smoke |
|---|---|---|
| ![Final MIME boundary](../assets/linux-final-boundary-mime.png) | ![Final Ctrl Enter send](../assets/linux-final-ctrl-enter-send.png) | ![Final search anchor](../assets/linux-final-search-anchor.png) |

## Remaining honest caveats

- Text zoom scales list/reader typography, row padding, date headers, and row metrics; it is not yet a universal chrome/control scale.
- System theme remains a Dark fallback because Blood 0.0.26 exposes no OS theme query.
- Composer copy/cut/paste is application-local; native system clipboard integration is not claimed.
- At that application revision durable state used backup recovery and verified writes; the current offline-polish revision uses Blood 0.0.26 `std.sys.Fs.write_atomic` plus backups. Multi-file transactional mail-cache durability is still not claimed.
- Real Gmail/IMAP/OAuth/send remain disabled by design because upstream TLS/cryptography are unaudited.
