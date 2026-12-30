# BloodMail

**A native desktop mail client written in [Blood](https://blood-lang.org/), designed for Gmail-class workflows without a webview.**

BloodMail is being built as a cross-platform mail client targeting Linux, macOS, and Windows. The current repository contains a polished native demo shell, a deterministic local mail model, a provider-oriented architecture, Linux runtime validation, and an explicit safety gate around real account access. macOS and Windows runtime validation remain blocked until real machines are available.

> **Pre-alpha safety notice:** Blood's upstream cryptography and TLS are explicitly unaudited. Real Gmail/IMAP access, OAuth, tokens, and live sending are therefore disabled. This build uses deterministic synthetic mail only and must not be connected to a personal mailbox.

![BloodMail dark unified inbox on Linux](evidence/2026-12-30-milestone1940/native/shots/001-dark-inbox.png)

## Why BloodMail

Modern desktop mail should be fast, calm, keyboard-friendly, and transparent about where data goes. BloodMail explores that product shape in Blood:

- native rendering rather than Electron or an embedded browser
- deterministic local-first application state
- a provider boundary designed for Gmail first and IMAP/SMTP later
- public documentation of security limits instead of premature “production-ready” claims

## Current demo experience

The native shell already includes:

- unified inbox plus meaningful personal/work/empty per-account filtering with scoped unread counts and transport isolation
- Inbox, Starred, Sent, Drafts, Archive, Spam, Trash, Product, and Operations projections
- collapsible sidebar sections and a compact icon rail, including automatic rail adaptation in very narrow windows
- wide centered search over subject, participants, snippet, body, and attachment metadata, with a full-width second-row search field in very narrow windows
- dense grouped thread list with sender avatars, subject/preview hierarchy, independent unread/selection state, stars, attachment counts, multiselect with explicit clear, bulk and single-row actions, reversible read/unread state, bounded targeted undo, sorting, and an unread filter
- continuous virtualized thread scrolling over deterministic 100/1k/10k/50k/100k-thread fixtures with a bounded realized row window, bounded content-variable row heights, stable thread-id anchors across model updates and search filtering, keyboard scroll-to-index and PageUp/PageDown paging behavior, date headers, UTF-8-safe ellipsizing, and memoized row rendering
- resizable 320–480 pt thread-list split with local width persistence
- compact narrow-window list/reader navigation with Back and Escape behavior, validated at exact 1280, 768, and 320 pt window widths
- reader conversation cards, collapse/expand, reply/reply-all/forward, archive, star, reversible read/unread state, labels, trash, and a real More-actions menu
- safe synthetic/imported attachment previews with explicit two-step local export confirmation; imported MIME bytes are preserved exactly and generated demo attachments use labeled deterministic stand-ins
- composer recipient chips with explicit removal, validation, duplicate detection, attachments, multiline grapheme-aware editing, keyboard selection, Ctrl/Cmd+Enter demo-send routing, application-local copy/cut/paste, undo/redo, IME preedit/commit handling, drafts, autosave, recovery, and local queued demo sends
- true-black Dark, Light, and System theme modes with exact layout parity; System honestly falls back to Dark because Blood 0.0.26 does not expose an OS theme query
- Comfortable, Compact, and Roomy density modes
- persistent high-contrast palette adjustments and 85/100/115/130% text zoom for list/reader typography and row metrics
- versioned local persistence for theme, density, high contrast, zoom, split width, and crash-recoverable synthetic draft state, using atomic verified writes plus backup recovery for corrupted/truncated primary files
- loading, offline, failed-auth, error, truthful empty-account, and zero-result demo states with visible fixture reconnect actions and no fake completion
- bounded offline MIME `.eml` fixture parsing with line-aware multipart alternative/nested attachments, encoded-word/canonical-base64/quoted-printable decoding, transfer-decoded attachment sizes, deterministic HTML-to-text sanitization, path-safe attachment names, accurate import errors, and no network or remote-content fetch
- deterministic isolated `.invalid` loopback protocol state machines for fake IMAP, SMTP, and Gmail-HTTP-shaped contracts: ordered connect/auth/select/fetch, synthetic OAuth/token-placeholder transitions without token material, UIDVALIDITY/history checkpoints, pagination, incremental fetch, duplicate suppression, reversible flag mutations, conflict accounting, offline retry/backoff, timeout/crash/restart cursor preservation, draft-generation reconciliation, and exactly-once operation ledgers
- explicit uncertain delivery after timeout-after-write, reconciled by operation id and never collapsed into fake sent/failed state; outgoing reconciliation is account-scoped and cannot cross-submit after an account switch
- generation-based asynchronous refresh cancellation before fixture page application, plus truthful loading/offline/retry/error/empty states
- allocation-free ASCII case-insensitive search over resident thread metadata with lazy body/attachment fallback; source-index virtual projection avoids cloning 50k/100k rows on redraw/search

## Screenshots

All images are real native Linux window captures using synthetic fixtures; they are not mockups. Most committed atlas captures are cropped only to remove the external desktop panel; the intentionally small-window capture is additionally tightly cropped to the application bounds to remove unrelated background browser chrome. Application pixels are not edited and files are losslessly recompressed. The current product evidence matrices are in [`evidence/2026-12-30-product/native/`](evidence/2026-12-30-product/native/).

| Dense true-black inbox | Dense light inbox |
|---|---|
| ![Dense true-black inbox](evidence/2026-12-30-product/native/final-20d4ee8-shots/001-dense-dark.png) | ![Dense light inbox](evidence/2026-12-30-product/native/final-20d4ee8-shots/002-dense-light.png) |

| Narrow flattened Sent preview | Unified account scope |
|---|---|
| ![Narrow flattened Sent preview](evidence/2026-12-30-product/native/final-20d4ee8-shots/005-sent-320-flattened-zoom.png) | ![Unified account scope](evidence/2026-12-30-product/native/final-20d4ee8-shots/007-unified-card-zoom.png) |

| Visible undo | Search results | No-results state |
|---|---|---|
| ![Undo restored star](evidence/2026-12-30-polish/native/shots/006_undo_restored_star.png) | ![Search results](evidence/2026-12-30-polish/native/shots/014_search_results.png) | ![No search results](evidence/2026-12-30-polish/native/shots/015_search_no_results.png) |

| Bulk selection | Explicit clear | MIME import |
|---|---|---|
| ![Bulk selection](evidence/2026-12-30-polish/native/shots/017_bulk_two_selected.png) | ![Clear selection](evidence/2026-12-30-polish/native/shots/018_clear_selection.png) | ![Boundary-safe MIME import](evidence/2026-12-30-polish/native/shots/019_mime_import_boundary.png) |

| Attachment preview | Explicit export | Composer |
|---|---|---|
| ![Attachment preview](evidence/2026-12-30-polish/native/shots/020_attachment_preview.png) | ![Explicit local export](evidence/2026-12-30-polish/native/shots/022_export_confirm_armed.png) | ![New composer](evidence/2026-12-30-polish/native/shots/023_compose_new.png) |

| Reply all | Draft recovery | Offline retry |
|---|---|---|
| ![Reply-all composer](evidence/2026-12-30-polish/native/shots/033_reply_all_composer.png) | ![Recovered draft](evidence/2026-12-30-polish/native/shots/029_recovered_draft_body.png) | ![Offline retry without fake completion](evidence/2026-12-30-polish/native/shots/036_offline_retry_no_fake_complete.png) |

| Accounts/settings | Light high contrast | Dark high contrast |
|---|---|---|
| ![Accounts and settings](evidence/2026-12-30-polish/native/shots/039_settings_accounts_rows.png) | ![Light high-contrast zoom compact](evidence/2026-12-30-polish/native/shots/041_light_highcontrast_zoom130_compact.png) | ![Dark high-contrast zoom compact](evidence/2026-12-30-polish/native/shots/042_dark_highcontrast_zoom130_compact.png) |

| Small-window layout | 50k continuous scroll | 100k continuous scroll |
|---|---|---|
| ![Small-window compact layout](evidence/2026-12-30-polish/native/shots/044_small_window_compact_layout.png) | ![50k continuous scrolling](evidence/2026-12-30-polish/native/shots/049_fixture_50k_wheel_continuous.png) | ![100k continuous scrolling](evidence/2026-12-30-polish/native/shots/052_fixture_100k_wheel_continuous.png) |

## Redesign evidence

| Before (`d4ad08d`) | After |
|---|---|
| ![Before: raw three-pane skeleton](assets/before-linux-inbox.png) | ![After: offline-polished dark inbox](evidence/2026-12-30-polish/native/shots/001_unified_inbox_threaded_reader.png) |

## Platform status

| Platform | Status | Evidence |
|---|---|---|
| Linux x86_64 | Native demo validated | Live interaction matrix and screenshots in this repository |
| macOS arm64 | Blood host exists upstream; BloodMail validation blocked | No macOS machine was available for this validation pass |
| Windows x86_64 | Blood host is experimental upstream; BloodMail validation blocked | No Windows machine was available for this validation pass |

Cross-compilation is not treated as runtime validation.

## Architecture

```text
┌─────────────────────────────────────────────────────┐
│ Native desktop UI                                   │
│ titlebar, sidebar, thread list, reader, composer    │
├─────────────────────────────────────────────────────┤
│ Application state                                   │
│ selection, filters, theme, density, drafts, outbox  │
├─────────────────────────────────────────────────────┤
│ Mail domain                                         │
│ accounts, labels, threads, messages, attachments    │
├─────────────────────────────────────────────────────┤
│ Provider boundary                                   │
│ mock provider, future Gmail/IMAP adapters           │
├─────────────────────────────────────────────────────┤
│ Local persistence                                   │
│ versioned prefs/draft recovery; cache/queue planned │
└─────────────────────────────────────────────────────┘
```

Detailed documentation lives in [`docs/`](docs/):

- [Architecture](docs/architecture.md)
- [Provider integration strategy](docs/providers.md)
- [Gmail integration setup](docs/gmail-setup.md)
- [Security and privacy model](docs/security.md)
- [Performance and benchmark evidence](docs/performance.md)
- [Screenshot atlas](docs/screenshot-atlas.md)
- [Linux native validation matrix](docs/validation-linux.md)
- [Final virtualization validation matrix](docs/validation-final-linux.md)
- [December 30 offline-polish Linux validation](docs/validation-offline-polish-linux.md)
- [December 30 responsive/offline validation](docs/validation-responsive-linux.md)
- [December 30 product-polish validation](docs/validation-product-linux.md)
- [December 30 product/security validation](docs/validation-milestone1940-linux.md)
- [Development guide](docs/development.md)
- [Roadmap](docs/roadmap.md)

## Development

BloodMail uses Blood `0.0.26`. Linux native UI development requires Clang 19 or newer, `wgpu-native` v29, Vulkan, and the native window/text dependencies documented in [`docs/development.md`](docs/development.md).

```sh
# Validate the package
BLOOD_CC=/usr/bin/clang-19 blood check
BLOOD_CC=/usr/bin/clang-19 blood lint
BLOOD_CC=/usr/bin/clang-19 blood test

# Run reproducible local model/projection benchmarks
BLOOD_CC=/usr/bin/clang-19 blood bench

# Run the deterministic native demo
BLOOD_CC=/usr/bin/clang-19 blood build -o bloodmail
./bloodmail
```

The current validation snapshot is `155/155` automated tests, zero lint findings, sixteen passing benchmark entry points, exact free Linux regression CI, paired baseline/current native-process runs, concurrent 30-minute 50k/100k passive soaks, a broad 43-row physical interaction matrix, and exact final-binary focused retests. See [`docs/validation-milestone1940-linux.md`](docs/validation-milestone1940-linux.md) and [`docs/performance.md`](docs/performance.md) for exact measurements, raw evidence paths, and limitations.

## Security boundary

No real mailbox, OAuth token, user secret, personal fixture, external content fetch, or live send is used. “Send demo” operations are local deterministic state transitions and are labeled as such. Remote images and external attachment content are blocked by design in the demo.

Do not use this repository for production mail until the security checklist in [`docs/security.md`](docs/security.md) is complete.

## License

MIT. See [LICENSE](LICENSE).
