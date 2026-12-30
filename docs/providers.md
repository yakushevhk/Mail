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

The application wires UIDVALIDITY validation, cache invalidation, cursor checkpoints, and message-id duplicate suppression into the visible demo refresh path; SMTP ledger behavior is wired into local demo-send completion. Application-level tests cover checkpoint advancement and generation-change resync in addition to pure transport contract tests. Offline, authentication-required, cancellation, and failure states therefore remain truthful instead of ending in automatic success. Real network access remains disabled until upstream TLS/cryptography are audited and a separate provider implementation is approved.

## Authentication boundary

Authentication is provider-specific. The rest of the application receives only an authenticated provider session or a typed authentication error. Token refresh, expiration, revocation, and reauthorization belong inside the provider implementation and its credential backend.
