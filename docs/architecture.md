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
- memoized thread-row regions keyed by state-covering stamps
- modal overlays with input blocking and explicit Escape behavior
- compact-width navigation that switches between list and reader instead of squeezing three panes
- a custom committed-text multiline composer editor because upstream `SharedDocument` does not expose enough document state for send validation and body extraction

## Application state

`AppState` is the single product state owner. It contains:

- selected account, unified/per-account mode, label, thread, and multiselect set
- search query, unread filter, sort mode, pagination, and fixture scale
- thread-list width, sidebar collapse state, theme, and density
- composer mode, recipient chips, subject/body/caret, attachments, validation, editing-draft identity, and discard confirmation
- outgoing demo operations and pending-send identity
- bulk undo snapshots, attachment preview state, notice generation, and sync status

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

Pure operations cover mailbox projections, search, custom labels, sorting, unread counts, recipient validation, duplicate detection, composer validation, bulk operations, undo snapshots, width clamping, and fixture generation.

## Projections and large lists

Thread projection is deliberately fused into a single pass:

1. choose mailbox/custom-label projection
2. apply unified or selected-account scope
3. apply search, including body and attachment metadata through a precomputed matching-thread set
4. apply unread filtering
5. sort deterministically
6. render at most one 100-row page

This replaced an earlier quadratic nested scan. Benchmarks are documented in [`performance.md`](performance.md).

Pagination is not full virtualization. It bounds rendered row count and keeps the implementation honest, but does not yet provide continuous virtual scrolling over 10k rows.

## Composer

The composer uses tokenized recipients:

- comma/semicolon-completed recipients move into chips
- only the incomplete token remains in the editable field
- canonical recipient strings are reconstructed for validation, drafts, participants, and demo sends
- cross-field duplicate detection is validated before send

Drafts are local deterministic mail objects. Manual save and generation-guarded autosave update an existing draft rather than creating duplicates. A dirty close requires an explicit choice.

The custom editor currently supports committed Unicode text input, Enter newlines, arrows, Home/End line navigation, Backspace, and Delete. It does **not** yet implement full text selection, copy/cut/select-all, or upstream clipboard integration.

## Attachments and remote content safety

Attachments are synthetic metadata-only fixtures. Preview content is generated locally. Download requires two explicit user confirmations and still writes nothing. Remote images, external URLs, and real files are not fetched.

## Persistence

Implemented now:

- theme
- density
- thread-list width

Preferences are stored in a small local text file. `BLOODMAIL_CONFIG` overrides the path for deterministic validation; otherwise the user home is used when available. Mail, drafts, outgoing queue state, and indexes are not yet durable across process restarts.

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
- interaction-relevant tests for search, projections, composer, validation, undo, idempotency, fixtures, width clamping, themes, density, attachment preview, and notice expiry
- native Linux interaction matrices with window-only screenshots
- reproducible `blood bench` model/projection benchmarks

macOS and Windows validation are explicitly blocked until real machines are available.
