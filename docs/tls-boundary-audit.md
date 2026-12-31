# TLS and cryptography boundary audit

**Status:** read-only audit for Blood `0.0.26` (`#9278c48e`, store vintage `#33f2e756`) and this repository's synthetic transport boundary. Real Gmail, IMAP, SMTP, OAuth, public endpoints, personal credentials, and account data remain disabled.

## Scope reviewed

This audit distinguishes four layers that are often incorrectly collapsed into “use TLS”:

1. cryptographic primitives exposed by the Blood standard library;
2. operating-system/network primitives exposed by Blood;
3. first-party TLS/HTTPS packages advertised by the offline Blood package catalog;
4. application-level credential, cache, replay, malformed-protocol, and remote-content boundaries in BloodMail.

The audit used `blood map --sig std`, `blood pkg search --json`, `blood guide packages`, and the application source in this repository. It did not fetch or install new packages, open network connections, inspect private upstream implementation internals, or enable any real transport.

## Observed primitive boundary

Blood 0.0.26 exposes a substantial low-level `std.crypto` surface, including SHA-2/HMAC/HKDF, ChaCha20-Poly1305, AES-GCM, X25519, Ed25519, constant-time helpers, key wiping, randomness-backed key generation, and Argon2. Blood also exposes low-level networking and platform root-certificate services, including socket address types, UDP/socket primitives, Linux io-uring-oriented socket operations, kernel TLS record helpers for already negotiated key material, and `std.sys.TlsRoots` root-source layers.

These are primitives, not by themselves a complete safe mail transport.

## First-party package catalog finding

The offline first-party catalog in this toolchain is more specific than an earlier source-only audit suggested. `blood pkg search tls --json` reports:

| package | catalog summary | capabilities | FFI | catalog maturity field |
| --- | --- | --- | --- | --- |
| `tls` | TLS 1.3 and certificate checks; only `tls.io` uses sockets | `Fs` | none | not marked `early` |
| `tls.io` | TLS 1.3 and certificate checks; only `tls.io` uses sockets | `Fs`, `Net` | none | not marked `early` |
| `http.tls` | HTTPS for `http` clients | `Clock`, `Fs`, `Net`, `Process`, `Random`, `Scheduler` | none | not marked `early` |
| `tls.openssl` | Linux OpenSSL 3 `tls.Tls` | `Fs`, `Random` | package-owned FFI | **early** |

`blood pkg search crypto --json` separately reports `crypto` and `crypto.openssl` as **early**. `blood guide packages` retains the upstream warning that Blood cryptography and TLS are early pre-alpha and unaudited. The catalog maturity fields therefore do **not** constitute production assurance.

The exact `tls`/`tls.io` package source, public signatures, certificate-validation semantics, hostname-verification rules, and test corpus are not fully cached in this offline workspace. The milestone constraints prohibited dependency installation or external retrieval, so this audit does not claim either compatibility or incompatibility with those packages.

## Missing or unproven production layer

The presence of documented `tls`, `tls.io`, `http.tls`, root certificates, OpenSSL adapters, or kTLS helpers does **not** prove the production properties BloodMail requires:

- TLS 1.3 handshake correctness across the intended platforms;
- certificate chain building and validation against platform roots;
- exact hostname verification, including SAN, wildcard, expiry, key usage, EKU, and name-constraint behavior;
- an explicit revocation/OCSP/CRL policy or a documented conscious decision not to enforce one;
- safe close_notify/truncation behavior;
- typed, non-oracle-leaking protocol errors;
- read/write deadlines and cancellation integrated with the UI lifecycle;
- correct integration of negotiated keys with optional kTLS offload;
- cross-platform behavior on macOS, Windows, and Linux root stores;
- OAuth browser/native-app flow safety;
- secure platform storage of refresh tokens.

Consequently BloodMail must not compose production TLS by hand from primitives, disable verification, shell out to another runtime, or treat the unaudited upstream package warning as a mere formality.

## Application boundary verification

The application currently keeps transport deterministic and local:

- all fake endpoint hostnames use `.invalid` loopback identifiers;
- fake IMAP, SMTP, and Gmail-HTTP-shaped behavior is implemented as in-memory state machines;
- no socket, public endpoint, real certificate, account credential, OAuth token, external HTML asset, or external transfer is used;
- the synthetic credential boundary stores only explicitly fake fixture token material in memory, exposes redacted metadata, and never represents real credentials;
- uncertain delivery after a timeout following fixture write is distinct from retryable pre-write failure and exactly-once accepted state;
- durable fixture sync uses checkpoints, UIDVALIDITY/history generation, operation/message-id ledgers, conflict accounting, cancellation, deadlines, backoff, and deterministic replay/reorder tests;
- loopback IMAP/SMTP/HTTP-shaped responses pass through deterministic framing parsers that reject malformed or control-character data;
- HTML is not rendered as HTML and remote content cannot load;
- attachment export is explicit, bounded, path-validated, and atomically verified within the API available in Blood 0.0.26.

## Minimum production-enablement conditions

Before any real Gmail/IMAP/SMTP/OAuth path can be enabled, all items in the [security production-enablement checklist](security.md#production-enablement-checklist-for-real-mail-transport) must be satisfied. The exact upstream evidence request is recorded in [transport readiness requirements](transport-readiness-dec31.md).

## Current verdict

**Blocked for production transport.** The blocker is no longer correctly described as “no documented TLS package exists”: Blood 0.0.26's offline catalog does document `tls`, `tls.io`, and `http.tls` packages. The precise blocker is insufficient verified assurance: upstream documentation still warns that TLS/cryptography are pre-alpha and unaudited, the relevant package source/signatures/test vectors are not available in the offline workspace, cross-platform certificate/hostname validation semantics are unproven, and the OpenSSL adapter is explicitly early and Linux-specific. Until the exact upstream API/test-vector/CI evidence in the readiness document exists and is reviewed, the isolated loopback fixtures in this repository are the only permitted transport implementation.
