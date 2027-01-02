# BloodMail

**A native desktop mail client written in [Blood](https://blood-lang.org/), designed for Gmail-class workflows without a webview.**

BloodMail is being built as a cross-platform mail client targeting Linux, macOS, and Windows. The current repository contains a polished native demo shell, a deterministic local mail model, a provider-oriented architecture, Linux runtime validation, and an explicit safety gate around real account access. macOS and Windows runtime validation remain blocked until real machines are available.

> **Pre-alpha safety notice:** Blood's upstream cryptography and TLS are explicitly unaudited. Real Gmail/IMAP access, OAuth, tokens, and live sending are therefore disabled. This build uses deterministic synthetic mail only and must not be connected to a personal mailbox.

![BloodMail dark unified inbox on Linux](evidence/2027-01-02-calendar-design/native/static/static-after-1280-dark.png)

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
- wide centered search over subject, participants, snippet, body, and attachment metadata (scaled lazy bodies included without corpus duplication; realistic lazy reader bodies are currently searchable after materialization), with a full-width second-row search field in very narrow windows
- dense grouped thread list with sender avatars, subject/preview hierarchy, truthful local label chips, independent unread/selection state, stars, attachment counts, multiselect with explicit clear, bulk and single-row actions, reversible read/unread state, bounded targeted undo, sorting, and an unread filter
- continuous virtualized thread scrolling over deterministic 100/1k/10k/50k/100k/250k-thread fixtures with a bounded realized row window, bounded content-variable row heights, stable thread-id anchors across model updates and search filtering, keyboard scroll-to-index and PageUp/PageDown paging behavior, date headers, UTF-8-safe ellipsizing, and memoized row rendering
- resizable 320–480 pt thread-list split with local width persistence
- compact narrow-window list/reader navigation with Back and Escape behavior, validated at exact 1920, 1440, 1280, 768, 480, 390, and 320 px window widths
- deterministic local Calendar workspace with Day/Week/Month modes, event details, unified/per-account fixture isolation, compact agenda/month indicators, keyboard navigation, and truthful no-CalDAV disclosure
- contextual workspace chrome: explicit Mail/Calendar titlebar tabs, mail-only archive/read/trash actions in Mail, Today in Calendar, scoped calendar search over fixture titles/locations/notes/accounts, mobile navigation workspace switching, and a mobile calendar mode toolbar rather than misleading mail actions
- reader conversation cards, collapse/expand, reply/reply-all/forward, archive, star, reversible read/unread state, labels, trash, and a real More-actions menu
- desktop focus-reader mode that hides the thread list on wide layouts and restores it through a visible Show list control
- safe synthetic/imported attachment previews with explicit two-step local export confirmation; imported MIME bytes are preserved exactly and generated demo attachments use labeled deterministic stand-ins
- composer recipient chips with explicit removal, validation, duplicate detection, attachments, multiline grapheme-aware editing, keyboard selection, Ctrl/Cmd+Enter demo-send routing, application-local copy/cut/paste, undo/redo, drafts, autosave, recovery, and local queued demo sends
- IME preedit/commit data-path handling in the composer model; live platform IME integration is not claimed on the current Linux X11 validation host
- unified neutral Dark, Light, and System theme modes with exact layout parity; System honestly falls back to Dark because Blood 0.0.26 does not expose an OS theme query
- Comfortable, Compact, and Roomy density modes
- persistent high-contrast palette adjustments and 85/100/115/130% text zoom for list/reader typography and row metrics
- versioned local persistence for theme, density, high contrast, zoom, split width, and crash-recoverable synthetic draft state, using atomic verified writes plus backup recovery for corrupted/truncated primary files
- loading, offline, failed-auth, error, truthful empty-account, and zero-result demo states with visible fixture reconnect actions and no fake completion
- bounded offline MIME `.eml` fixture parsing with line-aware multipart alternative/nested attachments, encoded-word/canonical-base64/quoted-printable decoding, transfer-decoded attachment sizes, deterministic HTML-to-text sanitization, path-safe attachment names, accurate import errors, and no network or remote-content fetch
- deterministic isolated `.invalid` loopback protocol state machines for fake IMAP, SMTP, Gmail-HTTP-shaped, and CalDAV-shaped contracts: ordered connect/auth/select/fetch, synthetic OAuth/token-placeholder transitions without token material, UIDVALIDITY/history checkpoints, pagination, incremental fetch, duplicate suppression, reversible flag mutations, conflict accounting, offline retry/backoff, timeout/crash/restart cursor preservation, draft-generation reconciliation, calendar sync-token/tombstone reconciliation, and exactly-once operation ledgers
- explicit uncertain delivery after timeout-after-write, reconciled by operation id and never collapsed into fake sent/failed state; outgoing reconciliation is account-scoped and cannot cross-submit after an account switch
- generation-based asynchronous refresh cancellation before fixture page application, plus truthful loading/offline/retry/error/empty states
- allocation-free ASCII case-insensitive search over resident thread metadata with lazy body/attachment fallback; source-index virtual projection avoids cloning 50k/100k rows on redraw/search

## Screenshots

All images are real native Linux window captures using synthetic fixtures; they are not mockups. The current exact-final evidence matrices are in [`evidence/2027-01-02-product-quality/native/physical/`](evidence/2027-01-02-product-quality/native/physical/) and the width/theme atlas is in [`docs/screenshot-atlas.md`](docs/screenshot-atlas.md).

| Neutral dark desktop | Light desktop |
|---|---|
| ![Neutral dark desktop inbox](evidence/2027-01-02-calendar-design/native/static/static-after-1280-dark.png) | ![Light desktop inbox](evidence/2027-01-02-calendar-design/native/static/static-after-1280-light.png) |

| Narrow inbox | Narrow composer | Search results |
|---|---|---|
| ![Narrow inbox](evidence/2027-01-02-product-quality/native/shots/narrow-inbox.png) | ![Narrow composer](evidence/2027-01-02-product-quality/native/shots/narrow-composer-cc-bcc.png) | ![Exact search results](evidence/2027-01-02-product-quality/native/shots/workflow-search-exact.png) |

| Reply all | Attachment export | Settings |
|---|---|---|
| ![Reply-all composer](evidence/2027-01-02-product-quality/native/shots/workflow-replyall-composer.png) | ![Attachment export confirmation](evidence/2027-01-02-product-quality/native/shots/workflow-attachment-export-armed.png) | ![Settings](evidence/2027-01-02-product-quality/native/shots/settings-open.png) |

| Multi-select | Undo | Offline state |
|---|---|---|
| ![Multi-select](evidence/2027-01-02-product-quality/native/shots/workflow-multi-select.png) | ![Archive undo](evidence/2027-01-02-product-quality/native/shots/workflow-archive-undo.png) | ![Offline banner](evidence/2027-01-02-product-quality/native/shots/offline-banner.png) |

| Calendar week | Compact calendar | Keyboard-selected event |
|---|---|---|
| ![Wide calendar week](evidence/2027-01-02-calendar-design/native/interactions/calendar-week-1920-dark.png) | ![Compact calendar month](evidence/2027-01-02-calendar-design/native/interactions/calendar-month-320-dark.png) | ![Calendar event detail](evidence/2027-01-02-calendar-design/native/interactions/calendar-day-detail-1280-dark.png) |

| 320 px light inbox | 480 px dark inbox | 768 px light inbox | 1920 px dark inbox |
|---|---|---|---|
| ![320 px light inbox](evidence/2027-01-02-calendar-design/native/static/static-after-320-light.png) | ![480 px dark inbox](evidence/2027-01-02-calendar-design/native/static/static-after-480-dark.png) | ![768 px light inbox](evidence/2027-01-02-calendar-design/native/static/static-after-768-light.png) | ![1920 px dark inbox](evidence/2027-01-02-calendar-design/native/static/static-after-1920-dark.png) |

## Redesign evidence

| Before (`d4ad08d`) | After |
|---|---|
| ![Before: raw three-pane skeleton](assets/before-linux-inbox.png) | ![After: polished dark inbox](evidence/2027-01-02-product-quality/native/static-after/static-after-1280-dark.png) |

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

- [Project status and next steps](docs/project-status.md)
- [Installation and building from source](docs/installation.md)
- [Architecture](docs/architecture.md)
- [Product reference and design direction](docs/design-outlook-reference.md)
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
- [December 30 Outlook-inspired redesign validation](docs/validation-redesign-linux.md)
- [December 31 polish/performance validation](docs/validation-polish-dec31-linux.md)
- [December 31 transport-readiness validation](docs/validation-transport-readiness-dec31-linux.md)
- [January 2 calendar/design validation](docs/validation-calendar-design-jan02-linux.md)
- [January 2 renderer-floor/content-surface validation](docs/validation-render-floor-jan02-linux.md)
- [January 2 product-quality/capacity/transport validation](docs/validation-product-quality-jan02-linux.md)
- [January 2 UX/accessibility/performance-preservation validation](docs/validation-ux-accessibility-jan02-linux.md)
- [January 2 first-visible-content/input validation](docs/validation-first-content-jan02-linux.md)
- [January 1 startup/render/UX validation](docs/validation-startup-render-ux-jan01-linux.md)
- [January 1 posting-memory validation](docs/validation-posting-memory-jan01-linux.md)
- [January 1 general-search/startup validation](docs/validation-general-index-jan01-linux.md)
- [December 31 next-performance validation](docs/validation-next-performance-dec31-linux.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Release checklist](docs/release-checklist.md)
- [Development guide](docs/development.md)
- [Roadmap](docs/roadmap.md)
- [Changelog](CHANGELOG.md)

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

The current validation snapshot is `229/229` automated tests, zero lint findings, thirty-one passing benchmark entry points, and exact free Linux regression CI. The latest exact-calendar-head paired realistic positive-search input-to-visible upper-bound X11 capture reports `25.687/32.761 ms` and `21.956/37.578 ms` median/p95 at 100k/250k, both inside the ≤60 ms p95 goal; same-run final10 baselines were `45.663/67.188 ms` and `41.335/61.342 ms`, with paired median deltas of `-21.553 ms` and `-18.224 ms`. The preceding exact-final physical interaction matrix remains 127 PASS / 0 FAIL / 4 BLOCKED across 131 rows, whose blocked platform rows are never counted as passes; a fresh matrix is rerun after larger product slices. Earlier exact final10 realistic search results were `48.982/63.815 ms` and `43.013/57.012 ms` median/p95. Present-start latency remains small (`2.176/3.942 ms` and `2.360/6.147 ms` median/p95), while software present duration dominates. Paired startup/first-content/RSS at realistic100k/250k is measured exactly rather than claimed as a win; final RSS medians are `198906/252334 KiB`. The corrected 60-minute active+idle soak completed with idle RSS exactly flat at `203072/259376 KiB` for the full idle half, constant 38 threads, and median 0.000% idle CPU; active use had small high-water drift (`+1288/+4652 KiB` post-warm, only `+196/+248 KiB` in the last 10 active minutes), so the honest verdict is no unbounded growth observed rather than byte-flat active memory. Responsive compose/search, long Cyrillic/RTL recipient constraints, draft recovery, attachment/MIME errors, sync states, folders, shortcuts, multiple selection, and realistic 100k/250k reader correctness are covered by real native captures, including 100% crops and exact hashes. See [`docs/validation-render-floor-jan02-linux.md`](docs/validation-render-floor-jan02-linux.md), [`docs/validation-product-quality-jan02-linux.md`](docs/validation-product-quality-jan02-linux.md), [`docs/performance.md`](docs/performance.md), and [`docs/screenshot-atlas.md`](docs/screenshot-atlas.md) for exact measurements, raw evidence paths, screenshots, and limitations.

## Security boundary

No real mailbox, OAuth token, user secret, personal fixture, external content fetch, or live send is used. “Send demo” operations are local deterministic state transitions and are labeled as such. Remote images and external attachment content are blocked by design in the demo.

Do not use this repository for production mail until the security checklist in [`docs/security.md`](docs/security.md) is complete.

## License

MIT. See [LICENSE](LICENSE).
