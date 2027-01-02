# Transport fail-closed validation — January 2, 2027 (Linux)

**Status:** production Gmail/IMAP/SMTP/OAuth transport remains **disabled and blocked**. This audit rechecks the synthetic transport boundary at application commit `6a5d367d118722f202e7e3777a875b5d8c7444e8` (evidence commit: final PR head) with Blood `0.0.26 (#9278c48e, store vintage #33f2e756)`.

Validation binary:

```text
/tmp/bloodmail-pq-final10
sha256 d7652e352a7d6b65e0d8cbad9d3afe798a7fc0bbff38b299a2593ddc8b09615b
```

## Verdict

BloodMail's transport architecture is fail-closed in the current repository state:

- no real Gmail, IMAP, SMTP, OAuth, public endpoint, account credential, user mailbox, or external message path is enabled;
- no cleartext fallback, certificate-validation disablement, hostname-verification disablement, custom cryptography, or external TLS shim exists;
- deterministic loopback protocol fixtures cover malformed replies, ordering, cancellation, timeout, duplicates, conflicts, checkpoint resumption, and uncertain-after-write reconciliation;
- strict endpoint metadata validation rejects ambiguous hostname shapes before any future adapter can treat them as certificate-verified mail endpoints;
- production enablement remains blocked because upstream Blood TLS/cryptography is explicitly pre-alpha/unaudited and the platform credential, revocation, cross-platform, crash-consistency, and independently reviewed constant-time evidence required for real mail is incomplete.

This is not a claim that upstream TLS is broken. It is a claim that the evidence is insufficient for real credentials or user mail.

## Exact checks run

| check | exact result |
| --- | --- |
| `blood test` | 208/208 passed, 0 failed |
| `blood test provider_tests.blood` | 37/37 passed, 0 failed |
| `blood test mime_tests.blood` | 23/23 passed, 0 failed |
| `blood lint` | 0 findings |
| source grep `std.net`, `std.sys.Process`, `Tcp`, `Udp`, `Socket` over `*.blood` | 0 matches (`grep` exit 1) |
| final10 network strace | 6678 traced lines, 11 `connect` calls, **0 AF_INET/AF_INET6 connect attempts** |
| final10 observed connect targets | local AF_UNIX X11 and nscd lookup plumbing only |
| exact X11 Present probe self-test | `present-complete-notify serial=424242 ust=170640540428` observed, proving listener/decoding for a requested MSC event only |
| exact X11 Present normal probe | no pixmap completion events while real ASCII input caused repaints; exact frame-present timing remains unavailable on this host/upstream path |

Targeted raw test output is in `evidence/2027-01-02-product-quality/security/provider-tests-final10.txt` and `evidence/2027-01-02-product-quality/security/mime-tests-final10.txt`. Raw final10 strace evidence is in `evidence/2027-01-02-product-quality/security/strace-final10-network.txt` with summary `security/strace-final10-summary.txt`; the exact zero-match source audit output is in `evidence/2027-01-02-product-quality/security/source-no-network-audit.txt`. Present probe logs are in `evidence/2027-01-02-product-quality/platform/xcb-present-selftest-final10.log` and `evidence/2027-01-02-product-quality/platform/xcb-present-normal-final10.log`.

Reproduce the source-level audit from the repository root:

```sh
grep -RInE 'std\.net|std\.sys\.Process|Tcp|Udp|Socket' -- *.blood
```

At this revision the command prints nothing and exits 1. This covers application source only. It is not a kernel sandbox proof: upstream native UI/font/render dependencies may use network-capable OS facilities, and BloodMail is not yet run under seccomp or an equivalent network-deny policy.

## Endpoint and certificate-boundary validation

`valid_endpoint_hostname` now rejects hostname shapes that are ambiguous or unsuitable for certificate SAN matching, including:

- empty or whitespace-padded names;
- userinfo, ports, paths, wildcards, underscores, empty labels, and leading/trailing hyphens;
- single-label resolver/search-path-dependent names such as `localhost` or `imap`;
- numeric IP literals and all-numeric final labels;
- non-ASCII input that has not undergone an explicit, reviewed IDNA/punycode policy.

Port policy is intentionally narrow: direct TLS is accepted only on 443/465/993 and StartTLS only on 587/143. This is configuration validation only. It is **not** TLS certificate chain validation, SAN verification, revocation checking, or proof that a real endpoint is safe.

## Loopback protocol coverage

The deterministic synthetic transports are state machines, not network clients. Current provider tests cover:

- ordered connect/authenticate/select before IMAP fetch;
- offline and injected timeout behavior without cursor advancement;
- cancellation as terminal state;
- duplicate message-id suppression across replayed/reconnected pages;
- out-of-order and same-sequence divergent mutation conflict accounting;
- reversible flag application;
- malformed IMAP/SMTP/HTTP protocol framing rejection;
- Gmail-shaped pagination, incremental history timeout, checkpoint resync, and unauthorized responses;
- send timeout-after-write as explicit uncertain state, followed by reconciliation without duplicate acceptance;
- retry deadline, cancellation, and attempt-exhaustion decisions;
- draft resume/upload/remote/conflict reconciliation;
- synthetic OAuth placeholder transitions with invalid transitions rejected and no token material represented.

These tests are necessary but not sufficient for production transport.

## Remaining production blockers

The production-enablement checklist in [`security.md`](security.md) remains unchanged. In particular, real transport still requires independently satisfactory evidence for:

1. audited TLS/cryptography suitable for mail credentials;
2. certificate chain construction, SAN hostname verification, denial handling, expiration policy, and revocation posture across macOS/Windows/Linux;
3. platform credential custody and secret redaction;
4. OAuth/PKCE/scope/revocation/refresh conformance without committed secrets;
5. crash-consistent cache, checkpoint, outgoing-ledger, and draft transactions;
6. exact uncertain-after-write behavior for providers that cannot guarantee idempotent send;
7. remote-content and attachment policy;
8. cross-platform runtime validation and reviewed constant-time behavior.

Until all are satisfied, `.invalid` loopback fixtures are the only permitted transport implementations. No real user mail, credentials, OAuth flow, external endpoint, send operation, deployment, merge, or production enablement is part of this milestone.
