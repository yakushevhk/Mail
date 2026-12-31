# Security and privacy model

BloodMail handles a category of data that is often highly sensitive. Security and privacy constraints are therefore part of the product architecture, not a later hardening pass.

## Current hard boundary

Blood is in early pre-alpha. The upstream project explicitly warns that cryptography and TLS are unaudited. Because mail retrieval and sending require transport security, **real Gmail, IMAP, SMTP, OAuth, and personal mailbox access are disabled in this repository**.

The active application uses deterministic synthetic fixtures only:

- no real user mailbox
- no OAuth authorization flow
- no access token, refresh token, password, or application secret
- no personal mail export
- no live network send
- no external image, URL, attachment, or remote content fetch

“Send demo” operations are local state transitions. They are labeled as demo operations and do not claim delivery.

## TLS/cryptography boundary audit posture

The TLS decision in this repository is deliberately conservative and read-only. BloodMail does not patch, vendor, wrap, shell out to, or bypass upstream TLS/cryptography code. Endpoint metadata in `provider.blood` is declarative design data; declaring `imap.gmail.com:993` or Gmail OAuth scopes does not create a connection and is not a compatibility claim.

The audit posture is:

- **read-only upstream assessment:** treat upstream Blood 0.0.26 TLS/cryptography as unaudited because the upstream project warns that it is pre-alpha; do not infer production readiness from the presence of TLS-related upstream development branches or APIs
- **no cleartext fallback:** the application does not expose a configuration that disables certificate validation, hostname verification, or encryption to make tests pass
- **no external crypto shim:** a native helper process, Python/OpenSSL bridge, or another language runtime would move rather than solve the trust-boundary problem and is not an acceptable workaround
- **fixture-first extensibility:** reconnect, duplicate delivery, out-of-order mutation, conflict, cancellation, checkpoint, and send-ledger behavior are proven against deterministic local transports before any real network implementation may be admitted
- **separate approval gate:** a future real Gmail/IMAP/SMTP adapter requires its own security review, credential backend, protocol conformance tests, and explicit owner approval

This is not a claim that the upstream implementation is broken. It is a claim that its audit status is insufficient for real mail credentials or message content, so the product keeps those inputs impossible to supply.

## What the demo does store

Implemented persistent application files are small local state files containing:

- schema version
- theme preference
- density preference
- thread-list width
- high-contrast preference
- text zoom preference
- synthetic draft recipient/subject/body state when a demo draft is being edited or autosaved

They do not contain credentials, OAuth material, real mailbox content, provider secrets, or diagnostic log dumps. `BLOODMAIL_CONFIG` and `BLOODMAIL_STATE` can redirect these files for deterministic tests.

Persistence uses schema version 3. Versionless v1 and schema-v2 preference files migrate with high contrast off and 100% zoom defaults; future versions and malformed/truncated state are rejected. The writer uses Blood 0.0.26 `std.sys.Fs.write_atomic` and verifies the completed payload. It also retains a backup of the prior valid payload. If the primary file is corrupted, truncated, or incompatible, the loader falls back to the backup. Atomic file replacement reduces partial-write exposure, but it is not a multi-file transaction: preferences, draft lifecycle state, and future mail caches still need a broader transactional design before real mailbox data is trusted.

Outgoing operations remain in-memory deterministic demo state and do not survive process restart.


## Offline MIME fixture boundary

The offline `.eml` importer is pure Blood and local-only. It enforces bounded input size, header count/size, part count, nesting depth, and rendered body size. It supports UTF-8 encoded words, base64, quoted-printable, multipart alternative, nested multipart containers, and attachment metadata extraction. Binary attachment sizes are measured after transfer decoding; malformed base64/quoted-printable attachment payloads block import with accurate errors.

HTML is never rendered as HTML in the demo. It is deterministically converted to plain text by removing markup. Scripts, forms, style content, links, remote images, trackers, and event handlers therefore have no execution or network-fetch path. Unsupported attachment preview types are blocked with warnings. Attachment filenames are normalized to remove path traversal, separators, empty/control names, and excessive length. Decoded attachment bytes above the 256 KiB deterministic retention limit are kept as metadata only: no preview payload or export byte buffer is retained. No attachment bytes are exported implicitly; export requires explicit user confirmation and writes only to a deterministic local destination through the same atomic file operation. Export destinations are lexically validated against empty/control/parent-traversal/non-file paths and retained-byte oversize. Blood 0.0.26 exposes no symlink or file-type metadata API, so symlink detection is not claimed; the current defense is controlled naming plus traversal rejection plus atomic verified write, and production export requires a platform file-picker/safe-file-handle API. `BLOODMAIL_EXPORT` selects an exact validation path, `BLOODMAIL_EXPORT_DIR` selects a validation directory, and the default fallback is the per-user `.bloodmail-exports` directory; there is no native file-picker integration claim in Blood 0.0.26. Imported MIME attachment bytes are preserved exactly for that explicit export, while generated demo attachments use a clearly labeled deterministic stand-in.

`fixtures/mime/multipart-safe.eml` and `fixtures/mime/malformed.eml` are synthetic generated fixtures. The safe multipart fixture is also embedded in the application binary so offline demo import does not depend on process working directory. `BLOODMAIL_MIME_FIXTURE` may point at another explicit local generated fixture for validation; it must not be used for personal mail data in this pre-alpha demo.

## Source-level no-network audit

A source audit of `*.blood` in this repository finds no use of `std.net`, sockets, TLS APIs, OAuth clients, provider network calls, or subprocess execution (`std.sys.Process`) in production or test code. The only URL strings are provider endpoint/scopes documentation constants and malicious-fixture test strings that are parsed as data, never fetched. MIME import uses `std.sys.Fs` only for the explicitly selected local fixture path. The exact Linux validation binary for application commit `37f4d45994eeb56ea36d1d5c79729d33d8fc46c6` was also launched under `strace` with zero IPv4/IPv6 endpoint connection attempts; observed sockets were local Unix desktop/X11/nscd plumbing. Raw evidence is archived in `evidence/2026-12-31-next-performance/native/evidence/strace-final-37f4d45.txt` with the connect-family summary beside it. The prior exact transport-round binary had the same zero-endpoint result in `evidence/2026-12-31-transport-readiness/native/evidence/strace-final-27d446a.txt`. This is still not a kernel-level sandbox proof; the binary is not yet run under seccomp or an equivalent network deny policy.

Reproducible audit command from the repository root:

```sh
grep -RInE 'std\.net|std\.sys\.Process|Tcp|Udp|Socket' -- *.blood
```

At the documented revision this command produces no matches. The audit covers application source, not upstream Blood/wgpu/platform libraries; those native dependencies may use network-capable OS facilities even though BloodMail does not call them for mail access.


The detailed read-only API audit is recorded in [TLS and cryptography boundary audit](tls-boundary-audit.md); the exact upstream API/test-vector/CI evidence request and OAuth/token-store threat model are in [transport readiness requirements](transport-readiness-dec31.md).

## Production-enablement checklist for real mail transport

The minimum conditions below are all required before any real Gmail, IMAP, SMTP, OAuth, or personal mailbox code path may be enabled. They are intentionally more specific than “use TLS”:

1. **Audited TLS primitive boundary:** upstream Blood TLS/cryptography has a reviewed release/audit posture suitable for mail credentials, or a separately reviewed transport implementation is approved in writing. No cleartext fallback, disabled hostname verification, disabled certificate validation, self-signed production trust, or shell-out workaround is admissible.
2. **Credential custody proof:** platform keychain/credential-manager integration exists, stores only opaque credential references in app state, redacts secrets in logs/screenshots/tests, and passes revocation/expiry/refresh tests.
3. **OAuth conformance proof:** authorization uses the minimum scopes, correct redirect/PKCE behavior where applicable, explicit revocation/expiry handling, no committed client secret, and no token material in durable mail cache files.
4. **Protocol conformance corpus:** fake loopback Gmail HTTP, IMAP, and SMTP transcripts cover ordered connect/auth/select/fetch/send, malformed responses, timeout before write, timeout after write, crash/restart, cancellation, checkpoint expiry, UIDVALIDITY/history generation changes, duplicate/reordered pages, and conflicting flag mutations.
5. **Exactly-once boundary proof:** the durable outgoing ledger distinguishes retry-before-write, accepted, failed-permanent, and uncertain-after-write. Retries carry stable operation ids where the provider supports idempotency; where SMTP cannot provide that guarantee, the UI must preserve “uncertain” instead of claiming sent or silently risking duplicates.
6. **Crash-consistency proof:** cache records, checkpoints, message-id ledgers, outgoing ledgers, and draft generations commit transactionally enough that restart cannot acknowledge unapplied data or lose a dirty draft silently.
7. **Remote-content proof:** HTML rendering remains blocked or sanitized until remote images/trackers/links/forms/scripts have a reviewed policy and user-visible consent mechanism. Plain-text fallback remains available.
8. **Attachment proof:** path traversal, encoded filenames, symlink-safe export/file-picker behavior, oversize retention limits, exact byte accounting, unsupported-type blocking, and malformed transfer decoding all pass regression tests.
9. **Account-isolation proof:** unified inbox actions, labels, outgoing operations, drafts, cache entries, checkpoints, and credentials cannot cross account boundaries.
10. **Operational review:** rate limiting, backoff, cancellation, redacted diagnostics, deletion/account removal, data-at-rest behavior, threat model, and incident/rollback procedures are documented and reviewed.

Until every item is satisfied, the `.invalid` loopback protocol fixtures are the only transport implementations permitted in this repository. They are deterministic state machines, not network clients.

## Native editing/platform gaps

Upstream Blood 0.0.26 has a native retained editor with internal selection, undo, IME, and clipboard support, but `SharedDocument` does not expose document text extraction or clipboard access to application-level code. BloodMail therefore uses a custom multiline composer with documented application-local clipboard semantics. It does not claim native system clipboard integration. IME preedit and commit events are routed through native `InputKind.Composing`/`Text` events when the platform host supplies them; live Cyrillic/IME injection remains unproven in the Linux VNC environment and is not claimed as validated native IME.

## Credential handling target

When real providers become possible, access tokens, refresh tokens, and passwords must not be stored beside ordinary cache data.

Target backends:

- macOS Keychain
- Windows Credential Manager
- Linux Secret Service / desktop keyring

Ordinary application state should store references to credential entries, not raw secrets. Logs and diagnostics must redact secrets by construction.

## Remote content policy

Remote images and external resources can leak reading behavior and network metadata. The intended production default is conservative:

- block remote content by default
- require explicit user action per message or sender
- make link destinations visible before opening
- never silently fetch attachment or image URLs

The current demo goes further: it performs no remote fetch at all.

## Data-at-rest expectations

Future local mail storage must document and test:

- what metadata and bodies are cached
- where attachments are stored
- how cache deletion works
- whether platform-backed encryption is available
- how account removal removes credentials and cache references

Until that exists, the application must not imply durable encrypted storage.

## Provider safety requirements

Before real account access is enabled, the following must be complete:

- upstream TLS/cryptography audit status changes, or a reviewed external TLS boundary exists
- platform credential storage implemented
- OAuth configuration loading implemented without committed client secrets
- token redaction covered by tests
- provider fixture contract tests passing
- first-run copy explains synchronization scope and local storage
- outgoing queue retry/idempotency semantics reviewed against duplicate-send risk
- remote-content policy implemented before HTML rendering is enabled

## Diagnostics and error reporting

Diagnostics must redact:

- authorization headers and tokens
- message bodies and subjects where not essential
- attachment names when they may identify private data
- account identifiers when exporting shared logs

Crash reporting should be opt-in. No telemetry or analytics bundle is part of the current design.

## Supply chain

The project pins dependency content through `package.lock`, documents native dependencies, and avoids unnecessary packages. Blood and its native UI dependencies are themselves pre-alpha; platform validation and upstream security review remain part of the release risk.
