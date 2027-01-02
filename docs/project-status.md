# Project status and next steps

Last updated: 2027-01-02
Exact merged main baseline: `3760554d578cf5015b6e1d6d7b6c8dcdf73e8cea`
Branch: `devin/20270102-release-validation` (post-merge validation/redesign continuation)
Status: **active pre-alpha development snapshot; not a production release**

This is the canonical handoff document. Read it before changing product scope, transport, performance, packaging, or documentation.

## One-paragraph truth

BloodMail is a real native Blood desktop application shell with a deterministic local mail/calendar model, strong Linux validation evidence, responsive layouts, draft recovery, safe demo attachments, local search, large-fixture virtualization, loopback transport contracts, and polished documentation. It is **not yet a mail client that can safely connect to real accounts**: production Gmail/IMAP/SMTP/OAuth remains intentionally fail-closed because TLS, cryptography, credential storage, and platform integration have not passed independent audits. Linux is the only runtime-validated platform; macOS and Windows are blocked pending real machines.

## Current verified state

| Area | State | Evidence |
|---|---|---|
| Linux automated validation | `229/229` tests locally, `31/31` benchmark entry points, lint zero, release build pass | exact CI run `53342626843` passed for merged main baseline `3760554`; current workspace slice requires a new exact remote run |
| Exact CI | Green for documented head at time of writing | GitHub Actions Linux regression |
| Realistic search exact-head | 100k paired n=20 median/p95 `25.687/32.761 ms`; 250k `21.956/37.578 ms` | upper-bound X11 capture, not frame-present timing |
| Renderer floor | Large pane quads dominated software present; host-clear reuse reduced exact latency | `docs/validation-render-floor-jan02-linux.md` |
| Prior 60-minute soak | Idle RSS exactly flat; active drift small but not byte-flat | `docs/validation-product-quality-jan02-linux.md` |
| Prior physical matrix | `127 PASS / 0 FAIL / 4 BLOCKED / 131 rows` on earlier exact binary | not automatically transferable to every later UI commit |
| Real screenshots | 5+ widths, dark/light, static and interaction captures | `docs/screenshot-atlas.md` |
| Calendar | deterministic local fixture Day/Week/Month surface plus CalDAV-shaped loopback transport contract | visible calendar remains local-only; no real DAV, recurrence, invitations, reminders, or system sync |
| Transport | deterministic `.invalid` IMAP/SMTP/Gmail/DAV loopback contracts only | production transport fail-closed |
| Package | portable unsigned Linux archive script exists | not a signed or published release |

## What is already implemented

### Product/UI

- Native three-pane desktop layout and compact single-pane navigation.
- Responsive exact-width coverage at 320, 390, 480, 768, 1280, 1440, and 1920 px.
- Dark/light themes, density modes, high contrast, and text zoom.
- Unified inbox plus personal/work/empty account filtering.
- Inbox, Starred, Sent, Drafts, Archive, Spam, Trash, Product, and Operations projections.
- Thread list virtualization up to deterministic 250k rows.
- Search across subject, participants, snippet, resident/lazy body text, and attachment metadata.
- Reader conversation cards, collapse/expand, reply/reply-all/forward, archive, star, labels, trash, read/unread, undo, sorting, and More menu.
- Multi-select with bulk actions and explicit clear.
- Composer recipient chips, validation, duplicate detection, multiline editing, attachments, autosave, drafts, recovery, undo/redo, and local demo send.
- Safe synthetic/imported attachment preview and explicit two-step local export.
- Deterministic local Calendar workspace with keyboard navigation and account filtering.
- Contextual Mail/Calendar titlebar tabs, scoped calendar search, mobile workspace switching, and mobile calendar mode controls.
- Desktop focus-reader mode and compact contextual titlebar actions at constrained widths.
- Loading, offline, failed-auth, error, empty, cancellation, and recovery states.
- Truthful label chips and compact Prod/Ops labels in narrow rows.

### Data and offline behavior

- Versioned preference/draft persistence with atomic writes and backup recovery.
- Bounded MIME `.eml` fixture parsing, multipart alternatives, nested attachments, encoded words, quoted-printable/base64 decoding, HTML sanitization, and import errors.
- Deterministic generated attachments whose stand-in bytes are clearly labeled.
- Local demo send/outbox state transitions, never network sends.
- Generation-based refresh cancellation before fixture page application.

### Transport-readiness contracts

- Strict `.invalid` loopback endpoint parsing and hostname validation.
- Fake IMAP-shaped connect/auth/select/fetch state machine.
- SMTP/Gmail-shaped outgoing operation ledgers.
- UIDVALIDITY/history checkpoint behavior.
- Pagination, incremental fetch, duplicate suppression, reversible flags, conflict accounting, offline retry/backoff, cursor preservation, draft-generation reconciliation, and timeout-after-write uncertainty.
- Account-scoped outgoing reconciliation.
- Fake credential custody/redaction tests.

### Evidence and documentation

- Public README with real screenshots and explicit limitations.
- Architecture, provider, Gmail setup, security, performance, development, installation, troubleshooting, release checklist, changelog, validation reports, and screenshot atlas.
- Independent competitor/product gap matrix with legal boundary notes.

## What is not done / must not be misrepresented

| Gap | Current truth |
|---|---|
| Real Gmail/IMAP/SMTP/OAuth | Disabled; no real accounts or live sends are authorized or implemented safely |
| TLS/cryptography | Upstream primitives are not independently audited enough for production mail |
| Credential storage | No audited OS credential vault integration yet |
| CalDAV/contacts | Calendar DAV-shaped loopback contract exists, but visible calendar sync UX, recurrence/invitations, contacts, and real DAV are not implemented |
| Encrypted local cache | Not implemented; do not claim encrypted storage |
| Exact frame-present timing | Blocked by platform/rendering instrumentation; X11 capture timings are upper-bound observability proxies |
| macOS runtime validation | Blocked: no macOS machine in this environment |
| Windows runtime validation | Blocked: no Windows machine in this environment |
| External AT-SPI/Orca validation | Blocked in current host; internal accessibility state tests are not screen-reader proof |
| OS theme query | Blood 0.0.26 does not expose it; System falls back to Dark honestly |
| Live IME validation | Data paths tested, live platform IME not proven |
| Active memory byte-flatness | Idle RSS was flat, active RSS showed small drift; investigate before claiming zero growth |
| Native installers/signing | Portable unsigned archive only; no platform installer, notarization, signing, or update channel |

## Priority roadmap

### P0 — correctness, safety, and proof

1. Keep production transport fail-closed. Never connect real accounts or send real messages without explicit scoped authorization and completed audits.
2. Rerun the exact physical matrix whenever UI behavior changes materially; do not transfer old screenshot results forward silently.
3. Complete fresh 60-minute active+idle soak on the exact final binary for any release-candidate claim.
4. Wire the deterministic loopback DAV contract into visible calendar synchronization/conflict UX; add contacts-shaped contracts before any real DAV work.
5. Extend transport tests for MIME edge cases, reconnects, UIDVALIDITY changes, duplicate suppression, cursor checkpoints, outbox idempotency, and timeout-after-write recovery.
6. Audit upstream TLS/cryptography and credential-storage design. Use reviewed primitives only; never write custom cryptography.
7. Preserve account isolation in every provider, storage, cache, search, and outgoing-operation path.

### P1 — product completeness

1. Account switcher/onboarding polish and truthful provider setup states.
2. Calendar loopback synchronization model, then UI integration for sync state and conflict recovery.
3. Contact autocomplete model with deterministic loopback fixture.
4. Richer safe HTML reader policy and attachment type coverage.
5. Local notifications design, disabled until platform-specific validation exists.
6. Keyboard shortcut reference/help overlay.
7. Additional long localized text and accessibility API validation where platform support exists.
8. Packaging smoke tests in clean disposable environments.

### P2 — platform expansion

1. Real macOS runtime validation on physical or maintainer-controlled hardware.
2. Real Windows runtime validation on physical or maintainer-controlled hardware.
3. OS theme query, live IME, screen-reader/AT-SPI validation, native notifications, and installers per platform.
4. Signed release artifacts only after security gates pass.

## Competitor/reference boundary

The public independent Bloodmail project is a behavior/product reference only. Its repository was observed with `license: null` and no root license grant. Do **not** copy or derive its source, graphics, mascot, icons, branding, exact artwork, text, or assets. Use it only as a product benchmark and implement independent original work. See [`competitive-product-gap.md`](competitive-product-gap.md).

## Measurement discipline

- Never call X11 capture timing exact frame-present timing.
- Never benchmark while unrelated compiles/captures/drivers are running.
- Do not run normal physical UI drivers concurrently with performance measurement or soak; launch helpers may use `pkill` for `/tmp/bloodmail` processes.
- Keep raw CSVs/logs beside summary docs.
- Record binary SHA256, exact commit SHA, fixture scale, query, run count, host caveats, and whether a run was invalidated.
- If a measurement is noisy or concurrent work contaminated it, label it invalidated rather than hiding it.

## Git and publication discipline

- Use verified owner identity only: `yakushevhk` / Hermann Yakushev with verified owner email.
- Inspect `git config --show-origin` and verify author/committer before publication.
- Use the official GitHub integration or approved secret mechanism. Never paste, store, or commit raw tokens.
- Use normal fast-forward pushes to the agreed branch; no force-push, no history rewrite, no spoofed identity.
- Do not merge red CI or claim green CI from local tests alone. Record exact GitHub run id/SHA/status/conclusion/failed jobs.
- Detailed commits should include scope, rationale, tests, before/after, limitations, and evidence paths.

## Documentation map

- [`../README.md`](../README.md) — public overview, feature state, screenshots, validation snapshot
- [`installation.md`](installation.md) — supported platforms, build, portable package install
- [`development.md`](development.md) — exact development environment and commands
- [`architecture.md`](architecture.md) — application/provider/persistence architecture
- [`security.md`](security.md) — security and privacy boundary
- [`providers.md`](providers.md) — provider integration strategy
- [`performance.md`](performance.md) — benchmark rules and measured results
- [`screenshot-atlas.md`](screenshot-atlas.md) — visual evidence index
- [`competitive-product-gap.md`](competitive-product-gap.md) — independent product comparison and legal boundary
- [`release-checklist.md`](release-checklist.md) — required release-candidate gates
- [`troubleshooting.md`](troubleshooting.md) — user/developer troubleshooting
- [`../CHANGELOG.md`](../CHANGELOG.md) — public change history
- [`../AGENTS.md`](../AGENTS.md) — operational handoff notes for future coding agents
