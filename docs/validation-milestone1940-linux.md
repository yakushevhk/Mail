# Linux validation — December 30 product/security milestone

This report covers the milestone that added deterministic loopback transport state machines, uncertain-delivery reconciliation, TLS-boundary documentation, source-index virtual projection, cancellation, reply-all recipient hygiene, account-scoped send reconciliation, and allocation-free large-corpus search.

Synthetic deterministic fixtures only. No real account, personal mail, credential, OAuth flow, public endpoint, network send, external HTML asset, merge, deploy, or paid runner was used.

## Exact application result

| Item | Value |
|---|---|
| Application-code commit | `e03cbf74eb025825128cb612a4b0562be00c6714` |
| Release binary SHA256 | `876347c5426f2587e2b1f3218855e489009a44385f91b15eee0ac4219eb0fb4e` |
| Release build | `BLOOD_CC=/usr/bin/clang-19 blood build --release --opt 3 --lto thin` |
| Exact application CI | [run 52806071942](https://github.com/yakushevhk/Mail/actions/runs/52806071942) — success |
| Local automated gate | `blood check` pass, `blood lint` 0 findings, `blood test` 155/155, `blood bench` 16/16, release build pass |
| Hosted automated gate | lint 0 findings, tests 155/155, benchmarks, release build |

The release binary was built twice locally with the same SHA256. The interactive evidence binary is the same release binary hash; earlier broad-matrix captures used debug builds from the immediately preceding application commits and are labeled as such below.

## Physical native validation

### Broad daily-use matrix — `cba9151`

The broad physical matrix before the final two performance/account-isolation commits reported **43 PASS / 0 FAIL / 0 BLOCKED** in [`../evidence/2026-12-30-milestone1940/native/CURRENT_TREE_MATRIX.md`](../evidence/2026-12-30-milestone1940/native/CURRENT_TREE_MATRIX.md). It covered:

- search → thread → reply/reply all/forward → validation → local mock send;
- draft save and process-restart recovery;
- archive/star/read/label actions and visible Undo;
- composer recipients, validation, synthetic attachment add/remove;
- attachment preview and explicit two-step export;
- account switching, unified inbox, and truthful Empty Fixture state;
- offline/failure/retry states without fake success;
- asynchronous loading state and real refresh cancellation;
- 50k continuous wheel scrolling and exact search/clear continuity;
- dark/light themes at 1280, 768, and exact 320 widths;
- settings surface and responsive geometry.

Recording: [`../evidence/2026-12-30-milestone1940/native/native-interaction-validation.mp4`](../evidence/2026-12-30-milestone1940/native/native-interaction-validation.mp4).

### Focused account-isolation matrix — `4ca5eb5`

The account-boundary change was physically retested in **9 PASS / 0 FAIL / 0 BLOCKED** at [`../evidence/2026-12-30-milestone1940/native/final-focused/FOCUSED_FINAL_MATRIX.md`](../evidence/2026-12-30-milestone1940/native/final-focused/FOCUSED_FINAL_MATRIX.md). Direct timed native input proved that a work-account queued send does not cross-submit while the personal account is active, then reconciles after switching back. The slower computer-tool attempt was harness timing, not an application failure.

### Exact final smoke — `e03cbf7`

The exact final release binary was physically smoke-tested in **5 PASS / 0 FAIL / 0 BLOCKED** at [`../evidence/2026-12-30-milestone1940/native/final-e03-smoke/FOCUSED_E03CBF7_SMOKE.md`](../evidence/2026-12-30-milestone1940/native/final-e03-smoke/FOCUSED_E03CBF7_SMOKE.md):

- stable exact binary hash before/after;
- 100k inbox load;
- mixed-case exact search at 100k;
- lazy body-fallback search at 100k;
- live refresh Cancel control.

Recording: [`../evidence/2026-12-30-milestone1940/native/final-e03-smoke/final-e03-smoke.mp4`](../evidence/2026-12-30-milestone1940/native/final-e03-smoke/final-e03-smoke.mp4).

## Required screenshot set

Real native application-window captures committed in this milestone:

| Requirement | Capture |
|---|---|
| Dark inbox | [`../evidence/2026-12-30-milestone1940/native/shots/001-dark-inbox.png`](../evidence/2026-12-30-milestone1940/native/shots/001-dark-inbox.png) |
| Light inbox | [`../evidence/2026-12-30-milestone1940/native/shots/017-light-inbox.png`](../evidence/2026-12-30-milestone1940/native/shots/017-light-inbox.png) |
| Composer | [`../evidence/2026-12-30-milestone1940/native/shots/003-reply-all.png`](../evidence/2026-12-30-milestone1940/native/shots/003-reply-all.png) |
| Narrow 320 | [`../evidence/2026-12-30-milestone1940/native/shots/032-dark-320-composer.png`](../evidence/2026-12-30-milestone1940/native/shots/032-dark-320-composer.png) |
| Error state | [`../evidence/2026-12-30-milestone1940/native/shots/020-failed-state.png`](../evidence/2026-12-30-milestone1940/native/shots/020-failed-state.png) |
| Settings | [`../evidence/2026-12-30-milestone1940/native/shots/016-settings-dark.png`](../evidence/2026-12-30-milestone1940/native/shots/016-settings-dark.png) |

Additional final-binary captures are under [`../evidence/2026-12-30-milestone1940/native/final-e03-smoke/shots/`](../evidence/2026-12-30-milestone1940/native/final-e03-smoke/shots/).

## Transport/security regression coverage

The full suite is 155 tests. It includes deterministic loopback contracts for:

- `.invalid` IMAP/SMTP/Gmail-HTTP-shaped endpoint identifiers with no sockets;
- ordered connect/authenticate/select/fetch validation;
- synthetic OAuth/token-placeholder state transitions without token material;
- UIDVALIDITY/checkpoint transitions, pagination, incremental fetch, duplicate suppression, and conflict accounting;
- reversible read/unread/star/unstar fixture events;
- offline retry/backoff/cancellation, timeout/crash/restart cursor preservation, and generation-invalidated UI cancellation;
- exactly-once loopback send ledgers, duplicate replay, and timeout-after-write uncertain delivery distinct from pre-write retry;
- draft generation/resumption reconciliation and process-restart recovery;
- multipart MIME, RFC2047/UTF-8/Cyrillic, malformed/corrupt input, quoted-printable/base64, large-input bounds;
- attachment path traversal/control rejection, deterministic naming, oversize metadata-only retention, and explicit verified export;
- account-scoped outgoing reconciliation with no cross-account submit;
- HTML plain-text/sanitized rendering policy with remote content blocked.

The read-only upstream TLS/crypto audit and production-enablement checklist are in [tls-boundary-audit.md](tls-boundary-audit.md) and [security.md](security.md). Real transport remains disabled.

A final-binary `strace` audit observed zero IPv4/IPv6 endpoint connection attempts; only local Unix desktop/X11 sockets appeared. See [`../evidence/2026-12-30-milestone1940/security/FINAL_NETWORK_AUDIT.md`](../evidence/2026-12-30-milestone1940/security/FINAL_NETWORK_AUDIT.md).


## Performance evidence summary

Exact final local `blood bench --samples 20` and hosted CI evidence:

- 100k exact typed update: local `19.423 ms median / 21.439 ms p95`; hosted exact CI `24.132 / 24.291 ms`
- 100k exact virtual search projection: local `19.085 / 20.097 ms`; hosted exact CI `23.909 / 25.193 ms`
- 100k broad typed prefix: local `3.815 / 4.062 ms`; hosted exact CI `3.952 / 4.040 ms`
- paired n=20 startup proxy: previous `28.0 ms median / 30.50 mean`, final `27.0 / 29.25 ms`; paired delta median `-1.0 ms`
- paired 1k RSS/PSS: `162870 -> 162578 KiB`, `91430.5 -> 90258.5 KiB`; threads `36` in both; idle CPU median `0.333%` in both
- concurrent 1803-second soaks: 50k RSS exactly flat at `184384 KiB`; 100k moved once by +120 KiB at 390 seconds then stayed exactly flat at `206692 KiB` for the final 1413 seconds; both held 36 threads and median post-warm CPU `0.233%`
- against prior exact baselines: 50k RSS down `31208 KiB` (14.5%), 100k RSS down `54236 KiB` (20.8%); both satisfy the milestone ceilings

The full raw measurements, caveats, and scripts are in [performance.md](performance.md).

## Honest BLOCKED / unsupported

- macOS runtime validation: **BLOCKED** — no real authorized macOS machine.
- Windows runtime validation: **BLOCKED** — no real authorized Windows machine.
- Live platform IME/Cyrillic committed text: **BLOCKED** in this Linux VNC harness; deterministic Unicode/preedit model tests exist, but platform IME is not claimed.
- Exact input→present latency decomposition: **BLOCKED** — the VNC/computer harness lacks correlated input/frame-present timestamps.
- Exact public render-node/allocation counters: **UNSUPPORTED** by Blood 0.0.26 public application diagnostics.
- OS theme query: **UNSUPPORTED** by Blood 0.0.26; System remains the documented Dark fallback.
- Symlink/file-type metadata inspection for export targets: **UNSUPPORTED** by Blood 0.0.26 `std.sys.Fs`; current defense is controlled deterministic naming, lexical traversal/control rejection, oversize blocking, and atomic verified writes. Production export requires a platform safe-file-handle or file-picker API.
