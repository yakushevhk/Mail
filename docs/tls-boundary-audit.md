# TLS and cryptography boundary audit

**Status:** read-only audit for Blood `0.0.26` (`#9278c48e`, store vintage `#33f2e756`) and this repository's synthetic transport boundary. Real Gmail, IMAP, SMTP, OAuth, public mail endpoints, personal credentials, and account data remain disabled.

## Scope reviewed

This audit distinguishes four layers that are often incorrectly collapsed into “use TLS”:

1. cryptographic primitives exposed by the Blood standard library;
2. operating-system/network primitives exposed by Blood;
3. first-party TLS/HTTPS packages advertised by the offline Blood package catalog;
4. application-level credential, cache, replay, malformed-protocol, and remote-content boundaries in BloodMail.

The audit used `blood map --sig std`, `blood pkg search --json`, `blood pkg add ... --dry-run`, `blood show`, `blood guide packages`, the cached first-party package source/documentation resolved by the toolchain, and the application source in this repository. No dependency was added to BloodMail, no mail network endpoint was opened, and no real transport was enabled.

## Observed primitive boundary

Blood 0.0.26 exposes a substantial low-level `std.crypto` surface, including SHA-2/HMAC/HKDF, ChaCha20-Poly1305, AES-GCM, X25519, Ed25519, constant-time helpers, key wiping, randomness-backed key generation, and Argon2. Blood also exposes low-level networking and platform root-certificate services, including socket address types, UDP/socket primitives, Linux io-uring-oriented socket operations, kernel TLS record helpers for already negotiated key material, and `std.sys.TlsRoots` root-source layers.

The exact trust-root service boundary visible through `blood show` is small:

```blood
pub shareable service std.sys.TlsRoots {
    fn system_roots() -> std.sys.RootSource fails { std.sys.IoError };
}

pub enum std.sys.RootSource {
    Pem { bytes: std.bytes.Bytes }
    Der { certs: Vec<Vec<u8>>, ca_only: bool = false, denied: Vec<Vec<u8>> = [] }
}
```

The enum documentation says POSIX roots may be PEM bytes, Windows CryptoAPI and macOS Keychain roots may be canonical DER plus explicit denied certificates, and `denied` entries must be refused anywhere in a path. This is useful platform evidence, but it is only root retrieval. It does not itself prove chain construction, hostname verification, TLS handshake policy, deadlines, cancellation, revocation policy, close/truncation behavior, or cross-platform behavior.

These are primitives, not by themselves a complete safe mail transport.

## First-party TLS package evidence

The offline first-party catalog reports:

| package | catalog summary | capabilities | FFI | catalog maturity field |
| --- | --- | --- | --- | --- |
| `tls` | TLS 1.3 and certificate checks; only `tls.io` uses sockets | `Fs` | none | not marked `early` |
| `tls.io` | TLS 1.3 and certificate checks; only `tls.io` uses sockets | `Fs`, `Net` | none | not marked `early` |
| `http.tls` | HTTPS for `http` clients | `Clock`, `Fs`, `Net`, `Process`, `Random`, `Scheduler` | none | not marked `early` |
| `tls.openssl` | Linux OpenSSL 3 `tls.Tls` | `Fs`, `Random` | package-owned FFI | **early** |

The catalog maturity fields are not production assurance. The cached package sources themselves are explicit:

> **Blood TLS is early pre-alpha and unaudited. Do not use it in production.**

### What the cached `tls` package provides

The cached pure-Blood `tls` package is a sans-I/O TLS 1.3 and X.509 implementation. Its documentation states that it:

- implements TLS 1.3 only, with the three RFC 8446 cipher suites, X25519/P-256, at most one HelloRetryRequest, ALPN, and KeyUpdate;
- performs X.509 path validation with platform trust roots, expiration time, and SAN DNS/IP identity checks;
- does not use common names to establish host identity;
- requires the caller to supply fresh OS-CSPRNG seed bytes and an accurate validation timestamp for each handshake;
- treats EOF before authenticated `close_notify` as truncation and wipes/retires session state after failure;
- exposes trust-store construction from PEM or `std.sys.RootSource`, including explicit denied certificate fingerprints;
- has a substantial local test corpus (508 test declarations in this cached snapshot), including certificate, handshake, record, constant-time, and protocol tests.

Its explicit non-goals include TLS 1.2 and earlier, resumption, 0-RTT, client-certificate authentication, OCSP/CRL revocation checking, post-quantum key exchange, and CN-only hostname fallback. Its audit-onboarding document also limits current dynamic constant-time evidence: BINSEC/ctgrind coverage is Linux x86-64 oriented and does not model all microarchitectural leakage; unoptimized/dev backends are explicitly out of scope for production cryptography.

### What the cached `tls.io` package provides

The cached `tls.io` package connects the sans-I/O engine to non-blocking sockets. Its public surface includes:

- `Handshake.client` / `Handshake.server` with millisecond deadlines;
- manual handshake advancement for event loops that own their own deadline/cancellation policy;
- `Handshake.close` for abandoning a waiting handshake;
- non-blocking `Stream.read`, `Stream.write`, backpressure state, buffered-record processing, and flush state;
- `Stream.shutdown_write`, `Closing.finish`, and `Stream.close` for clean or abortive close;
- explicit close_notify, trailing-byte, truncation, socket-error, and failed-write semantics.

Its loopback tests (40 test declarations in this cached snapshot) include slowloris timeout, partial writes, malformed records, truncation before close_notify, backpressure, failed writes, and close behavior. This means the API shape for deadlines and cancellation is no longer unknown. It still does not make the implementation production-admissible while upstream declares it pre-alpha and unaudited.

## Missing or unproven production layer

The presence of documented and locally inspectable `tls`/`tls.io` source does **not** prove the production properties BloodMail requires:

- independent security audit of the TLS 1.3 and X.509 implementation;
- confidence that the exact immutable package revision tested is the one a downstream lockfile resolves;
- revocation policy: OCSP/CRL is explicitly absent, so BloodMail needs a documented risk decision or additional platform-backed mechanism;
- cross-platform validation of platform root loading and denied-certificate behavior on macOS and Windows, not only Linux;
- cross-platform constant-time/hardware-dispatch evidence, especially arm64 macOS and Windows;
- proof that hostname edge cases needed by mail providers (wildcard depth, IDNA/punycode normalization, multi-SAN, IP SANs, name constraints) are covered by hermetic negative/positive vectors in the exact revision;
- integration proof that UI cancellation always closes or abandons the correct linear connection state without replaying bytes or leaking account data;
- OAuth browser/native-app flow safety;
- secure platform storage of refresh tokens.

Consequently BloodMail must not compose production TLS by hand from primitives, disable verification, shell out to another runtime, use the pre-alpha package for real accounts as if the upstream warning were a formality, or treat the Linux-specific early OpenSSL adapter as a cross-platform answer.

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

**Blocked for production transport.** The blocker is no longer absence of a TLS API or even absence of inspectable first-party source: cached `tls` and `tls.io` expose certificate validation, SAN hostname verification, platform roots, deadlines, cancellation/close shapes, backpressure, and truncation semantics. The precise blocker is assurance: both packages declare themselves early pre-alpha and unaudited, revocation is explicitly absent, cross-platform/root-store/constant-time evidence is incomplete, and no independently reviewed immutable test-vector/CI evidence yet satisfies the mail-grade requirements. Until that evidence exists and is reviewed, the isolated loopback fixtures in this repository are the only permitted transport implementation.
