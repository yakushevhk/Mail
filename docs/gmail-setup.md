# Gmail integration setup

> **Safety gate:** real Gmail access is intentionally disabled until Blood's TLS and cryptography stack is audited upstream. This document defines the integration contract and setup path so implementation can proceed without hiding security assumptions.

## Planned authorization model

BloodMail will use OAuth 2.0. The application never asks for a Gmail password.

Preferred flow for desktop use:

1. Open the system browser at Google's authorization endpoint.
2. Complete sign-in with the user's normal Google account protections.
3. Return the authorization code through a loopback redirect on `127.0.0.1`.
4. Exchange the code inside the provider adapter.
5. Store only credential-backend references in ordinary application state.
6. Refresh tokens through the platform credential store.

A device authorization flow is reserved for environments where a loopback browser flow is unavailable, if Google's current OAuth policy permits it for the required client type.

## Required OAuth configuration

Create an OAuth client in Google Cloud Console for a desktop application. The public repository does not contain a client ID or secret.

Expected local configuration shape:

```toml
[provider]
kind = "gmail"
auth = "oauth2-browser-loopback"
client_id = "your-google-cloud-client-id.apps.googleusercontent.com"
redirect_uri = "http://127.0.0.1:8765/oauth/callback"

[provider.scopes]
mail = [
  "https://www.googleapis.com/auth/gmail.readonly",
  "https://www.googleapis.com/auth/gmail.modify",
  "https://www.googleapis.com/auth/gmail.send",
]
```

The exact file format is not implemented yet; it is documented here to keep the security boundary explicit before code depends on it.

## Scope rationale

| Scope | Why BloodMail needs it |
|---|---|
| `gmail.readonly` | Initial mailbox, label, thread, and message metadata synchronization |
| `gmail.modify` | Archive, trash, read/unread, stars, labels, drafts, and cleanup actions |
| `gmail.send` | Sending user-composed mail through the authenticated account |

BloodMail should not request broader identity, contact, calendar, drive, or unrestricted cloud scopes for the core mail workflow.

## Synchronization contract

The Gmail adapter is expected to synchronize in this order:

1. account profile and label inventory
2. thread metadata pages
3. message metadata for visible and recently active threads
4. message bodies prioritized by viewport and user intent
5. attachment metadata, then attachment bytes on demand
6. history-ID incremental checkpoints after validated batches

If Gmail reports an expired or invalid history checkpoint, the adapter must preserve local outgoing operations and perform a metadata resynchronization instead of discarding local state.

## Development milestones

Before real account access is enabled:

- [ ] upstream TLS and cryptography audit status changes, or an explicitly reviewed external TLS boundary exists
- [ ] platform credential storage is implemented
- [ ] OAuth configuration loading is implemented and documented
- [ ] token redaction is covered by tests
- [ ] Gmail fixture-based contract tests pass
- [ ] first-run copy explains exactly what is synchronized and where it is stored

## Manual testing accounts

Use a dedicated test account, never a production inbox. Fixtures must be synthetic or carefully anonymized before they are committed.
