# BloodMail

**A native desktop mail client written in [Blood](https://blood-lang.org/), designed for Gmail-class workflows without a webview.**

BloodMail is a cross-platform mail client for Linux, macOS, and Windows. The current repository contains a polished native demo shell, a deterministic local mail model, a provider-oriented architecture, and an explicit safety gate around real account access.

> **Pre-alpha safety notice:** Blood's upstream cryptography and TLS are explicitly unaudited. Real Gmail/IMAP access, OAuth, tokens, and live sending are therefore disabled. This build uses deterministic synthetic mail only and must not be connected to a personal mailbox.

![BloodMail dark inbox on Linux](assets/linux-inbox-dark.png)

## Why BloodMail

Modern desktop mail should be fast, calm, keyboard-friendly, and transparent about where data goes. BloodMail explores that product shape in Blood:

- native rendering rather than Electron or an embedded browser
- deterministic local-first application state
- a provider boundary designed for Gmail first and IMAP/SMTP later
- public documentation of security limits instead of premature “production-ready” claims

## Current demo experience

The native shell already includes:

- unified inbox plus per-account filtering with scoped unread counts
- Inbox, Starred, Sent, Drafts, Archive, Spam, Trash, Product, and Operations projections
- collapsible sidebar sections and a compact icon rail
- wide centered search over subject, participants, snippet, body, and attachment metadata
- grouped thread list with unread state, stars, attachment counts, multiselect, bulk actions, undo, sorting, and an unread filter
- continuous virtualized thread scrolling over deterministic 100/1k/10k/50k-thread fixtures with a bounded realized row window, bounded content-variable row heights, stable thread-id anchors across model updates and search filtering, keyboard scroll-to-index behavior, date headers, UTF-8-safe ellipsizing, and memoized row rendering
- resizable 320–480 pt thread-list split with local width persistence
- compact narrow-window list/reader navigation with Back and Escape behavior
- reader conversation cards, collapse/expand, reply/reply-all/forward, archive, star, read state, labels, and trash
- safe synthetic attachment previews with explicit two-step demo download confirmation
- composer recipient chips with explicit removal, validation, duplicate detection, attachments, multiline grapheme-aware editing, keyboard selection, Ctrl/Cmd+Enter demo-send routing, application-local copy/cut/paste, undo/redo, IME preedit/commit handling, drafts, autosave, recovery, and local queued demo sends
- Light, Dark, and System theme modes; System honestly falls back to Dark because Blood 0.0.26 does not expose an OS theme query
- Comfortable, Compact, and Roomy density modes
- persistent high-contrast palette adjustments and 85/100/115/130% text zoom for list/reader typography and row metrics
- versioned local persistence for theme, density, high contrast, zoom, split width, and crash-recoverable synthetic draft state, with backup recovery for corrupted/truncated primary files
- loading, offline, failed-auth, error, empty, and zero-result demo states
- bounded offline MIME `.eml` fixture parsing with line-aware multipart alternative/nested attachments, encoded-word/canonical-base64/quoted-printable decoding, transfer-decoded attachment sizes, deterministic HTML-to-text sanitization, path-safe attachment names, accurate import errors, and no network or remote-content fetch
- fixture-only synchronization pages with cursors, cancellation, offline retry backoff, idempotent duplicate/out-of-order event handling, and reversible archive/delete tombstones

## Screenshots

All images are real native Linux window captures using synthetic fixtures; they are not mockups.

| Light inbox | Conversation | Composer |
|---|---|---|
| ![Light inbox](assets/linux-inbox-light.png) | ![Thread conversation](assets/linux-thread-conversation.png) | ![Composer](assets/linux-composer.png) |

| Attachment preview | Settings | Empty search |
|---|---|---|
| ![Attachment preview](assets/linux-attachment-preview.png) | ![Settings](assets/linux-settings.png) | ![Empty search](assets/linux-search-empty.png) |

| Compact list | Compact reader | 1k fixture |
|---|---|---|
| ![Compact list](assets/linux-compact-list.png) | ![Compact reader](assets/linux-compact-reader.png) | ![1k fixture](assets/linux-fixture-1k.png) |

| Unread filter | Draft recovery | Account scope |
|---|---|---|
| ![Unread filter](assets/linux-unread-filter.png) | ![Draft recovery](assets/linux-draft-recovery.png) | ![Account scope](assets/linux-account-scope.png) |

| Fresh dark 100-thread fixture | Fresh light 100-thread fixture | Offline MIME import |
|---|---|---|
| ![Fresh dark fixture](assets/linux-after-dark-100.png) | ![Fresh light fixture](assets/linux-after-light-100.png) | ![Offline MIME import](assets/linux-after-mime-import.png) |

| Continuous 10k scrolling | Malformed MIME blocked | 10k draft recovery |
|---|---|---|
| ![Continuous virtual scrolling](assets/linux-virtual-scroll-10k.png) | ![Malformed MIME blocked](assets/linux-mime-malformed-blocked.png) | ![Draft recovery with 10k fixture](assets/linux-draft-recovery-10k.png) |

### Accessibility and theme atlas

| Light standard | Light high contrast | Dark standard |
|---|---|---|
| ![Light standard](assets/linux-atlas-light-standard.png) | ![Light high contrast](assets/linux-atlas-light-contrast.png) | ![Dark standard](assets/linux-atlas-dark-standard.png) |

| Dark high contrast | Light compact zoom 130% | Dark roomy high-contrast zoom 130% |
|---|---|---|
| ![Dark high contrast](assets/linux-atlas-dark-contrast.png) | ![Light compact zoom](assets/linux-atlas-light-zoom-compact.png) | ![Dark roomy zoom contrast](assets/linux-atlas-dark-zoom-roomy.png) |

## Redesign evidence

| Before (`d4ad08d`) | After |
|---|---|
| ![Before: raw three-pane skeleton](assets/before-linux-inbox.png) | ![After: redesigned dark inbox](assets/linux-inbox-dark.png) |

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
- [December 30 final Linux validation](docs/validation-dec30-linux.md)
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

The current working validation snapshot is `105/105` automated tests, zero lint findings, ten passing benchmark entry points, 20 paired baseline/current native-process runs, and a fresh targeted native Linux regression matrix. See [`docs/validation-linux.md`](docs/validation-linux.md) and [`docs/performance.md`](docs/performance.md) for exact measurements, raw evidence paths, and limitations.

## Security boundary

No real mailbox, OAuth token, user secret, personal fixture, external content fetch, or live send is used. “Send demo” operations are local deterministic state transitions and are labeled as such. Remote images and external attachment content are blocked by design in the demo.

Do not use this repository for production mail until the security checklist in [`docs/security.md`](docs/security.md) is complete.

## License

MIT. See [LICENSE](LICENSE).
