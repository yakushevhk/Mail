# BloodMail offline-polish native validation

Final application-code commit: `addfee96b8f547aa677a5aa66bb6167db19a6797`  
Interactive validation binary SHA256: `10a02d6994e4d88133787e1e3370f8f58c04336a6a5d99556fdfce2927855fb2`  
Release measurement binary SHA256: `9dacb8b18da7f89c35a8ef7fe3f9bd304dd2d003661a704302a35ff4255a604f`  
Platform: Linux x86_64, X11/VNC, physical display 2560×1920  
Data: deterministic synthetic fixtures only; no real mailbox, OAuth, credentials, network send, external HTML, or personal data.

## Result summary

Automated local gate: `blood check` pass, `blood lint` 0 findings, `blood test` **122/122**, `blood bench` **14/14 entry points**, `blood build` pass.

Hosted regression CI: [`52731931193`](https://github.com/yakushevhk/Mail/actions/runs/52731931193) is green on exact commit `addfee96b8f547aa677a5aa66bb6167db19a6797` using the free GitHub-hosted `ubuntu-24.04` runner. It ran frozen check/lint/tests/benches and a release build; no paid or self-hosted runner was used.

Native interaction evidence:

| Matrix | Revision/binary relationship | Result |
|---|---|---|
| [Full offline-workflow matrix](../evidence/2026-12-30-polish/native/FINAL_NATIVE_MATRIX.md) | `7452509` runtime commit / SHA256 `4abd3772aa838d1397125fe7b95ab74ea9cba12121838fa8723b25a070b6a700` | **55 PASS / 0 FAIL / 0 BLOCKED / 1 UNSUPPORTED** |
| [Final undo addendum](../evidence/2026-12-30-polish/native/undo-addendum/UNDO_ADDENDUM_MATRIX.md) | final `addfee9` / SHA256 `10a02d6994e4d88133787e1e3370f8f58c04336a6a5d99556fdfce2927855fb2` | **15 PASS / 0 FAIL / 0 BLOCKED** |

The full matrix was run immediately before the targeted-undo commit. That later commit changed only the internal representation of undo snapshots and benchmark coverage; it did not change layout, MIME, composer, transport, theming, or fixture generation. Because undo is user-visible, the final binary still received the focused 15-row live native addendum above: every single-action Undo type, bulk Undo, offline smoke, search smoke, 100k scrolling/action/undo, exact hash, and RSS sampling. This is stated explicitly rather than claiming that all 55 rows were rerun at the final SHA.

## Covered workflows

The committed real native screenshot atlas covers:

- unified inbox and threaded reader
- personal/work account switching and account-scoped unread state
- Inbox, Unread, Starred, Archive, Trash, and label projections
- single read/star/archive/trash/label actions
- visible Undo for every one of those single-action types in the final binary
- bulk selection, bulk Trash, explicit Clear selection, and bulk Undo
- search results, no-results, and clear restoration
- continuous virtual scrolling and keyboard navigation at 1k/50k/100k fixtures
- boundary-inline MIME import and plain-text body preservation
- attachment preview, explicit confirmation, exact decoded-byte export
- compose new/reply/reply-all/forward
- invalid-recipient send blocking, valid Ctrl/Cmd+Enter exactly-once fixture send, plain-Enter newline
- draft autosave, abrupt-kill recovery, valid-backup recovery after corrupt primary state, and primary self-healing
- offline/sync-failed/auth-required refresh preservation without fabricated progress or fake completion
- offline queued demo send retry without claiming delivery
- settings, accounts, privacy, shortcuts, diagnostics
- light/dark parity, high contrast, zoom 130%, compact density, persistence across restart
- small-window compact layout

## Key final-binary undo evidence

The final addendum closed the previous matrix caveat. Actual visible Undo clicks were separately verified after star, mark-read, archive, trash, and Product-label removal, plus bulk Trash. Input-harness retries caused by 6–7 second VNC round trips are documented as harness timing misses, not app failures.

At 100k scale, the real process VmRSS samples were:

| Moment | VmRSS |
|---|---:|
| before visible-row star action | 349076 KiB |
| while Undo notice visible | 349132 KiB |
| after Undo | 349092 KiB |
| after notice expiry | 349088 KiB |

The +56 KiB transient delta is allocator-noise scale and does not indicate full-corpus snapshot growth. The corresponding benchmark comparison is in [`performance.md`](performance.md#undo-memory-optimization-proof).

## CI and reproducibility evidence

- [local gate summary](../evidence/2026-12-30-polish/local-gate/SUMMARY.txt) with raw check/lint/test/build output and reproduced release SHA256 `9dacb8b18da7f89c35a8ef7fe3f9bd304dd2d003661a704302a35ff4255a604f`
- [no application-source drift after `addfee9`](../evidence/2026-12-30-polish/local-gate/no-app-source-drift.txt)
- [CI run metadata](../evidence/2026-12-30-polish/ci/run-metadata.json)
- [CI job log](../evidence/2026-12-30-polish/ci/job-log.txt)
- [CI bench output](../evidence/2026-12-30-polish/ci/bench-results.txt)
- [CI binary checksum](../evidence/2026-12-30-polish/ci/bloodmail-ci.sha256)
- [Blood version](../evidence/2026-12-30-polish/ci/blood-version.txt)
- [Clang version](../evidence/2026-12-30-polish/ci/clang-version.txt)
- [no-network source/runtime audit](../evidence/2026-12-30-polish/no-network-audit.txt): zero matches for the audited network/process/socket patterns in application `.blood` sources; an eight-second `strace` runtime network trace recorded only AF_UNIX local X11/display IPC and zero AF_INET/AF_INET6 operations ([raw trace](../evidence/2026-12-30-polish/network-strace.txt))
- [secret-pattern scan](../evidence/2026-12-30-polish/secret-scan.txt): zero GitHub token, Google token/key, or private-key-shaped matches in the working tree

The workflow pins Blood 0.0.26 and `wgpu-native` v29.0.1.1 archive hashes. It installs Clang 19.1.7 from the official LLVM apt repository using a pinned repository-key hash and package version because the runner's preinstalled Clang 18 cannot compile upstream Blood UI's C23 `#embed` usage. The first CI attempts exposed and fixed three real workflow issues: missing package-receipt fetch, missing Clang 19, and the incorrect upload-artifact `files` input. Those failures are part of the evidence trail, not hidden.

## Screenshot evidence

Screenshots are real native Linux window captures using synthetic fixtures. Most captures are cropped only to remove the external desktop panel; the intentionally small-window capture is additionally tightly cropped to the application bounds to remove unrelated background browser chrome. Application pixels are not edited and files are losslessly recompressed. Processing note: [`../evidence/2026-12-30-polish/native/SCREENSHOT_PROCESSING.txt`](../evidence/2026-12-30-polish/native/SCREENSHOT_PROCESSING.txt).

Representative current captures:

| Unified inbox | Visible Undo | Offline state preserved |
|---|---|---|
| ![Unified inbox](../evidence/2026-12-30-polish/native/shots/001_unified_inbox_threaded_reader.png) | ![Undo restored](../evidence/2026-12-30-polish/native/shots/006_undo_restored_star.png) | ![Offline retry](../evidence/2026-12-30-polish/native/shots/036_offline_retry_no_fake_complete.png) |

| Attachment export | Draft recovery | Settings/accessibility |
|---|---|---|
| ![Attachment export](../evidence/2026-12-30-polish/native/shots/022_export_confirm_armed.png) | ![Draft recovery](../evidence/2026-12-30-polish/native/shots/029_recovered_draft_body.png) | ![Light high contrast](../evidence/2026-12-30-polish/native/shots/041_light_highcontrast_zoom130_compact.png) |

| Final bulk Undo | Final 100k Undo | 100k scrolling |
|---|---|---|
| ![Final bulk undo](../evidence/2026-12-30-polish/native/undo-addendum/shots/025_bulk_undo_restored_selection_cleared.png) | ![Final 100k undo](../evidence/2026-12-30-polish/native/undo-addendum/shots/034_100k_undo_restored.png) | ![100k scrolling](../evidence/2026-12-30-polish/native/shots/052_fixture_100k_wheel_continuous.png) |

## Honest BLOCKED / UNSUPPORTED rows

| Area | Status | Evidence-based reason and next step |
|---|---|---|
| Separate black-white theme beyond Light/Dark/System | UNSUPPORTED | no such product control exists; light and dark parity plus high contrast were validated instead |
| Live IME/Cyrillic committed input | BLOCKED | Linux VNC injection does not reliably deliver/commit IME text; no IME support claim is made. Next step: real Linux IBus/Fcitx or macOS hardware validation with a minimal upstream repro if it fails |
| Exact input-to-present latency decomposition | BLOCKED | no correlated input/frame-present timestamps in the VNC/computer harness. Next step: upstream frame-present/event instrumentation |
| Exact render-node/allocation counters | UNSUPPORTED | Blood 0.0.26 exposes no public application-level diagnostic surface for these counters |
| macOS runtime validation | BLOCKED | no real macOS machine available; cross-compilation is not execution evidence |
| Windows runtime validation | BLOCKED | no real Windows machine available; upstream Windows host remains experimental and unvalidated here |
| System theme | fallback only | Blood 0.0.26 exposes no OS theme query; System honestly falls back to Dark |
| Native system clipboard | not claimed | composer copy/cut/paste is application-local in this build |

## Remaining product caveats

- Text zoom scales list/reader typography, row padding, date headers, and row metrics; it is not yet universal chrome/control scaling.
- Outgoing operations remain in-memory deterministic demo state and do not survive process restart.
- Mail indexes/provider cache are not yet durable across restart; only preferences and draft lifecycle state are.
- Atomic verified file writes reduce partial-write exposure, but multi-file transactional mailbox-cache durability is not claimed.
- Attachment export uses the documented deterministic local destination (`BLOODMAIL_EXPORT`, `BLOODMAIL_EXPORT_DIR`, or `.bloodmail-exports` fallback); native file-picker integration is not claimed in Blood 0.0.26.
- Real Gmail/IMAP/OAuth/send remain disabled by design because upstream TLS/cryptography are unaudited.
