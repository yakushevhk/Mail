# Roadmap

This roadmap is a truthful product plan, not a release promise. The canonical current-state handoff is [`project-status.md`](project-status.md).

## Milestone 0 — public project foundation

- [x] Repository documentation and license
- [x] Blood package structure
- [x] Deterministic domain model
- [x] Mock provider and synthetic fixtures
- [x] Native application shell
- [x] Public security boundary that blocks real account access

## Milestone 1 — credible desktop shell

- [x] Polished three-pane layout with responsive 320–1920 px native validation
- [x] Compact single-pane phone-width navigation
- [x] Keyboard navigation and composer focus management
- [x] Thread selection and reading state
- [x] Composer interaction model, recipient chips, validation, drafts, autosave, and recovery
- [x] Theme, density, high-contrast, zoom, and split-width preferences
- [x] Multi-select, bulk actions, undo, sorting, unread filtering, labels, folders, and search states
- [x] Real native screenshot evidence across widths/themes
- [ ] Fresh exact-head physical matrix after every material UI slice
- [ ] External screen-reader/AT-SPI validation on a suitable host

## Milestone 2 — local-first mail and calendar core

- [x] Crash-recoverable local drafts
- [x] Schema-versioned preference/state migration and corrupt-file backup recovery
- [x] Continuous virtualized scrolling at deterministic 100/1k/10k/50k/100k/250k fixture scales
- [x] Local search over thread metadata, bodies, and attachment metadata
- [x] Label/folder abstractions and account filtering
- [x] Bounded offline MIME `.eml` fixture ingestion, deterministic sanitization, and exact attachment export
- [x] Bounded targeted undo for local mailbox actions
- [x] Deterministic local Calendar fixture surface with Day/Week/Month modes
- [ ] Durable metadata cache
- [ ] Durable outgoing queue
- [ ] Broader mailbox/cache migration framework
- [ ] Native system clipboard integration
- [x] Loopback DAV calendar-shaped synchronization contract
- [ ] Loopback contacts-shaped synchronization contract
- [ ] Calendar editing, recurrence, invitations, reminders, and conflict recovery model
- [ ] Contact autocomplete model

## Milestone 3 — transport readiness

- [x] Strict `.invalid` endpoint parsing and fail-closed hostname validation
- [x] Local IMAP/SMTP/Gmail-shaped loopback state machines
- [x] UIDVALIDITY/history checkpoint model
- [x] Pagination, incremental fetch, duplicate suppression, and conflict classification
- [x] Retry/backoff, reconnect, cancellation, cursor preservation, and restart recovery tests
- [x] Exactly-once operation ledgers and uncertain-delivery reconciliation
- [x] Fake credential custody/redaction boundary
- [ ] Additional loopback MIME/sync/reconnect/idempotency matrix
- [ ] Loopback OAuth-shaped authorization boundary without token material
- [ ] Independent TLS/cryptography audit
- [ ] Audited OS credential-vault integration design
- [ ] Encrypted local cache using reviewed primitives only
- [ ] Explicit owner-approved live-account validation plan, only after the audits above

Production Gmail/IMAP/SMTP/OAuth remains disabled until this milestone is complete.

## Milestone 4 — performance and reliability evidence

- [x] Renderer-floor control measurement
- [x] Exact paired realistic 100k/250k input-to-visible measurements within the ≤60 ms p95 goal for the current documented head
- [x] Broad-search and warm-incremental benchmark gates
- [x] Prior 60-minute active+idle memory/RSS soak
- [ ] Fresh 60-minute active+idle soak on the exact final release-candidate binary
- [ ] Cold/warm start matrix on the exact final release-candidate binary
- [ ] Active-memory drift investigation and byte-flat or explained-growth verdict
- [ ] Exact compositor/frame-present measurement if platform support becomes available

## Milestone 5 — packaging and release readiness

- [x] Installation/build-from-source documentation
- [x] Troubleshooting documentation
- [x] Release checklist
- [x] Changelog
- [x] Portable unsigned Linux archive script
- [x] Disposable extraction/user-local install checksum validation
- [ ] Reproducible package evidence committed for final candidate
- [ ] Signed artifacts only after security/platform gates pass
- [ ] Platform installers/notarization/update channel only after real platform validation

## Milestone 6 — cross-platform validation

- [x] Linux x86_64 validation
- [ ] macOS arm64 runtime validation on real hardware
- [ ] Windows x86_64 runtime validation on real hardware
- [ ] OS theme query integration
- [ ] Live IME validation
- [ ] Native notifications
- [ ] Platform accessibility validation

## Later exploration

- Gmail development preview after OAuth/TLS/credential audits
- Standards-based IMAP account discovery/manual configuration
- SMTP sending after transport audit
- Folder mapping and subscription controls
- Mixed-account unified inbox backed by real provider isolation
- Conversation muting and snooze semantics
- Rules and filters
- Local full-text search ranking improvements
- End-to-end encrypted mail only after upstream cryptography is independently audited
