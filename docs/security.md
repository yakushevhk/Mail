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

## What the demo does store

The only implemented persistent application file is a small local UI-preferences file containing:

- theme preference
- density preference
- thread-list width

It does not contain mail content, recipients, account identifiers, credentials, or provider state. `BLOODMAIL_CONFIG` can redirect this file for deterministic tests.

Drafts and outgoing operations are currently in-memory deterministic demo state and do not survive process restart.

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
