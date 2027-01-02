# Release checklist

This checklist is append-only evidence for a release candidate. Do not claim a release is ready when a required row is blocked, untested, or red.

## Version and provenance

- [ ] Version selected in `package.blood` and release notes; pre-release suffix used until production readiness is proven.
- [ ] Exact source commit SHA recorded.
- [ ] Exact binary SHA256 recorded.
- [ ] Independent rebuild reproduces the same binary hash or the difference is explained byte-for-byte.
- [ ] Author and committer verified as the repository owner.
- [ ] Push is normal fast-forward; no history rewrite, force-push, or merge of red checks.

## Automated validation

- [ ] `BLOOD_CC=/usr/bin/clang-19 blood check` passes.
- [ ] `BLOOD_CC=/usr/bin/clang-19 blood lint` has zero findings.
- [ ] `BLOOD_CC=/usr/bin/clang-19 blood test` passes with exact count recorded.
- [ ] `BLOOD_CC=/usr/bin/clang-19 blood bench` passes with exact count recorded.
- [ ] `BLOOD_CC=/usr/bin/clang-19 blood build --release` passes.
- [ ] Exact GitHub CI run SHA/status/conclusion recorded; failed jobs, if any, are named.

## Product validation

- [ ] Real native captures at 320/480/768/1280/1920 in dark and light are present.
- [ ] Inbox, reader, compose, reply, forward, attachment preview/export, save draft, discard, search, multi-select, folders, unread, keyboard navigation, empty, loading, error, and resize journeys are exercised on the exact binary.
- [ ] No fake buttons or mock-only controls are presented as working.
- [ ] Focus visibility, keyboard activation, readable hierarchy, and responsive clipping are manually reviewed.
- [ ] Long localized text constraints are represented in fixtures.
- [ ] Any blocked accessibility/platform rows are called blocked, not passed.

## Performance and stress

- [ ] Realistic 100k and 250k positive-search input-to-visible paired runs use at least 20 pairs.
- [ ] Median/p95, raw CSV, binary hashes, host noise caveats, and exact query are recorded.
- [ ] Startup/first-content and RSS are measured on the same exact binary.
- [ ] A 60-minute active+idle memory/RSS soak is completed and its active memory drift is honestly disclosed.
- [ ] Renderer floor/control evidence is retained rather than claiming application latency proves compositor latency.
- [ ] No fake frame-present timing is used.

## Security and transport boundary

- [ ] Production Gmail/IMAP/SMTP/OAuth remains disabled unless the independent TLS/cryptography/credential audit is complete and explicitly approved.
- [ ] `.invalid` loopback contracts cover authentication, account isolation, retries, offline reconnect, duplicate operations, timeout-after-write reconciliation, and sync cursors/tokens.
- [ ] No real accounts, credentials, user mail, external content fetch, live sends, or outbound effects are used in validation.
- [ ] Certificate/hostname rules are fail-closed and documented.
- [ ] Local persistence recovery and permission/custody redaction tests pass.

## Package validation

- [ ] `scripts/package_release.sh` creates a portable archive from the exact validated binary.
- [ ] Archive checksum verifies before and after extraction.
- [ ] Extraction and user-local install are tested in a clean disposable directory.
- [ ] Installed binary checksum equals the validated binary checksum.
- [ ] Package contents contain no secrets, tokens, real user data, or competitor assets/code.

## Documentation

- [ ] README links installation, troubleshooting, security, architecture, performance, screenshots, changelog, and roadmap.
- [ ] Known limitations and blocked platforms are explicit.
- [ ] License file is present and correct.
- [ ] No competitor copyrighted source, graphics, mascot, logo, branding, icons, exact artwork, or redistribution is included.

## Release decision

- [ ] If every required row is green: the candidate may be proposed for human release review.
- [ ] If any row is blocked/red: publish evidence only as a development snapshot, not a production release.
