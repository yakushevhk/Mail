# Transport readiness requirements — December 31 audit

**Status:** production Gmail/IMAP/SMTP/OAuth remains **BLOCKED**. This document is the exact upstream evidence request and application threat model required before a real transport adapter can even be proposed. It does not authorize network access, credentials, dependency installation, or production settings.

## Method and constraints

Evidence was collected locally from Blood `0.0.26` (`#9278c48e`, store vintage `#33f2e756`) using `blood pkg search --json`, `blood map --sig std`, and `blood guide packages`. No package was fetched or installed, no endpoint was opened, and no external account, key, certificate, message, or OAuth flow was used.

## What is now known about upstream Blood

The offline catalog documents these first-party packages:

| package | advertised role | local audit result |
| --- | --- | --- |
| `tls` | TLS 1.3 and certificate checks, no socket use | source/signatures/test corpus not fully cached; upstream pre-alpha warning still applies |
| `tls.io` | TLS 1.3 and certificate checks over sockets | same; network capability makes production admission impossible without review |
| `http.tls` | HTTPS for HTTP clients | same; broad required capabilities increase review scope |
| `tls.openssl` | Linux OpenSSL 3 backend | explicitly `early`, Linux-only, package-owned FFI; not a cross-platform production answer by itself |
| `crypto` / `crypto.openssl` | swappable crypto service / Linux OpenSSL backend | explicitly `early`; not evidence of a safe TLS protocol implementation |

This corrects the older audit wording: the blocker is **not** simply absence of a documented TLS package. The blocker is absence of reviewed evidence that the documented package surface satisfies mail-grade certificate, hostname, platform-root, cancellation, and cross-platform requirements.

## Exact upstream API evidence required

Before BloodMail may even prototype a real adapter behind a disabled feature flag, the following immutable evidence is required for the exact upstream revision to be used:

1. **Complete public signatures** for `tls`, `tls.io`, `http.tls`, and any selected backend, pinned to an immutable upstream commit/tag.
2. **Certificate-validation contract:** chain building, platform root loading, expiry, key usage, EKU, SAN, hostname matching, wildcard rules, IDNA handling, name constraints, and rejection behavior for CN-only or legacy certificates must be explicit.
3. **No insecure escape hatch in production shape:** any test-only root override must be capability- or type-separated so application production code cannot accidentally disable certificate or hostname verification.
4. **Protocol correctness contract:** TLS version floor, ALPN behavior, close_notify/truncation handling, renegotiation policy, resumption/early-data policy, certificate-request behavior, and typed error semantics must be documented.
5. **I/O contract:** connect/read/write deadlines, cancellation, timeout-after-write behavior, backpressure, and clean close must be representable without threads or subprocess workarounds.
6. **Backend provenance:** if OpenSSL or another established library is used, exact minimum version, platform coverage, FFI ownership, memory/secret hygiene, build flags, CVE/update policy, and audit status must be documented. Linux-only backends do not satisfy the cross-platform product requirement by themselves.
7. **Credential separation:** the API must allow certificate validation without embedding OAuth tokens, passwords, or mail content in TLS diagnostics/errors.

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

Real transport remains disabled. The next permissible step is a **separate read-only upstream dependency audit** after explicit owner approval to fetch/inspect the exact `tls`/`tls.io` source and test corpus. That audit must produce the API and CI evidence above before any adapter design is implemented. Even then, real account access requires a second explicit approval and platform credential backends.
