# TLS and cryptography boundary audit

**Status:** read-only audit for Blood `0.0.26` and this repository's synthetic transport boundary. Real Gmail, IMAP, SMTP, OAuth, public endpoints, personal credentials, and account data remain disabled.

## Scope reviewed

This audit distinguishes four layers that are often incorrectly collapsed into “use TLS”:

1. cryptographic primitives exposed by the Blood standard library;
2. operating-system/network primitives exposed by Blood;
3. the missing protocol layer needed for certificate verification and TLS sessions;
4. application-level credential, cache, replay, and remote-content boundaries in BloodMail.

The audit used the public signatures reported by `blood map --sig std` in the installed Blood 0.0.26 toolchain and the application source in this repository. It did not enable network access and did not inspect private implementation internals beyond public API evidence.

## Observed primitive boundary

Blood 0.0.26 exposes a substantial low-level `std.crypto` surface, including:

- SHA-2 and HMAC functions;
- HKDF over SHA-256/SHA-384/SHA-512;
- ChaCha20-Poly1305 and AES-GCM authenticated encryption;
- X25519 key agreement and Ed25519 signatures;
- constant-time comparison/selection helpers;
- key wiping traits and randomness-backed key generation;
- password-hashing primitives such as Argon2.

Blood also exposes low-level networking and platform root-certificate services:

- UDP binding/dialing and socket address parsing through `std.sys.Net`/`SocketAddr`;
- Linux io-uring-oriented socket operations;
- kernel TLS record helpers (`std.os.ktls_*`) for already negotiated key material;
- platform TLS root loading through `std.sys.TlsRoots` with `Live`, `Empty`, and deterministic `Test` layers.

These are primitives, not a complete safe mail transport.

## Missing or unproven production layer

No public high-level TLS client/session API, complete TLS handshake implementation, certificate-chain validator, hostname verifier, revocation/OCSP policy API, or HTTP client API was found in the public Blood 0.0.26 signatures reviewed here. In particular, the presence of root certificates and kTLS helpers does **not** prove:

- TLS 1.2/1.3 handshake correctness;
- certificate chain building and validation;
- hostname verification;
- certificate expiry, key usage, EKU, SAN, or name-constraint handling;
- revocation policy;
- safe renegotiation/close_notify behavior;
- timing/error oracle resistance in protocol state transitions;
- correct integration of negotiated keys with kTLS;
- OAuth browser/native-app flow safety;
- secure storage of refresh tokens.

Consequently BloodMail must not “compose” production TLS by hand from primitives as an unaudited workaround. Doing so would be exactly the unsafe crypto bypass this project prohibits.

## Application boundary verification

The application currently keeps transport deterministic and local:

- all fake endpoint hostnames use `.invalid` loopback identifiers;
- fake IMAP, SMTP, and Gmail-HTTP-shaped behavior is implemented as in-memory state machines;
- no socket, public endpoint, real certificate, account credential, OAuth token, external HTML asset, or external transfer is used;
- the synthetic auth model stores only credential references and token-placeholder metadata, never token material;
- uncertain delivery after a timeout following fixture write is distinct from retryable pre-write failure and exactly-once accepted state;
- durable fixture sync uses checkpoints, UIDVALIDITY/history generation, operation/message-id ledgers, conflict accounting, and deterministic replay/reorder tests;
- HTML is not rendered as HTML and remote content cannot load;
- attachment export is explicit, bounded, path-validated, and atomically verified within the API available in Blood 0.0.26.

## Minimum production-enablement conditions

Before any real Gmail/IMAP/SMTP/OAuth path can be enabled, all items in the [security production-enablement checklist](security.md#production-enablement-checklist-for-real-mail-transport) must be satisfied. The most important upstream minimum is a reviewed TLS client boundary that demonstrably handles certificate validation and hostname verification without cleartext fallback or disabled verification. The application also needs a platform credential-store adapter, transactionally consistent durable ledgers, remote-content policy review, and account-isolation proof.

## Current verdict

**Blocked for production transport.** This is not a missing configuration or absent credentials; it is a protocol/API assurance boundary. The correct next upstream step is a minimal, independently reviewable TLS client API with deterministic certificate-validation tests and explicit platform root integration. Until then, the isolated loopback fixtures in this repository are the only permitted transport implementation.
