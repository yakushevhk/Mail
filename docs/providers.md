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
- scaled 10/100/1k/10k-thread fixtures with deterministic unread, starred, archive, sent, attachment, and custom-label distributions

Mock data exercises realistic edge cases: long subjects, multilingual bodies, nested replies, attachments, unread states, sync failures, custom labels, and multiple accounts. It is not anonymized personal mail; it is synthetic by construction.

## Authentication boundary

Authentication is provider-specific. The rest of the application receives only an authenticated provider session or a typed authentication error. Token refresh, expiration, revocation, and reauthorization belong inside the provider implementation and its credential backend.
