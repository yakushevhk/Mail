# Linux validation — January 2 UX, keyboard, accessibility, and performance preservation

**Exact application commit:** `53f278231fc8ed9b087dd06c6531964e84c16fa8`  
**Evidence/documentation commit:** the final PR head containing this file; a commit cannot embed its own hash.  
**Exact tested binary SHA-256:** `44504dd945cc819f8ba461956610cbf251e7647b1b6fd8dd3d7ee0c4cdbacdad`  
**Environment:** Linux X11/VNC session VM, Blood `0.0.26`, Clang 19, deterministic synthetic fixtures only.

This round did not connect Gmail, IMAP, SMTP, OAuth, or any mail endpoint. No real account, credential, key, certificate, user mail, production setting, paid runner, external transfer, merge, or deployment was used.

## Verdict summary

| Area | Verdict | Exact result |
|---|---|---|
| Automated correctness | **PASS** | `blood check` pass, `blood lint` 0 findings, `blood test` 199/199, `blood bench` 29/29 entry points, release build pass; repeated exact-source release build reproduced identical binary SHA256 |
| Exact application CI | **PASS** | [run 53282026647](https://github.com/yakushevhk/Mail/actions/runs/53282026647), commit `53f2782`, success; 199/199 tests and 29 benches in the exact hosted log |
| Compact multi-select actions | **PASS** | 1280 px middle-pane and 320 px single-pane captures show complete Archive/Read/Star/Trash/Clear labels without overlap or cropping |
| Keyboard focus/activation | **PASS** | custom controls/rows have visible focus geometry; Enter and Space activate the focused thread row in multi-pane layout |
| Accessible names/state | **PASS with platform caveat** | rows expose selection/expansion state and full sender/subject or mailbox/unread-count names at the UI semantic layer; external AT-SPI inspection remains unavailable |
| Message hierarchy | **PASS** | passive empty "No attachments" reader chrome is removed; real attachment sections remain intact |
| First observable content | **PASS with noise caveat** | exact-final paired n=30 medians `268.035→266.292`, `306.770→292.182`, `329.514→335.631 ms` at 1k/50k/100k; wall deltas are within large retained X11 noise and content CPU/RSS medians remain equivalent |
| Realistic input-to-visible latency | **PASS** | paired realistic mixed Unicode/multi-account 100k warm final-byte median `88.561→68.613 ms`; direct-XCB upper bound, not frame-present |
| Broad/warm search latency | **PASS** | exact hosted broad p95 `418931 ns` versus `<=940287 ns`; warm incremental p95 `29182 ns` versus `<=7.98 ms`; exact-final sustained local p95 values were `666795/47039 ns` |
| Required shell startup/RSS regression | **PASS for preservation/RSS** | paired n=30 current RSS medians `162774/172254/181284 KiB` below `164668/173848/183316 KiB`; shell startup medians `31/34/31 ms` versus baseline `34/31/32 ms`, with noisy paired deltas `-1.5/+0.5/-1 ms` and visibility not frame-present |
| Native physical matrix | **PASS with 3 platform-harness BLOCKED rows** | 119 PASS / 0 FAIL / 3 BLOCKED across 122 rows; 16/16 driver stages rc=0; blocked rows never counted as passes |
| Production Gmail/IMAP/OAuth transport | **BLOCKED** | reviewed/audited mail-grade TLS assurance remains unavailable; transport stays fail-closed |

## Application changes measured here

After exact prior validation binary `/tmp/bloodmail-jan02-current` (`bfe2c74162372fd41d19bea392dc11f2a67a5e93c6bc7923189d1bd68a71bc79`):

1. `fbeae0494a06becac711d8a9477abd4525d05164` — compact bulk actions choose stacked layout from the actual thread-pane width; custom controls and rows gain focus geometry; multi-pane Enter preserves focused-control activation; folder/account/unified/thread rows expose selection/expansion state and explicit accessible names.
2. `85316fb9ab7bef3241e963a6aae573d6719c5b62` — empty reader attachment chrome is omitted while real attachment sections remain unchanged, reducing passive visual noise and a small amount of first-frame scene work.
3. `29fa730d724f02e5049aa312ed9bf75964dfd545` — thread accessible names use the full model subject rather than ellipsized visual copy, with a headless semantic-tree regression covering full thread/mailbox names, selection, checked state, and folder expansion.
4. `53f278231fc8ed9b087dd06c6531964e84c16fa8` — narrow empty-account explanatory copy wraps across two intentional lines instead of clipping at the 320 px window edge, and failure/auth banner copy is concise enough to coexist with the Reconnect action in the narrow middle pane.

No startup timing is faked. Deliberate scene-affecting changes are limited to removal of real empty attachment chrome, compact/focus layout semantics, and truthful narrow empty/error copy layout; visible state remains correct and complete.

## First-visible-content measurements

The committed direct-XCB harness alternated exact prior and exact current binaries for 30 paired runs at each fixture scale. It measures observable bright content in the conversation-list region, not compositor frame-present timing. Final raw per-run sequences are retained in `startup-events-final-*` evidence because this host has large scheduler noise; superseded pre-full-subject isolation runs are archived separately and are not used for the verdict.

| Fixture | Baseline median/mean | Current median/mean | Median reduction | Paired ratio median/mean | Improved pairs |
|---:|---:|---:|---:|---:|---:|
| 1k | 268.035 / 272.582 ms | 266.292 / 281.230 ms | 0.65% | -3.45 / -4.47% | 12/30 |
| 50k | 306.770 / 304.879 ms | 292.182 / 304.463 ms | 4.76% | 4.51 / -1.40% | 17/30 |
| 100k | 329.514 / 354.916 ms | 335.631 / 351.346 ms | -1.86% | 1.15 / -1.00% | 16/30 |

The distributions remain noisy rather than a clean regression or improvement: 1k and 50k medians improve while their means are effectively flat or slightly worse, and the 100k median differs by only `6.117 ms` in the opposite direction while its mean improves. Content user-CPU medians are equivalent (`40.5→40.0`, `42.0→42.5`, `47.0→47.0 ticks` at 1k/50k/100k); content RSS medians are slightly favorable (`162748→162650`, `171728→171688`, `180918→180852 KiB`). Major faults remain zero except one 100k current-run fault (mean `0.033`). Raw positive and negative outliers are retained. This supports preservation within measurement noise rather than a new startup-performance claim.

## Search/input latency

Exact hosted CI for `53f2782` reports:

| Benchmark | Median | p95 | Ceiling | Verdict |
|---|---:|---:|---:|---|
| broad scaled-prefix cold update 100k | 401037 ns | 418931 ns | 940287 ns | PASS |
| realistic incremental update 100k | 22506 ns | 29182 ns | 7980000 ns | PASS |

The exact-final sustained local probes also passed with broad p95 `666795 ns` (n=120) and warm incremental p95 `47039 ns` (n=60). Exact hosted CI independently passed all 29 benchmark entry points.

The direct-XCB input harness types real X11 keystrokes into a realistic mixed Unicode/multi-account 100k fixture. Thirty warm final-byte samples per build measure the final byte of positive query `owner-99998` until the list-region hash changes:

| Measurement | Baseline | Current | Result |
|---|---:|---:|---:|
| warm final-byte median | 88.561 ms | 68.613 ms | 19.948 ms lower in this paired sequence |
| warm final-byte mean / min / max | 93.666 / 59.948 / 173.161 ms | 73.766 / 58.085 / 127.553 ms | high variance retained; medians/means favorable |
| no-input capture-control median | 2.349 ms list / 3.173 ms search | 1.812 ms list / 2.180 ms search | observer cost/noise quantified, not subtracted |

The absolute values are higher than the prior exact `58.365 ms` best-sequence measurement because this host sequence is noisier; the same-sequence baseline is also higher (`88.561 ms`). The honest claim is favorable relative preservation/improvement within retained noise, not a new absolute latency floor. Exact frame-present timing remains unavailable; these are X11 observable-capture upper bounds.

## UX and accessibility implementation evidence

The exact-native before/after capture atlas covers 320/390/768/1280/1440/1920 px in dark and light themes. The 320/390/768 px dark+light pairs are byte-identical. Desktop 1280/1440/1920 px pairs differ only in the intentional reader hierarchy/reflow region (about 4.52–4.91% of pixels, bounded around the former empty attachment line and conversation position); no unrelated pixel differences were introduced. Fresh interaction captures prove:

- compact multi-select bulk actions use the readable stacked layout in the narrow middle pane and at 320 px;
- Archive, Read, Star, Trash, and Clear are complete rather than `Ar...`, `R...`, `Tr...`, or `Cl...`;
- Tab focus is visible on custom actions and thread rows;
- Enter and Space activate the focused thread row in multi-pane layout;
- reply, reply-all, forward, draft save/resume/local send, undo/archive/trash, account switching, empty/error/offline states, settings, search, and virtual scrolling remain physically usable;
- compose/search remain responsive across 320–1920 px without overlapping primary controls.
- the 320 px empty-account explanation wraps completely inside the window, while concise failure/auth banner copy avoids cramped wrapping beside Reconnect.

Accessibility evidence includes a headless Blood semantic-tree regression plus native keyboard/focus proof. Thread row names preserve full sender/subject and read/checked state even when visual text is ellipsized; folder/account names include exact unread counts and selection state; folder section state exposes `expanded`. External AT-SPI tree inspection is still not available in this X11/VNC harness, so screen-reader interoperability is not claimed.

## Shell startup and resident memory

The required paired shell harness alternated exact baseline/current processes for 30 runs at each scale. It measures process start to window visibility, not first paint or compositor present; visibility precedes much of the GPU/font/render work, so the wall values are useful only as a noisy regression check.

| Fixture | Baseline startup median/mean | Current startup median/mean | Paired delta median/mean | Current RSS median | RSS ceiling | Verdict |
|---:|---:|---:|---:|---:|---:|---|
| 1k | 34.0 / 35.467 ms | 31.0 / 34.133 ms | -1.5 / -1.333 ms | 162774 KiB | 164668 KiB | PASS |
| 50k | 31.0 / 34.233 ms | 34.0 / 36.967 ms | +0.5 / +2.733 ms | 172254 KiB | 173848 KiB | PASS |
| 100k | 32.0 / 34.800 ms | 31.0 / 31.933 ms | -1.0 / -2.867 ms | 181284 KiB | 183316 KiB | PASS |

Threads remain constant at 36/38/38 and idle CPU medians are 0.000%. The one 1k current idle-CPU mean of 0.011% comes from a single 0.333% sample and is retained in raw CSV form.

A repeated release build after the physical matrix produced `/tmp/bloodmail-jan02-ux-final-check` with identical SHA256 `44504dd945cc819f8ba461956610cbf251e7647b1b6fd8dd3d7ee0c4cdbacdad`; the comparison is archived in [`../evidence/2027-01-02-ux-accessibility/perf/final-binary-hash-check.txt`](../evidence/2027-01-02-ux-accessibility/perf/final-binary-hash-check.txt).

## Native physical matrix

Exact-final result: **119 PASS / 0 FAIL / 3 BLOCKED across 122 rows**. Sixteen of sixteen physical driver stages exited `rc=0`; 109 fresh interaction captures were produced, and 134 matrix PNG references resolve to 119 unique files with zero missing. Full row evidence is in [`../evidence/2027-01-02-ux-accessibility/native/physical/matrix.md`](../evidence/2027-01-02-ux-accessibility/native/physical/matrix.md); raw driver output is [`../evidence/2027-01-02-ux-accessibility/native/evidence/physical-run.log`](../evidence/2027-01-02-ux-accessibility/native/evidence/physical-run.log).

The three BLOCKED rows remain external AT-SPI tree inspection, exact input-to-present timing, and OS theme query. They are platform/harness limitations and are not counted as passes.

## TLS/security status

Production transport remains fail-closed. This round did not add TLS or weaken the prior audit. No custom crypto, certificate-verification bypass, real Gmail/IMAP/SMTP/OAuth endpoint, credential, account, user mail, delivery, deploy, merge, or external transfer was used. Exact requirements remain in [`transport-readiness-dec31.md`](transport-readiness-dec31.md) and [`tls-boundary-audit.md`](tls-boundary-audit.md).

## Honest limitations

- first-content and input latency are X11 observable-capture upper bounds, not compositor frame-present timing;
- first-content deltas are near or inside retained host noise; this round claims preservation, not a new startup improvement;
- exact input-to-present timing remains unsupported without correlated input/frame-present timestamps;
- external AT-SPI tree inspection is unavailable, so accessibility is verified at the UI semantic/source layer and by visible keyboard focus rather than a real screen reader;
- macOS/Windows runtime validation remains blocked without real authorized machines;
- live platform IME/Cyrillic committed input remains blocked in this Linux VNC harness;
- OS theme query is unsupported in Blood 0.0.26;
- real Gmail/IMAP/SMTP/OAuth/network/send remain disabled pending independent audited TLS/crypto evidence.
