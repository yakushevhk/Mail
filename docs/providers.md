# Provider integration strategy

BloodMail treats mail providers as adapters behind a normalized boundary. This avoids baking Gmail-specific assumptions into the product while still allowing Gmail-specific excellence.

## Capability model

Not every provider supports the same behavior. Capabilities are explicit and may include:

- labels versus folders
- server-side threading
- server-side search
- push or history-based incremental sync
- archive, snooze, mute, spam, and trash semantics
- message mutation and batch operations
- attachments and inline assets
- draft synchronization
- send later / undo send

The UI degrades according to capabilities instead of hiding broken actions after they fail.

## Gmail provider

Gmail is the first-class provider target.

Planned synchronization path:

1. OAuth authorization with the minimum viable scopes.
2. Initial metadata sync for labels and threads.
3. Lazy body sync prioritized by visible viewport and user intent.
4. History-ID checkpointing for incremental changes.
5. Local index updates in transaction with metadata changes.
6. Send through the authenticated Gmail identity.

Gmail-specific objects are mapped into normalized domain objects at the boundary. API response types must not leak into UI state.

## IMAP/SMTP provider

The standards-based provider is planned after the provider boundary and local store are stable.

Design constraints:

- IMAP folder semantics differ from Gmail labels.
- UID validity and server capabilities must be tracked per account.
- SMTP send failures need a durable outgoing queue.
- MOVE support is optional across servers.
- search quality varies significantly and should not block local search.

## Mock provider

The mock provider is a first-class implementation, not a test hack. It enables:

- deterministic demos
- UI iteration without credentials
- offline development
- reproducible regression tests
- provider contract validation
- scaled 10/100/1k/10k/50k/100k-thread fixtures with deterministic unread, starred, archive, sent, attachment, multi-account, and custom-label distributions

Mock data exercises realistic edge cases: long subjects, multilingual bodies, nested replies, attachments, unread states, sync failures, custom labels, and multiple accounts. It is not anonymized personal mail; it is synthetic by construction.


## Deterministic fixture transport

The current offline implementation includes local IMAP/SMTP-style transport contracts in `provider.blood`. They are not network implementations and do not represent real server compatibility. Their purpose is to make failure semantics explicit before any audited network provider exists:

- IMAP-style cursor pagination with deterministic event pages and exact cursor coverage across page boundaries
- UIDVALIDITY checkpoint validation for initial sync, incremental resume, account mismatch, and generation-change resync
- message-id ledger suppression for replayed pages after reconnect
- offline backoff without cursor advancement
- cancellation without fabricating progress
- reconnect after a dropped fixture connection while preserving the cursor
- idempotent duplicate and out-of-order event application
- explicit conflict classification for equal-sequence divergent mutations; these require resync rather than silent merging
- reversible archive/delete tombstones
- SMTP-style completion ledger replay protection
- transient retry scheduling and duplicate-submit suppression
- explicit uncertain delivery after a timeout following fixture write, reconciled by operation id rather than blindly creating a second accepted operation
- account-scoped outgoing reconciliation: a delayed completion cannot submit through whichever account is currently active; it remains queued until the owning account is active again
- deterministic flag mutations for read/unread/star/unstar with equal-sequence conflict accounting
- `.invalid` loopback endpoint identifiers for fake IMAP, SMTP, Gmail-HTTP-shaped, and CalDAV-shaped contracts; these names are documentation-only protocol identifiers and are never opened
- ordered connect/authenticate/select/fetch state validation for the loopback IMAP contract
- Gmail-HTTP-shaped list/history/send/draft state transitions, including history-checkpoint resync errors, monotonic draft generations, timeout backoff, crash/restart cursor preservation, and exactly-once-at-the-loopback-ledger reconciliation
- CalDAV-shaped deterministic event synchronization with per-account fixture isolation, authentication requirement, sync tokens, tombstones, validated event shape, cross-account rejection, exactly-once upsert/delete operation ledgers, offline token preservation, and timeout-after-write reconciliation
- synthetic OAuth/token-placeholder transitions without token material: configure, interactive-required, refreshable, authenticated, expired-to-refreshable, revoked, and invalid-transition rejection
- draft resumption reconciliation that distinguishes resume-local, upload-local, keep-remote, and conflict-requires-review outcomes

The application wires UIDVALIDITY validation, cache invalidation, cursor checkpoints, and message-id duplicate suppression into the visible demo refresh path; SMTP ledger behavior is wired into local demo-send completion. Application-level tests cover checkpoint advancement and generation-change resync in addition to pure transport contract tests. Offline, authentication-required, cancellation, and failure states therefore remain truthful instead of ending in automatic success. Real network access remains disabled until upstream TLS/cryptography are audited and a separate provider implementation is approved.

## Authentication boundary

Authentication is provider-specific. The rest of the application receives only an authenticated provider session or a typed authentication error. Token refresh, expiration, revocation, and reauthorization belong inside the provider implementation and its credential backend.


## Secure network adapter extensibility design

The future real network provider is intentionally designed as a replaceable adapter, not as a TLS workaround inside the application shell. The current fixture transports already exercise the same contract shape: bounded request/response objects, typed errors, cancellation, reconnect, checkpoint validation, idempotency ledgers, and explicit conflict reporting. A real adapter must satisfy those semantics before it can replace the fixture implementation.

Planned layering, in strict dependency order:

1. **UI and workflow state** consume normalized mail operations only. They never see sockets, TLS state, bearer tokens, raw protocol literals, OAuth URLs, or provider-specific error strings.
2. **Provider adapters** translate normalized operations into Gmail API or IMAP/SMTP semantics. They own pagination, checkpoint validation, UIDVALIDITY/history handling, conflict classification, retry policy, cancellation, replay suppression, and account isolation.
3. **Credential custody** is a separate platform backend. Adapters receive a short-lived authenticated context or typed authentication failure, never a portable secret object or shell command that could leak credentials.
4. **Transport security** is a separately reviewed boundary. Certificate validation, TLS version/cipher policy, hostname verification, revocation behavior where supported, and error redaction are transport-layer responsibilities.
5. **Local persistence** commits provider events transactionally with checkpoint/ledger state. A process crash must not let a message event be acknowledged without being recoverable locally.

Non-negotiable admission checks for enabling any real network implementation:

- upstream Blood TLS/cryptography audit status has changed, or a separately reviewed transport implementation is approved in writing
- no shelling out to another binary or language runtime to bypass Blood's TLS boundary
- certificate and hostname validation cannot be disabled by ordinary configuration
- credentials use the target platform credential backend rather than repository files, preferences, environment variables, source constants, diagnostics, or screenshots
- replayed, reordered, duplicated, interrupted, cancelled, and generation-invalidated sync scenarios pass deterministic fixture contract tests before live provider tests
- outgoing send uses the same exactly-once-at-the-application-boundary ledger semantics as the deterministic SMTP fixture, while preserving explicit uncertain-delivery state whenever a timeout after write means the provider outcome is not known
- a local-only opt-in build mode remains available, so validation and demos never require a real account

Until those checks are satisfied, endpoint and scope constants are design documentation only. They are not evidence of a working or safe Gmail/IMAP integration, and the application must keep the fixture-only boundary closed.
