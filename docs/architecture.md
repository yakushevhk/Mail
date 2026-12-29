# Architecture

BloodMail is structured as a local-first desktop application. The UI never talks directly to Gmail or IMAP; it consumes normalized domain objects produced by providers and persisted locally.

## Layers

### Native UI

The UI layer renders the product surface with Blood's native `ui` package:

- application sidebar with accounts, system folders, and labels
- thread list with dense metadata and visible read/unread state
- reading pane with message header, body, actions, and attachments
- composer workspace
- command/search surface
- sync and offline status indicators

UI code should remain declarative and free of network logic. Interaction events are represented as application messages and reduced into explicit state transitions.

### Application state

Application state owns navigation and product behavior:

- selected account, folder, label, thread, and message
- composer visibility and draft identity
- synchronization progress and diagnostics
- search input and active filters
- UI density and theme preferences

State transitions must be deterministic and unit-testable where practical.

### Mail domain

The domain layer defines normalized types independent of provider wire formats:

- `Account`
- `Mailbox` / `Label`
- `ThreadSummary`
- `Message`
- `Attachment`
- `Draft`
- `Contact`
- `SyncCheckpoint`
- `MailCapabilities`

The domain layer also owns pure operations such as filtering, sorting, thread grouping, unread counts, search preparation, and attachment metadata validation.

### Provider boundary

A provider translates normalized operations into a remote service. Providers are capability-based: the application asks what a provider supports instead of hard-coding account-type behavior everywhere.

Initial provider implementations:

1. **Mock provider** — deterministic local data for development and tests.
2. **Gmail provider** — Gmail API synchronization, labels, history checkpoints, and send operations.
3. **IMAP/SMTP provider** — standards-based mail for non-Gmail accounts.

### Persistence

Persistence is local-first. Remote mail is a cache, not the primary interaction dependency.

Planned stores:

- account metadata and provider checkpoints
- message and thread metadata cache
- body and attachment cache
- local search index
- application preferences
- outgoing queue

Secrets are not stored in the general cache. Access tokens and passwords belong in platform credential storage where available.

## Data flow

```text
remote service
    │
    ▼
provider adapter ── normalized batch ──▶ local store
    │                                      │
    │                                      ▼
    └──────────── sync status ───── application state ──▶ UI
                                           ▲
                                           └──── user intent
```

Synchronization is deliberately batch-oriented. Providers return ordered changes and checkpoints; the store applies them transactionally. The UI reads derived state rather than mutable remote objects.

## Error handling

Provider errors are grouped by user actionability:

- authentication expired or revoked
- network unavailable
- provider rate limit
- remote data malformed
- local persistence failure
- operation unsupported

The UI should communicate the next useful action, not expose raw protocol errors as the primary copy.

## Testing strategy

- Domain behavior: deterministic unit tests.
- Provider behavior: contract tests against recorded fixtures and mock services.
- State behavior: reducer-style transition tests.
- UI behavior: headless `ui` shell tests where supported.
- End-to-end smoke: application startup and deterministic mock mailbox rendering.

## Non-goals for the first iterations

- encrypted mail enforcement without audited cryptography
- browser-extension integration
- calendar/contact synchronization
- multi-user collaboration features
- background system daemon architecture
