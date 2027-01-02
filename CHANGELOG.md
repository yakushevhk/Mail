# Changelog

All notable changes to BloodMail are documented here. This project is pre-release; compatibility and security boundaries can change before a production release.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project intends to use [Semantic Versioning](https://semver.org/spec/v2.0.0.html) once production transport and platform validation are complete.

## [Unreleased]

### Added

- Deterministic local Calendar workspace with Day, Week, and Month modes.
- Calendar fixture event details, account filtering, compact event indicators, and keyboard navigation.
- Independent premium mailbox visual hierarchy with truthful label chips, compact responsive rows, and refined compose/navigation controls.
- Contextual Mail/Calendar workspace tabs, scoped calendar search, mobile workspace switching, and a mobile calendar mode toolbar.
- Desktop focus-reader mode with memo-safe geometry/state invalidation and compact titlebar actions that preserve search width at 1280 px.
- Product-quality native evidence matrix covering inbox, reader, compose, reply, forward, attachment preview/export, draft recovery, search, multi-select, folders, unread filtering, keyboard navigation, empty/loading/error states, and resizing.
- Realistic deterministic 100k/250k fixtures and exact paired performance measurement scripts.
- Renderer-floor control measurements and host-clear content-surface reuse validation.
- Loopback/mock transport contracts for strict endpoint validation, retry/deadline behavior, offline reconnect, operation idempotency, timeout-after-write reconciliation, fake credential custody, MIME parsing, and safe attachment handling.
- CalDAV-shaped deterministic loopback calendar contract with per-account fixture isolation, sync tokens, tombstones, validated event upsert/delete, exactly-once operation ledgers, offline token preservation, and timeout-after-write reconciliation.
- Installation, troubleshooting, release-checklist, packaging, security, performance, architecture, provider, and screenshot documentation.

### Fixed

- Realistic large-fixture reader selection now materializes the selected lazy message instead of leaving an empty reader.
- Narrow multi-select and action labels no longer clip or ellipsize essential actions.
- Recipient chips, search chips, Cyrillic/RTL text constraints, and narrow compose/search layouts are physically validated.
- Large-fixture unread badge calculation no longer scans the full corpus during repaints.
- Compact calendar controls and month event indicators no longer collapse into inaccessible one-character text.
- Focused custom rows and controls expose visible focus and keyboard activation behavior.

### Security

- Production Gmail/IMAP/SMTP/OAuth transport remains fail-closed pending independent TLS, cryptography, credential-storage, and supply-chain audits.
- Validation uses deterministic synthetic fixtures, `.invalid` loopback contracts, and local-only state transitions.
- No real accounts, credentials, user mail, external content fetch, live sends, competitor assets, or competitor source code are included.

## [0.1.0] - unreleased baseline

Initial public development baseline: native Blood desktop shell, offline deterministic mail model, responsive three-pane/compact layouts, local draft recovery, safe demo attachment handling, search/filtering, settings, and Linux validation evidence.
