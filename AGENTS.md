# BloodMail agent notes

These notes are for future coding agents and maintainers. They are operational guidance, not a substitute for the detailed docs in `docs/`.

## Non-negotiable safety rules

- Do not connect real Gmail/IMAP/SMTP/OAuth accounts.
- Do not send real messages.
- Do not use real credentials, personal mailbox data, or external user content in fixtures.
- Do not fetch remote images/content in the demo.
- Do not write custom cryptography.
- Do not weaken TLS, hostname, certificate, credential, or transport validation to make tests pass.
- The independent public Bloodmail project is a product/behavior reference only. Its license was observed as unclear; never copy or derive its code, assets, branding, icons, mascot, artwork, or text.
- Never paste, save, log, or commit raw tokens. Use the official integration or approved secret mechanism only. If a token appears in chat, treat it as compromised and tell the owner to revoke it.

## Repository shape

- `ui_shell.blood` — main application UI/state wiring; large file, prefer targeted minimal edits.
- `model.blood` — mail-domain types/search/model helpers.
- `mock_provider.blood` — deterministic fixtures/projections.
- `provider.blood` — fail-closed transport boundary and loopback state machines.
- `mime_ingest.blood` — bounded local `.eml` parser/sanitizer.
- `persistence.blood` — versioned local prefs/draft state, atomic writes, backup recovery.
- `main.blood` — native entry point.
- `scripts/` — measurement, capture, packaging, and validation utilities.
- `docs/` — public architecture, security, validation, roadmap, and release docs.
- `evidence/` — immutable raw screenshots/logs/CSVs for specific validation rounds.

## Required validation commands

Use the exact compiler override on Linux:

```sh
BLOOD_CC=/usr/bin/clang-19 blood check
BLOOD_CC=/usr/bin/clang-19 blood lint
BLOOD_CC=/usr/bin/clang-19 blood test
BLOOD_CC=/usr/bin/clang-19 blood bench
BLOOD_CC=/usr/bin/clang-19 blood build --release -o /tmp/bloodmail
```

`blood test --filter` is not the filtering flag. Use `-k` with one substring at a time.

After changing behavior, record exact test counts and binary SHA256:

```sh
sha256sum /tmp/bloodmail
```

## Blood language/toolkit gotchas

- Ownership is explicit. Use `.clone()` when retaining strings/structs; do not rely on implicit copies.
- Leading enum/optional literals often need explicit types in ambiguous positions, for example `Option<ui.Color>.Some(...)`.
- `v.begin_memo(key, stamp)` must include every input/action payload that affects the memoized region.
- Key precedence is focused input/field keys, then `v.key`, then toolkit built-ins. Linux/Windows map Ctrl to the toolkit Cmd modifier.
- `w.step_with` may be needed after a headless input message before newly-created key bindings exist.
- Do not fake frame-present timing. `wgpuSurfacePresent` completion and X11 captures are upper-bound observability proxies on the validation host.
- The Linux validation host often uses software rendering; large rounded-rectangle fragment passes can dominate present duration.
- Linux/Windows opaque host clear colors matter. See `docs/validation-render-floor-jan02-linux.md` before changing pane fills or clear behavior.
- AT-SPI is off by default in the Linux toolkit; internal accessibility tests are not external screen-reader proof.

## Native GUI driving gotchas

- The VNC desktop can have a physical/logical coordinate mismatch. `wmctrl`/`xdotool` geometry may be physical pixels while automation screenshots are scaled.
- BloodMail input/repaint can lag about a second; wait after input before capturing.
- Unicode typing through `xdotool` can corrupt text if sent too fast; use a slow cadence.
- Prefer keyboard-driven deterministic workflows when physical click coordinates are unreliable.
- Do not run normal physical matrix drivers concurrently with performance measurement or soak. Launch helpers may use `pkill` for `/tmp/bloodmail` processes.
- Isolated Xvfb captures are acceptable only when documented as isolated-harness evidence; they are not the same as user-visible desktop proof.

## Measurement discipline

- Use paired runs and preserve raw CSVs.
- Record commit SHA, binary SHA256, fixture scale, query, run count, host conditions, and invalidated runs.
- Never benchmark while compiling, capturing screenshots, or running unrelated heavy jobs.
- A noisy run may be retained as evidence only when clearly labeled invalidated/noisy.
- Do not transfer old physical-matrix or soak results forward as if they were run on a later binary.
- Treat competitor performance numbers as unverified goals unless independently reproduced under lawful conditions.

## Git discipline

Before pushing:

1. Inspect `git config --show-origin --list`.
2. Verify author and committer on the actual commits.
3. Verify the authenticated pusher through the official integration.
4. Use normal fast-forward push only.
5. After push, query GitHub for actual remote SHA, author, committer, CI run id/SHA/status/conclusion, and failed jobs.
6. Never force-push, rewrite history, spoof identity, or merge red CI.

The git wrapper may reject `git commit -F`; use repeated `-m` arguments. Do not bypass the wrapper or alter configured identity.

## Documentation expectations

When changing product behavior, update the docs that a public user would reasonably consult:

- `README.md` for visible feature state and validation snapshot
- `docs/project-status.md` for done/todo/handoff truth
- `docs/performance.md` for measurements
- `docs/screenshot-atlas.md` for visual evidence
- `docs/security.md` or `docs/tls-boundary-audit.md` for transport/security changes
- `CHANGELOG.md` for user-visible changes
- validation report under `docs/` plus raw evidence under `evidence/` for substantial milestones

Do not create marketing claims that are not backed by exact evidence. Say “blocked” or “not validated” when that is the truth.
