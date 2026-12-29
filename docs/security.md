# Security and privacy model

BloodMail handles highly sensitive personal data. Security and privacy requirements are part of the architecture, not a later hardening pass.

## Current upstream limitation

Blood is in early pre-alpha. The upstream project explicitly states that cryptography and TLS are unaudited and must not be used in production. Because mail retrieval and sending require transport security, **BloodMail must not be used with real accounts yet**.

This limitation is intentional and prominent so experimentation does not become accidental production use.

## Privacy commitments

Planned product commitments:

- no advertising or analytics tracker bundle
- no message-content telemetry
- local cache controlled by the user
- explicit account deletion and cache deletion
- secrets isolated from ordinary application data
- remote image loading controlled by privacy-aware policy

## Credential handling

Access tokens, refresh tokens, and passwords must not be stored beside mail cache data.

Target backends:

- macOS Keychain
- Windows Credential Manager
- Linux Secret Service / desktop keyring

A development-only token path may exist, but it must be clearly named and never enabled accidentally.

## Remote content

Remote images and external resources can leak reading behavior and network metadata. Defaults should be conservative:

- block remote content for unknown senders
- remember per-sender user choices
- proxying only if it does not centralize user mail data
- make link destinations visible before opening

## Data at rest

The initial implementation may store cache data unencrypted for development transparency. Production hardening must evaluate platform-backed encryption and explicit key management. Until then, the README and first-run experience must describe cache behavior plainly.

## Error reporting

Diagnostics must redact:

- email addresses where not essential
- authorization headers and tokens
- message bodies and subjects
- attachment names when they may identify private data

Crash reports should be opt-in.

## Supply chain

The project should pin Blood toolchain versions, record dependency versions in lock files, avoid unnecessary dependencies, and document every external native library required by the UI stack.
