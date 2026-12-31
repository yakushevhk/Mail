# Transport readiness requirements — December 31 audit

**Status:** production Gmail/IMAP/SMTP/OAuth remains **BLOCKED**. This document is the exact upstream evidence request and application threat model required before a real transport adapter can even be proposed. It does not authorize network access, credentials, dependency installation, or production settings.

## Method and constraints

Evidence was collected locally from Blood `0.0.26` (`#9278c48e`, store vintage `#33f2e756`) using `blood pkg search --json`, `blood pkg add ... --dry-run`, `blood show`, `blood map --sig std`, `blood guide packages`, and the cached first-party package source/documentation resolved by the toolchain. No dependency was added to BloodMail, no mail endpoint was opened, and no external account, key, certificate, message, or OAuth flow was used.

## What is now known about upstream Blood

The offline catalog documents these first-party packages:

| package | advertised role | local audit result |
| --- | --- | --- |
| `tls` | TLS 1.3 and certificate checks, no socket use | cached source/signatures/test corpus inspected; pure-Blood sans-I/O implementation, but self-declared early pre-alpha and unaudited |
| `tls.io` | TLS 1.3 and certificate checks over sockets | cached source/signatures/test corpus inspected; non-blocking deadline/close/backpressure API exists, but self-declared early pre-alpha and unaudited |
| `http.tls` | HTTPS for HTTP clients | cataloged but not audited here; a Gmail HTTP API path would require separate HTTP client review and its broad capabilities increase review scope |
| `tls.openssl` | Linux OpenSSL 3 backend | explicitly `early`, Linux-only, package-owned FFI; not a cross-platform production answer by itself |
| `crypto` / `crypto.openssl` | swappable crypto service / Linux OpenSSL backend | explicitly `early`; not evidence of a safe TLS protocol implementation |

This corrects two older audit simplifications. First, the blocker is **not** absence of a documented TLS package. Second, it is also **not** absence of inspectable certificate/hostname/deadline/cancellation API shape: cached `tls` and `tls.io` do expose X.509 path validation, SAN DNS/IP verification, platform roots, non-blocking handshake deadlines, manual event-loop advancement, close/cancellation, backpressure, close_notify, and truncation semantics. The blocker is absence of production assurance: both packages declare themselves early pre-alpha and unaudited, revocation checking is explicitly absent, and cross-platform/root-store/constant-time evidence remains incomplete.

## Exact root-service evidence

`blood show` exposes only the following high-level trust-root retrieval boundary in the locally available Blood 0.0.26 stdlib:

```blood
pub shareable service std.sys.TlsRoots {
    fn system_roots() -> std.sys.RootSource fails { std.sys.IoError };
}

pub enum std.sys.RootSource {
    Pem { bytes: std.bytes.Bytes }
    Der { certs: Vec<Vec<u8>>, ca_only: bool = false, denied: Vec<Vec<u8>> = [] }
}
```

The enum documentation says POSIX roots may be PEM bytes, Windows CryptoAPI and macOS Keychain roots may be canonical DER plus explicit denied certificates, and denied entries must be refused anywhere in a path. This is useful input evidence for a future audited adapter, but it is only root retrieval. It does not itself prove chain construction, hostname verification, TLS handshake policy, deadlines, cancellation, revocation behavior, close/truncation handling, or cross-platform test coverage.

## API evidence already observed

The cached package source provides these concrete shapes:

- `tls` is pure-Blood sans-I/O TLS 1.3/X.509. `TrustStore.system()` consumes `std.sys.TlsRoots`; client handshakes take a `ServerName`, shared roots, ALPN, signature schemes, caller-supplied CSPRNG seed, and validation timestamp; record open/seal, key update, close_notify, abort, truncation, and typed errors are explicit.
- Certificate validation is documented as chain/time/trust-store plus SAN DNS/IP identity verification. Common names do not establish identity.
- `tls.io` owns non-blocking socket file descriptors. `Handshake.client/server` include millisecond deadlines; manual constructors allow an event loop to own deadline/cancellation; `Handshake.close`, `Stream.close`, `shutdown_write`, backpressure state, buffered reads, and failed-write no-replay semantics are public.
- The cached test inventory contains 508 `tls` test declarations and 40 `tls.io` test declarations in this local package snapshot. The `tls.io` loopback tests cover slowloris timeout, malformed records, truncation before close_notify, partial writes, backpressure, socket faults, close_notify, and failed-write retry behavior.

These observations satisfy part of the API-shape inventory. They do not satisfy independent assurance, revocation, or cross-platform production gates.

## Exact upstream assurance evidence still required

Before BloodMail may even prototype a real adapter behind a disabled feature flag, the following immutable assurance evidence is required for the exact upstream revision to be used:

1. **Pinned immutable revisions** for `tls`, `tls.io`, and any selected backend, with the reviewed source hash exactly matching the dependency lock content hash.
2. **Independent implementation audit:** the exact TLS 1.3, X.509, cryptographic primitive, constant-time, zeroization, and socket-integration code must have a reviewed audit or an owner-accepted equivalent assurance record; upstream self-tests alone are not independent audit evidence.
3. **Revocation decision and mechanism:** OCSP/CRL is explicitly absent upstream. Production admission requires either platform-backed revocation evidence or a written owner/security-team risk acceptance with compensating certificate-lifetime and ecosystem constraints; it must not be silently ignored.
4. **Certificate-validation edge contract:** chain building, platform root loading, expiry, key usage, EKU, SAN, hostname matching, wildcard rules, IDNA handling, name constraints, and rejection behavior for CN-only or legacy certificates must be independently reviewed and vector-covered; the observed SAN-DNS/IP-only contract is necessary but not sufficient evidence.
5. **No insecure escape hatch in production shape:** any test-only root override must be capability- or type-separated so application production code cannot accidentally disable certificate or hostname verification.
6. **Protocol correctness contract:** TLS version floor, ALPN behavior, close_notify/truncation handling, renegotiation policy, resumption/early-data policy, certificate-request behavior, and typed error semantics must be documented.
7. **I/O assurance:** although the observed API represents handshake deadlines, manual cancellation ownership, backpressure, and close, tests must prove connect/read/write deadline behavior, cancellation before/during connect/handshake/read/write, timeout-after-write behavior, and clean close on every supported platform without threads or subprocess workarounds.
8. **Backend provenance:** if OpenSSL or another established library is used, exact minimum version, platform coverage, FFI ownership, memory/secret hygiene, build flags, CVE/update policy, and audit status must be documented. Linux-only backends do not satisfy the cross-platform product requirement by themselves.
9. **Credential separation:** the API must allow certificate validation without embedding OAuth tokens, passwords, or mail content in TLS diagnostics/errors.

## Exact test-vector and CI evidence required

The upstream or adapter proposal must include hermetic test vectors and CI results for:

- valid chains for exact hostname, one-level wildcard, and multi-SAN certificates;
- expired, not-yet-valid, wrong-host, self-signed, untrusted-root, missing-intermediate, cross-signed, and constrained-chain certificates;
- SAN precedence, wildcard depth, IDNA/Unicode hostname normalization, embedded NUL or control-character rejection, and IP-address SAN behavior;
- expired/invalid test cases run against deterministic time, not wall-clock-only tests;
- close_notify, truncation before close_notify, handshake failure, alert propagation, and post-handshake certificate/error behavior;
- connect timeout, read timeout, write timeout, cancellation before connect, cancellation during handshake, cancellation during read/write, and timeout after write;
- restart/reconnect and repeated retry idempotency at the application boundary;
- platform roots on Linux, macOS, and Windows, including behavior when a root store is unavailable or malformed;
- negative proof that verification cannot be disabled through ordinary production configuration;
- no external/public endpoint dependence in CI: all positive and negative network tests must use local hermetic fixtures.

CI evidence must identify exact upstream commit, package lock hash, operating-system versions, backend library versions, compiler versions, and whether tests run with network namespaces or seccomp-style restrictions. A Linux-only pass is insufficient for macOS/Windows claims.

## OAuth/token-store threat model for the future adapter

| threat | required production control | current synthetic state |
| --- | --- | --- |
| authorization-code interception on loopback redirect | PKCE, high-entropy state, exact redirect binding, short-lived code, one-time use | not implemented; only a fake placeholder ceremony exists |
| wrong account bound to credential | verified provider account identity must be bound to credential key before sync/send | account id and credential key are fixture strings only |
| refresh-token theft from disk | OS credential backend: macOS Keychain, Windows Credential Manager, Linux Secret Service/keyring | no real backend; fake in-memory credential store only |
| token leakage in logs/screenshots/diagnostics | redaction at custody boundary; diagnostics carry key, expiry, scopes, generation only | implemented for fake diagnostics and regression-tested |
| excessive scope | minimum Gmail/IMAP/SMTP scopes per enabled feature; incremental authorization where supported | scope count/metadata modeled only |
| refresh/reuse race | serialized refresh per credential key; generation fencing; revoke-on-anomaly policy | generation modeled in fixture only |
| revocation/expiry | explicit revoked/expired states force interactive reauth; no silent reuse | modeled in synthetic auth transitions |
| confused deputy/account switching | every operation key includes account identity and credential reference | account-scoped fixture reconciliation exists; real provider proof absent |
| local redirect substitution | bind loopback port/ephemeral address carefully and validate state/nonce | not implemented; OAuth disabled |
| token export/backups | tokens excluded from ordinary state files, exports, screenshots, bug reports, and fixtures | fake tokens are clearly fixture-only and never durable app state |

## Application-side evidence already present

The synthetic implementation now covers deterministic connection lifecycle, cancellation, backoff plus end-to-end retry deadlines, repeated offline retries, reconnect cursor preservation, UIDVALIDITY/history generation invalidation, pagination, duplicate message suppression, conflicting mutation detection, exactly-once loopback send ledgers, uncertain timeout-after-write delivery, draft-generation reconciliation, malformed IMAP/SMTP/HTTP-shaped protocol lines, fake credential redaction, attachment path/size controls, and no-remote-content HTML treatment.

These are readiness fixtures, not proof of interoperability with Gmail, IMAP, SMTP, or OAuth.

## Admission decision

Real transport remains disabled. The next permissible step is a **separate independent upstream security audit/review** of the exact immutable `tls`/`tls.io` revisions and their test vectors/CI. That review must produce the assurance evidence above before any adapter design is implemented. Even then, real account access requires a second explicit approval, cross-platform validation, and platform credential backends.
