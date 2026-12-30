# Roadmap

## Milestone 0 — public project foundation

- [x] repository documentation
- [x] Blood package structure
- [x] deterministic domain model
- [x] mock provider
- [x] native application shell

## Milestone 1 — credible desktop shell

- [x] polished three-pane layout with responsive 1280/768/320-width native validation
- [x] keyboard navigation and composer focus management
- [x] thread selection and reading state
- [x] composer interaction model
- [x] local preferences for theme, density, and split width
- [x] deterministic application interaction coverage

## Milestone 2 — local-first mail core

- [ ] durable metadata cache
- [x] crash-recoverable local drafts
- [ ] durable outgoing queue
- [x] continuous virtualized scrolling at 100/1k/10k/50k/100k fixture scales
- [ ] native system clipboard integration (application-local copy/cut/paste exists; upstream application clipboard extraction is unavailable)
- [x] outgoing queue model
- [x] local search over thread metadata and message bodies
- [x] label/folder abstractions
- [x] account capability matrix
- [x] schema-versioned v1/v2→v3 preference/state migration and corrupt-file backup recovery
- [x] bounded offline MIME `.eml` fixture ingestion, deterministic sanitization, and exact attachment export
- [x] deterministic local IMAP/SMTP-style transport contract with UIDVALIDITY/checkpoint handling, pagination, duplicate message-id suppression, conflict classification, retry, reconnect, and idempotency
- [x] isolated `.invalid` loopback IMAP/SMTP/Gmail-HTTP-shaped state machines with timeout/crash/restart, cancellation, reversible flags, draft generations, exactly-once ledgers, and uncertain-delivery reconciliation
- [x] bounded targeted undo for local mailbox actions
- [ ] broader mailbox/cache migration framework

## Milestone 3 — Gmail development preview

- [ ] OAuth device or browser-loop authorization
- [ ] Gmail label/thread/message synchronization
- [x] local send, archive, star, and read/unread interaction model
- [x] incremental history checkpoint model
- [x] transparent provider diagnostic foundation

## Milestone 4 — cross-platform validation

- [ ] macOS arm64 validation
- [ ] Windows x86_64 validation
- [x] Linux x86_64 validation
- [ ] packaging and installation documentation
- [ ] accessibility audit (high contrast, density, text zoom, and keyboard navigation exist; platform screen-reader validation remains open)

## Milestone 5 — standards-based accounts

- IMAP account discovery and manual configuration
- SMTP sending
- folder mapping and subscription controls
- mixed-account unified inbox

## Later exploration

- conversation muting and snooze semantics
- calendar invitation extraction
- rules and filters
- local full-text search ranking improvements
- end-to-end encrypted mail once upstream cryptography is audited
