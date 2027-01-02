# Competitive product gap matrix

This matrix compares BloodMail with the publicly visible behavior and documentation of the independent Bloodmail project at [bloodmail.dipxsy.app](https://bloodmail.dipxsy.app/) and [DeepanshuMishraa/bloodmail](https://github.com/DeepanshuMishraa/bloodmail).

## Reference-use boundary

The reference repository currently has `license: null` on GitHub and no root license grant was found in the public materials reviewed for this matrix. It is therefore used only as a behavior and product benchmark. BloodMail must not copy or derive its source code, graphics, mascot, icons, branding, exact artwork, or other protected content. Screenshots or text from the reference are not redistributed in this repository; links are provided so reviewers can inspect the public source context themselves.

Reference performance numbers are **documented targets, not independently verified BloodMail results**. BloodMail claims only measurements reproduced in this repository and linked validation evidence.

## Product-shape observations from the public reference

The legally accessible public site and documentation show or describe these high-level product ideas:

- a native desktop shell rather than a webview wrapper
- a dark, low-noise mailbox workspace with a wide left navigation sidebar
- prominent local compose entry, mailbox navigation, unread counts, and compact rows
- top-level Mail and Calendar surfaces with account switching
- Google, Microsoft, Fastmail, Proton Bridge, generic IMAP/POP3, and SMTP positioning
- local/offline indexing, incremental sync, recovery, and pagination
- privacy-preserving remote-image defaults and tracking-pixel warnings
- local credential storage plus encrypted offline data claims
- calendar, invitations, contacts, notifications, scheduled send, and optional agent/AI integrations
- documented physical-test expectations for X11, AT-SPI/Orca, IME, resize, notifications, private profiles, and multi-account isolation
- documented resource targets including zero idle CPU, zero sustained idle memory growth, ordinary RSS of 3–4 MB, maximum RSS of 8 MB, active CPU around 2–3% of one logical core, package size at most 10 MB, and background indexing near 22 ms of work per second

These are product targets or vendor documentation claims. They are not copied implementation details and are not treated as verified facts about the reference binary.

## Gap matrix

| Area | Reference public behavior/docs | BloodMail actual status | Independent next slice |
| --- | --- | --- | --- |
| Native shell | Native desktop app across macOS, Windows, Linux | Native Blood shell runs and is physically validated on Linux; macOS/Windows unavailable in the current environment | Preserve Linux evidence; validate real macOS/Windows only when machines are available |
| Visual hierarchy | Dark low-noise workspace, strong sidebar, compact rows, top-level Mail/Calendar tabs | Neutral three-pane shell now has compose-forward sidebar navigation, stronger sender/subject hierarchy, truthful label chips, and top-level Mail/Calendar workspaces | Continue refining spacing, density, reader hierarchy, and responsive behavior through measured scoped iterations |
| Responsive layouts | Public docs exercise narrow and wide windows | Real captures at 320/390/480/768/1280/1440/1920 in both themes | Continue pixel audits and interaction proof after each redesign slice |
| Inbox list | Dense rows, category chips, sender avatars, page/count chrome | Continuous virtualized grouped list, avatars, unread/selection/star/attachment state, truthful Product/Operations chips, 100k/250k validation | Improve label layout/localization and row information density without fake category data |
| Reader | Expanded conversations, quoted text controls, original/simplified HTML options in reference docs | Plain safe text reader, conversation cards, reply/forward actions, attachment previews | Improve reading hierarchy and message-card spacing; keep safe HTML as an audited future slice |
| Composer | Floating/docked drafts, attachments, save/send menu in reference docs | Working synthetic composer with chips, attachments, validation, autosave, undo, discard confirmation | Polish visual hierarchy and attachment chips; no fake provider send claims |
| Calendar | Documented calendar sync, views, invitations, drag editing | Deterministic local fixture calendar implemented with day/week/month modes, event details, account isolation, compact month indicators, and keyboard navigation; CalDAV-shaped loopback transport contract now covers authentication, sync tokens, tombstones, idempotent upsert/delete, offline preservation, and timeout-after-write reconciliation; no visible-calendar sync integration or editing | Wire the loopback DAV contract into calendar sync state/conflict UX, then add invitations/recurrence and truthful local editing persistence |
| Accounts | Multiple real provider accounts, avatar picker, isolation, shortcuts | Synthetic unified/per-account scopes and fixture isolation, not real provider sign-in | Strengthen independent multi-account local model, shortcuts, isolation tests, and account picker |
| Gmail | Google OAuth and Gmail indexing described | Disabled; only deterministic Gmail-shaped loopback contracts | Implement loopback OAuth-shaped state machine and mock Gmail API contract before any external use |
| Microsoft/Outlook | Microsoft Graph described | Not implemented | Document provider boundary; no implementation before a local fake Graph contract exists |
| Fastmail | Fastmail sign-in described | Not implemented | Generic fake IMAP/SMTP first; provider-specific behavior later |
| Proton Bridge | Local Bridge IMAP/SMTP described | Not implemented | Loopback-only Bridge-shaped fixture can be designed after TLS trust audit |
| IMAP/POP3/SMTP | Provider setup described | Deterministic `.invalid` protocol state machines exist; no network transport | Build a strict local fake server fixture for MIME/UIDVALIDITY/reconnect/idempotency tests |
| MIME parsing | Production mail parsing implied | Bounded offline `.eml` parser with multipart/attachments/quoted-printable/base64 | Expand differential MIME fixtures and malicious-input tests |
| Sync recovery | UID/history checkpoints, batching, resume, duplicate handling described | Deterministic checkpoint/reconnect/duplicate ledgers in mock contracts | Move contract tests onto loopback byte-level fake server; preserve crash/recovery evidence |
| Offline search | Local indexed search described | Exact incremental local search over synthetic corpora; 100k/250k measurements published | Preserve correctness while reducing render latency; expand realistic body indexing gaps |
| Remote content | Remote images off/tracking-pixel protection described | No remote fetches at all; truthful “remote images blocked” copy | Implement safe HTML/remote-resource policy model locally before any network fetch |
| Attachments | Download/cache/preview/send behavior described | Synthetic/imported local attachment previews and confirmed export | Improve previews and failure recovery; fake transport attachment transfer later |
| Scheduled send/follow-up | Documented in reference ecosystem | Not implemented | Local outbox scheduling model with deterministic clock first |
| Notifications | Background/native notification behavior described | Not implemented | Platform capability matrix first; no fake notification claims |
| Encrypted local storage | OS credential vault and encrypted cache described | No real credential or encrypted cache implementation | Threat model and audited primitive review before implementation; do not invent custom crypto |
| TLS/crypto | HTTPS/encrypted protocols described | Production TLS intentionally fail-closed because upstream crypto/TLS is unaudited | Independent audit matrix, certificate/hostname negative tests, then loopback TLS only |
| AI/MCP/agents | Optional user-permissioned integrations described | Not implemented | Explicit permission model and local fake agent fixture only; no external data sharing |
| Accessibility | Orca/AT-SPI physical checks documented | Semantic accessibility tree and focus/keyboard tests exist; upstream Linux AT-SPI bridge is disabled | Reproduce local semantics; separately document upstream AT-SPI blocker until fixed |
| IME | XIM/CJK checks documented | Composer data-path tests exist; live platform IME unproven in validation VM | Isolate XIM host gap and validate only when a working IME environment exists |
| Resource targets | 3–4 MB ordinary RSS, 8 MB peak, 0% idle CPU, 2–3% active CPU, <=10 MB package target | Actual Linux RSS is far above those targets at large synthetic corpora; idle CPU median is measured 0% in soak; exact binary size/RSS published | Report honest deltas; reduce memory without hiding allocator/runtime baseline |
| Background indexing | 22 ms/sec target described | No real background provider indexing | Measure deterministic local indexer budget when implemented; do not claim target parity |

## Immediate independent implementation priorities

1. Finish the current measured Linux renderer/content-surface regression fix and preserve 100k/250k correctness, soak, CI, and physical evidence.
2. Redesign the mailbox shell in scoped iterations using the reference only as a high-level product benchmark: calmer navigation, stronger sender/subject hierarchy, clearer reading pane, better compose entry, responsive behavior, and accessible keyboard/focus states.
3. Wire the implemented loopback-only DAV contract into deterministic calendar synchronization state, recurrence/invitation fixtures, and recovery cases before any provider transport work.
4. Broaden the loopback-only fake IMAP/SMTP/DAV/OAuth validation harness with stricter malformed-response, reconnect, duplicate, checkpoint, and idempotency cases.
5. Audit TLS/certificate/hostname/key-storage boundaries before enabling even loopback TLS. Production external access remains disabled until independently audited and explicitly authorized.
6. Produce release-oriented documentation and packaging only after measured quality gates pass; never claim real account readiness while transport remains fail-closed.

## Non-goals for the redesign

- no copied reference source, mascot, logo, proprietary icons, exact artwork, or branding
- no real accounts, credentials, user mail, live sends, or external side effects without explicit authorization
- no fake buttons or claims that mock-only behavior is production-ready
- no custom cryptography or TLS verification bypass
- no performance claims based on the reference project's targets without independent measurement
