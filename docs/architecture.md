# Architecture

BloodMail is a local-first native desktop application. The UI consumes normalized domain objects and explicit application state; it does not embed a browser and does not talk directly to Gmail or IMAP.

## Current implementation shape

```text
┌────────────────────────────────────────────────────────────┐
│ ui_shell.blood                                             │
│ native titlebar, sidebar, list, reader, composer, settings │
├────────────────────────────────────────────────────────────┤
│ application reducer                                        │
│ deterministic Msg → AppState transitions                   │
├────────────────────────────────────────────────────────────┤
│ model.blood                                                │
│ accounts, labels, threads, messages, attachments, search   │
├────────────────────────────────────────────────────────────┤
│ mock_provider.blood                                        │
│ deterministic accounts, fixtures, scaled threads/messages  │
├────────────────────────────────────────────────────────────┤
│ provider.blood                                             │
│ capability and future provider boundary                    │
└────────────────────────────────────────────────────────────┘
```

## Native UI

The interface is implemented with Blood's native `ui` package. There is no Electron, webview, SwiftUI, Qt, or Rust UI layer.

Important UI mechanisms:

- declarative rows, columns, stacks, scroll regions, fields, buttons, overlays, drag handlers, and keyboard bindings
- a reusable palette/token layer for Light, Dark, and System-fallback themes
- Comfortable, Compact, and Roomy density-dependent spacing and typography
- memoized thread-row regions keyed by state-covering stamps, including theme, density, zoom, contrast, width, selection, and content inputs
- modal overlays with input blocking and explicit Escape behavior
- compact-width navigation that switches between list and reader instead of squeezing three panes
- a custom committed-text multiline composer editor because upstream `SharedDocument` does not expose enough document state for send validation and body extraction

## Keyboard and accessibility semantics

Interactive rows and custom buttons are ordinary native UI nodes rather than drawn-only text. They declare explicit focus geometry, participate in toolkit Tab traversal, and keep Enter/Space activation semantics. In multi-pane layouts Enter activates the focused control; the global open-selected shortcut is intentionally limited to the single-pane phone layout so it cannot preempt focused-row activation.

Folder, account, unified-inbox, section, and conversation rows expose selection or expansion state through the UI accessibility layer. Conversation rows use an explicit accessible name built from the full sender and model subject plus read/checked state, rather than relying on ellipsized visual copy. Mailbox and account names include exact singular/plural/zero unread counts. A headless Blood semantic-tree regression inspects the generated tree for these names and states; external AT-SPI/screen-reader validation remains a separate platform limitation documented in the validation reports.

Compact multiselect uses the conversation pane's width rather than the whole window width. When the pane is narrow, bulk actions stack into readable rows so destructive and non-destructive labels remain complete instead of depending on ellipsis.

## Calendar workspace

The Calendar workspace is currently a deterministic local fixture surface, not a CalDAV account or live system-calendar integration. It uses explicit `CalendarEvent` values with day offsets and minute-of-day times so tests and screenshots do not depend on the host clock. Day, week, and month modes share one anchor offset. Wide layouts use a seven-column week grid or month cells plus a persistent detail column; compact layouts switch to vertical agenda cards, and compact month cells show truthful event-count indicators instead of squeezing event titles into one-character columns. Selecting a day opens Day mode; selecting an event opens time, date, account, location, and notes detail.

Calendar keyboard behavior is explicit: Left/Right move the fixture period, `D`/`W`/`M` choose modes when the Calendar workspace is focused, Up/Down step through visible fixture events, and Escape closes event detail before other workspace-level Escape behavior. Events are filtered by the same unified/per-account fixture boundary as mail; no CalDAV, invitations, recurrence, editing, or live synchronization is implied.

Workspace chrome is contextual. Desktop and medium widths use explicit Mail/Calendar titlebar tabs; mail archive/read/trash actions appear only in Mail, while Calendar exposes Today and a scoped calendar-search field. Calendar search is independent from mail search and filters deterministic title, location, notes, and account text. On phone widths the navigation sheet retains large workspace switching controls, and the bottom toolbar switches from mail actions to Day/Week/Month modes in Calendar.

Transport readiness includes a separate CalDAV-shaped deterministic loopback contract in `provider.blood`: `.invalid` endpoint shape, authentication, per-account fixture events, sync tokens, tombstones, validated upsert/delete, cross-account rejection, exactly-once operation ledgers, offline token preservation, and timeout-after-write reconciliation. That contract is wired into the provider diagnostic boundary but is not yet the data source for the visible Calendar screen; the visible screen remains local fixture-only until sync conflict/recovery UX is designed.

## Reader geometry

Desktop wide layouts normally keep a resizable thread list beside the reader. A user-controlled focus-reader mode can hide that list when a conversation is open; the reader pane then uses the full post-chrome width and exposes a visible Show list control. The mode is part of the reader memo stamp and width calculation, so action layout, readable text measure, and control labels cannot go stale after toggling.

## Application state

`AppState` is the single product state owner. It contains:

- selected account, unified/per-account mode, label, thread, and multiselect set
- search query, unread filter, sort mode, continuous virtual-list state, and fixture scale
- thread-list width, sidebar collapse state, theme, density, high contrast, and text zoom
- composer mode, recipient chips, subject/body/caret/selection anchor, application-local clipboard, undo/redo stacks, IME preedit state, attachments, validation, editing-draft identity, and discard confirmation
- outgoing demo operations and pending-send identity
- bounded targeted undo records, attachment preview state, notice generation, and sync status

`Msg` values describe user intent. `on` reduces them into state transitions. Delayed commands implement deterministic local refresh, autosave, notice expiry, and queued demo-send completion.

## Mail domain

The domain model is provider-independent:

- `Account`
- `Label`
- `ThreadSummary`
- `Message`
- `Attachment`
- `OutgoingOperation`
- provider capability and sync-state types

Pure operations cover mailbox projections, search, custom labels, sorting, unread counts, recipient validation, duplicate detection, composer validation, bulk operations, targeted undo capture/restoration, width clamping, and fixture generation.

## Projections and large lists

Thread projection is deliberately fused into a single pass:

1. choose mailbox/custom-label projection
2. apply unified or selected-account scope
3. apply search, including body and attachment metadata through a precomputed matching-thread set
4. apply unread filtering
5. sort deterministically
6. flatten grouped date headers and thread rows into virtual entries
7. realize only the bounded upstream `ui.VList` window around the current scroll offset

This replaced an earlier quadratic nested scan and then replaced the temporary 100-row pagination facade. Logical data can still be processed in pages where necessary, but the user-visible thread list is continuous. Regression tests cover exact duplicate/missing-free coverage at 100/1k/10k/50k scales, bounded realized windows, continuous scroll offsets, stable thread-id scroll anchors across model updates and search filtering, and keyboard selection scroll-to-index behavior. Benchmarks are documented in [`performance.md`](performance.md).

Thread rows use bounded content-variable heights: long subjects and snippets may occupy two measured lines, with deliberate UTF-8-safe ellipsis beyond that bound. Heights are not arbitrary unbounded layout measurement; they are deterministic one-or-two-line rows scaled by density and text zoom. Date headers remain separate shorter rows.

## General search index

Search uses one incremental corpus index for scaled and realistic fixtures; there is no scaled numeric-subject shortcut. `CorpusSearchIndex` stores exact lowercase ASCII byte trigrams in `postings` and ASCII alphabetic token prefixes of length 3–12 in `token_postings`. Values are stable document slots rather than vector positions. `positions` maps a stable slot back to the current thread vector position, while `alive` prevents stale rows after deletion. The index deliberately does **not** duplicate every thread id in a persistent string-keyed slot map; rare mutations resolve a slot by scanning compact slot metadata and comparing authoritative source-vector ids.

Posting values are adaptive for both trigram and token-prefix keys. Short lists remain sorted `u32` sparse vectors. Lists that become dense enough for the corpus switch to `u64` bitmap words; insertion/removal then update one word instead of shifting a long sorted vector. The two representations expose one logical sorted-slot interface, representation-independent membership lookup, and duplicate insertion as a logical-set no-op. Dense broad-token bitmaps do not bypass exact semantics: when token/trigram cardinality equality proves that the candidate sets are identical, the hot unified-Newest projection iterates the equivalent trigram set directly; otherwise token-positive hits and oracle-verified trigram candidates are merged exactly.

The distinction between token prefixes and substring matching matters for correctness. A document whose token begins with a query necessarily satisfies the substring oracle, so token hits are positive-authoritative. They are not complete by themselves because a query can occur inside a token without being that token's prefix. Query evaluation therefore merges sorted token hits with the selected trigram candidate superset: token-only hits are accepted without extra string comparisons, trigram-only candidates still use the same oracle matcher as a full scan, and token hits are used alone only when exact logical cardinality equality proves that no interior-substring candidates remain. Account, folder/custom-label, unread, sorting, and visibility projection are applied after candidate generation, preserving exact full-scan semantics rather than creating a separate approximate result order.

Incremental updates remove postings for old searchable text and insert postings for new searchable text without rebuilding the corpus. Vector deletion removes the deleted document and shifts stable-slot positions exactly as the source vector shifts. Sparse removal can binary-search the list; dense removal clears one bitmap bit. Compose/send keeps the source vector append-stable; newest/oldest ordering is a projection concern rather than a reason to rewrite every stable slot. The rare MIME-import path that physically sorts the vector invalidates the lazy index and rebuilds it exactly on demand. Warm in-place mutation first tries an O(1) identity-position slot lookup, but only after comparing the authoritative source-vector id; deleted or reordered corpora fall back to the exact stable-slot scan. This is correct but intentionally not presented as free: mutation still diffs the old/new key sets and touches every changed posting list, so warm update/delete costs remain higher than warm cached queries.

Scaled fixture bodies that are generated on demand are not materialized merely to index them. A query that can match that virtual body text declines the index and uses the exact scan. This preserves semantics and memory bounds instead of claiming indexed speed for text that is not resident.

Differential tests compare indexed row identity and order against a forced oracle scan over distinct realistic 1k/50k/100k corpora containing duplicate subjects, Unicode, collision-heavy prefixes, arbitrary inner substrings, account filtering, update, delete, and compose-draft maintenance. Measurements are in [`performance.md`](performance.md).

## Scaled fixture memory model

Large deterministic fixtures intentionally separate the resident thread projection from full message bodies. The thread list needs every `ThreadSummary` for truthful filtering, sorting, grouping, search, mailbox counts, and continuous virtualization. It does **not** need a duplicate eager `Message` record for every row.

At 50k/100k scale the shell therefore:

1. keeps the deterministic thread index resident
2. generates a complete scaled `Message` only when that conversation is opened or locally mutated; realistic `real-thr-*` messages are instead derived from their resident heterogeneous thread projection, with only body/attachment representations added lazily
3. materializes only affected conversations before targeted undo capture
4. resolves generated attachment metadata directly from safe deterministic attachment identifiers
5. preserves scaled body/attachment search semantics through direct generated-message matching instead of constructing unrelated message fields for every scanned row; realistic lazy generated bodies are reader/mutation data and are not yet part of the unmaterialized large-corpus search oracle unless the conversation has been materialized

Large fixture construction is also allocation-aware. After the native window map request, construction of a 50k/100k corpus runs on the scoped task pool while native GPU/font initialization proceeds independently. The complete corpus is still installed before the first event-loop draw, so behavior is unchanged, but the transient construction allocation stream is separated from the main thread's later render/input allocation stream. Reader rendering likewise counts a generated singleton conversation without cloning it a second time; the materialized open message is reused, and a conversation vector is built only when there are multiple resident messages to expand.

First-frame rendering is also overdraw-aware. The shell does not paint a full-screen root background underneath the titlebar, sidebar, list, and reader panes because those panes already tile the supported client area. On Linux and Windows the normal titlebar/list/reader workspace intentionally uses the host renderer's opaque neutral clear color instead of repainting the same large rectangles with rounded-rectangle quads; high-contrast mode and macOS keep explicit pane fills because their backing behavior differs. The invisible duplicate fragment pass and the large flat-quad pass were both measurable on the software X11/Vulkan host. Transient startup toast overlays are likewise not spent in the critical first paint when startup state is already visible in the account/status chrome. This is not progressive blanking: the first submitted frame still contains the correct list, reader, sidebar, and command chrome. A prototype that deferred the reader to a second frame was measured and rejected because it did not meaningfully improve list-first wall time while delaying complete reader readiness.

Sidebar unread badges use the same projection principle. One fused corpus pass computes folder, account, and unified counts, then the shell caches that owned snapshot behind an explicit mail-data revision plus account-scope shape. Search typing, selection, focus, and ordinary repaints reuse the snapshot instead of multiplying a 100k/250k-thread scan by every visible badge row. Mutations that can change badge counts—thread mailboxes, unread state, custom labels, draft save/undo state, or fixture installation—advance the revision before the next frame; tests compare the fused/cache results with the independent exact scans.

This is a demo-corpus design, not a claim about production mail storage. A real provider cache will need transactional indexed storage, but the same principle applies: list projections should remain compact and bodies/attachments should be loaded intentionally.

## Composer

The composer uses tokenized recipients:

- comma/semicolon-completed recipients move into chips
- only the incomplete token remains in the editable field
- canonical recipient strings are reconstructed for validation, drafts, participants, and demo sends
- cross-field duplicate detection is validated before send

Drafts are local deterministic mail objects. Manual save and generation-guarded autosave update an existing draft rather than creating duplicates. A dirty close requires an explicit choice.

The custom editor supports committed Unicode text input, multiline Enter newlines, grapheme-aware Left/Right traversal, column-preserving Up/Down movement, Home/End line navigation, Backspace/Delete, anchored Shift-selection, Ctrl/Cmd+Enter demo-send routing, Ctrl/Cmd+A select-all, application-local copy/cut/paste, undo/redo, and native composition/preedit event routing when the host supplies it. It does **not** claim native system clipboard integration because upstream `SharedDocument` does not expose clipboard/document extraction primitives to application code in Blood 0.0.26. Live IME remains unproven in the Linux VNC validation environment and is documented as blocked.

## Attachments and remote content safety

Attachments are synthetic or imported-fixture objects. Preview content is generated/decoded locally. Export requires explicit two-step user confirmation and writes only to a deterministic local validation destination through the verified atomic file path; imported MIME attachment bytes are preserved exactly, while generated demo attachments use clearly labeled deterministic stand-in bytes. Remote images, external URLs, and real files are not fetched.

## Persistence

Implemented now:

- schema-versioned theme, density, high-contrast, text zoom, and thread-list width preferences
- schema-versioned synthetic draft lifecycle state for crash/restart recovery

State is stored in small local text files. `BLOODMAIL_CONFIG` and `BLOODMAIL_STATE` override paths for deterministic validation; otherwise the user home is used when available. Writes use Blood 0.0.26 `std.sys.Fs.write_atomic` and are verified after completion. A backup of the prior valid payload is retained, so corrupted/truncated or incompatible primary files fall back to backups. Mail indexes, outgoing queue state, and provider cache are not yet durable across process restarts.


## Offline MIME ingestion and fixture transport

`mime_ingest.blood` is a pure-Blood local parser for generated `.eml` fixtures. It enforces bounded input, headers, parts, depth, and rendered body size; decodes UTF-8 encoded words, base64, and quoted-printable; handles multipart alternative/nested parts with line-aware boundary delimiters; validates canonical base64 padding; measures attachment sizes after transfer decoding; normalizes attachment filenames; blocks unsupported previews; and converts HTML deterministically to plain text without links, scripts, forms, images, trackers, or remote fetching. Malformed base64/quoted-printable bodies are import-blocking errors.

`provider.blood` also contains fixture-only IMAP/SMTP-style synchronization transports. They are deterministic and local: cursor pagination, UIDVALIDITY/checkpoint validation, exact page-boundary coverage, message-id duplicate suppression, explicit sync-conflict classification, cancellation, offline retry backoff, reconnect without cursor loss, idempotent duplicate/out-of-order event application, SMTP completion-ledger replay protection, reversible archive/delete tombstones, and a bounded cache. They perform no network I/O and are not Gmail/IMAP implementations.

## Provider boundary

The only active provider is the deterministic mock provider. Gmail and IMAP capabilities are modeled so UI degradation can be designed without implying live support.

Real providers remain blocked until:

- upstream TLS/cryptography is audited or a reviewed external boundary exists
- platform credential storage exists
- OAuth/token handling is implemented and redaction-tested
- fixture-based provider contract tests exist

## Error model

Demo states cover Ready, Syncing, Offline, Failed, and AuthRequired. The UI presents provider diagnostics in Settings rather than everyday technical footers. No state claims real network success.

## Testing architecture

- deterministic model and reducer tests
- interaction-relevant tests for search, projections, virtualization, composer editing/IME events, MIME parsing, lifecycle recovery, validation, undo, idempotency, fixture sync, width clamping, themes, density, attachment preview, and notice expiry
- native Linux interaction matrices with window-only screenshots
- reproducible `blood bench` model/projection benchmarks

macOS and Windows validation are explicitly blocked until real machines are available.
