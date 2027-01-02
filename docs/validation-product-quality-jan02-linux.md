# Linux validation — January 2 product quality, capacity latency, and transport boundary

**Exact application commit:** `6a5d367d118722f202e7e3777a875b5d8c7444e8`  
**Evidence/documentation commit:** the final PR head containing this file; a commit cannot embed its own hash.  
**Exact tested binary:** `/tmp/bloodmail-pq-final10`  
**Exact tested binary SHA-256:** `d7652e352a7d6b65e0d8cbad9d3afe798a7fc0bbff38b299a2593ddc8b09615b`  
**Paired realistic-reader baseline:** exact commit `0bbc59dc57f099607ba59c805f3012bcb4fd316b`, binary SHA-256 `3ddafcdcc5a9bb83bb8396f01421b148c754c5591febd2cb2510a54b8610e041`  
**Environment:** Linux X11/VNC session VM, Blood `0.0.26 (#9278c48e, store vintage #33f2e756)`, Clang 19, deterministic synthetic fixtures only.

This round did not connect Gmail, IMAP, SMTP, OAuth, or any mail endpoint. No real account, credential, key, certificate, user mail, production setting, paid runner, external transfer, merge, or deployment was used.

## Verdict summary

| Area | Verdict | Exact result |
|---|---|---|
| Automated correctness | **PASS** | `blood check` pass, `blood lint` 0 findings, `blood test` 208/208, `blood bench` 31/31 entry points, release build pass |
| Exact application CI | **PASS** | [run 53317222986](https://github.com/yakushevhk/Mail/actions/runs/53317222986), commit `6a5d367`, success; 208/208 tests and 31 benches in the exact hosted log |
| Binary reproducibility | **PASS** | independent rebuild `/tmp/bloodmail-pq-final10-check` has identical SHA-256 `d7652e352a7d6b65e0d8cbad9d3afe798a7fc0bbff38b299a2593ddc8b09615b` |
| Realistic lazy reader correctness | **PASS** | realistic `real-thr-*` selection now derives subject/snippet/participants/timestamp/mailbox/starred state from the resident projection and generates only body/attachment representations lazily; before capture showed a selected row with `No conversation selected` |
| Product visual polish | **PASS on Linux evidence** | static atlas and physical workflows show controlled density, hierarchy, recipient chips, search chips, focus, draft state, and footer copy at the validated widths |
| Responsive static atlas | **PASS with capture caveat** | exact final10 windows captured at 320/390/480/768/1280/1440/1920 in dark and light; because static capture uses the unchanged resident mock corpus, all 14 static PNGs are byte-identical to the final8 atlas |
| 100k time-to-visible search | **MISS / marginal** | paired n=20 final10 median/p95 `48.982/63.815 ms`; median passes 60 ms but p95 misses by `3.815 ms`; upper-bound X11 capture rather than exact frame-present |
| 250k time-to-visible search | **PASS as upper-bound proxy** | paired n=20 final10 median/p95 `43.013/57.012 ms`; p95 below 60 ms, upper-bound X11 capture rather than exact frame-present |
| 100k present latency | **PASS as proxy** | final10 input-to-present-end median/p95 `37.985/48.126 ms`; start median/p95 `2.176/3.942 ms`; not compositor scanout |
| 250k present latency | **MISS / marginal** | final10 input-to-present-end median/p95 `41.834/65.423 ms`; median passes 60 ms but p95 misses by `5.423 ms`; not compositor scanout |
| Startup paired n=20 | **MEASURED / no improvement claim** | final10 window visibility median/p95 `23.343/29.354 ms` at 100k and `25.029/60.476 ms` at 250k; first-content median/p95 `250.837/313.530 ms` and `278.829/469.395 ms` |
| Startup/RSS paired n=20 | **MEASURED with explicit reader-rendering cost** | final RSS medians `198906/252334 KiB` at 100k/250k; paired median increases `+3310/+3392 KiB` over final8 after rendering the previously missing realistic reader |
| Native physical matrix | **PASS with 4 blocked platform rows** | 127 PASS / 0 FAIL / 4 BLOCKED across 131 rows; all 19 final10 driver stages rc=0; 154 PNG references resolve with zero missing and zero invalid black captures |
| 60-minute memory/RSS soak | **MIXED / no unbounded growth observed** | exact final10 concurrent realistic100k/250k soak completed 60 minutes; idle RSS was exactly flat at 203072/259376 KiB for the full 30-minute idle half with constant 38 threads and median 0.000% CPU, while active-phase post-warm drift was +1288/+4652 KiB (last-10-minute active drift only +196/+248 KiB) |
| Production Gmail/IMAP/OAuth transport | **BLOCKED** | reviewed/audited mail-grade TLS assurance remains unavailable; transport stays fail-closed |

## Application changes measured here

After prior exact evidence head `b01f418391bae2c5204e33a1743ec8cc42774a44`:

1. `1962114` — dense row snippet slack, bounded wrapping recipient chips, bounded search filter chips, 250k fixture scales, and stricter endpoint-hostname shapes.
2. `ae429b0` — explicit composer draft status instead of transient autosave noise, stricter resolver-dependent hostname rejection, persistent-XTest measurement injection, wgpu-present tracing, and X11 Present listener/self-test harnesses.
3. `e20d03c` — thread-projection count metadata replaces repeated full-corpus visible/unread heading scans.
4. `ca60b84` — folder/account/unified unread badges are fused into one corpus pass and cached in `AppState` behind explicit mail-data revision/account-shape keys.
5. `0bbc59d` — deterministic-fixture disclosure moves from the scrollable account list into the fixed sidebar footer; narrow copy uses deliberate non-overlapping lines and account rows are compacted without removing two-line identity.
6. `fdc8ec6` / `6a5d367` — realistic `real-thr-*` conversations no longer leave the reader empty: the resident heterogeneous thread projection is the single source for subject/snippet/participant metadata, while body and attachment representations are generated only when the conversation is opened or mutated.

No timing is faked. X11 pixel capture, `wgpuSurfacePresent`, and X11 Present events are labeled separately; none is represented as exact compositor scanout unless the server actually proves that signal.

## Search time-to-visible results

The paired harness alternated final8/final10 processes for 20 runs per scale. It uses realistic mixed multi-account/Unicode fixtures, types a positive owner query through real X11 key events, waits 900 ms after prefix setup so prefix frames do not overlap the measured final byte, and measures direct-XCB list-region pixel change. All 40/40 rows per scale produced a visible change.

| Fixture | Baseline median/p95 | Final10 median/p95 | Paired median/mean delta | Target verdict |
|---:|---:|---:|---:|---|
| realistic 100k, `owner-99998` | 46.980 / 65.991 ms | 48.982 / 63.815 ms | +0.707 / +0.021 ms | **MISS** p95 by 3.815 ms; median passes |
| realistic 250k, `owner-249998` | 44.874 / 69.518 ms | 43.013 / 57.012 ms | -4.759 / -4.617 ms | **PASS** p95 <=60 ms |

Exact hosted benchmark evidence is consistent with indexed-search scaling: realistic typed final update p95 is `14427 ns` at 100k and `31078 ns` at 250k, with peak RSS `52.2/122.2 MiB`. Hosted broad scaled-prefix p95 is `663686 ns`; hosted realistic incremental update p95 is `30411 ns`.

The correct realistic reader is more expensive than the final8 state because final8 often rendered an empty reader after selecting realistic rows. The final10 measurements therefore compare a correct product surface against an incorrect lighter baseline. The 100k p95 miss is narrow but not hidden; the X11 capture itself costs roughly 1–3 ms and cannot prove scanout.

## Present/frame latency results

The LD_PRELOAD tracer measures time from measured input injection to `wgpuSurfacePresent` call start/end plus present-call duration. Present completion is still before compositor/display delivery, not exact scanout.

| Fixture/build | input→present start median/p95 | input→present end median/p95 | present duration median/p95 |
|---|---:|---:|---:|
| 100k final8 | 2.136 / 5.079 ms | 37.607 / 49.689 ms | 35.623 / 45.412 ms |
| 100k final10 | 2.176 / 3.942 ms | 37.985 / 48.126 ms | 35.863 / 45.900 ms |
| 250k final8 | 2.003 / 3.629 ms | 37.666 / 49.620 ms | 35.642 / 46.387 ms |
| 250k final10 | 2.360 / 6.147 ms | 41.834 / 65.423 ms | 39.031 / 63.400 ms |

The dominant remaining latency is software-rendered frame presentation rather than corpus scan size. Input-to-present-start remains small at both scales, while present duration dominates. The 250k final10 p95 regression is disclosed rather than averaged away.

## Startup, first content, and RSS

The paired startup harness alternated exact binaries for 20 runs at realistic100k/250k. Window visibility is process-start to mapped window, while first content is direct-XCB observable bright content in the list region. Neither is exact compositor frame-present timing.

| Fixture/build | window median/p95 | first content median/p95 | final RSS median/p95 |
|---|---:|---:|---:|
| 100k final8 | 25.303 / 34.199 ms | 238.973 / 273.292 ms | 195536 / 195816 KiB |
| 100k final10 | 23.343 / 29.354 ms | 250.837 / 313.530 ms | 198906 / 199120 KiB |
| 250k final8 | 26.633 / 58.240 ms | 271.817 / 405.173 ms | 248934 / 249304 KiB |
| 250k final10 | 25.029 / 60.476 ms | 278.829 / 469.395 ms | 252334 / 252620 KiB |

Paired final10−final8 deltas:

| Fixture | window median/mean delta | first-content median/mean delta | final RSS median/mean delta |
|---:|---:|---:|---:|
| 100k | -1.946 / -1.967 ms | +8.343 / +14.724 ms | +3310 / +3314.6 KiB |
| 250k | -1.415 / -0.606 ms | +0.006 / +10.356 ms | +3392 / +3401.8 KiB |

Major faults are zero in all summarized startup rows and thread count remains constant at 38 after content. The RSS increase is an explicit cost of rendering the correct realistic reader and associated text/resources; the exact cause is not independently proven beyond that correlation and is not overstated.

A repeated release build produced `/tmp/bloodmail-pq-final10-check` with identical SHA256 `d7652e352a7d6b65e0d8cbad9d3afe798a7fc0bbff38b299a2593ddc8b09615b`; the comparison is archived in [`../evidence/2027-01-02-product-quality/perf/final10-binary-hash-check.txt`](../evidence/2027-01-02-product-quality/perf/final10-binary-hash-check.txt).

## Product-quality visual evidence

Fresh exact final10 static captures cover 320/390/480/768/1280/1440/1920 px in dark and light. At 320/480 the phone layout is clean: search, section headers, sender/subject/snippet hierarchy, timestamps, and bottom navigation fit without horizontal clipping; long content is ellipsized intentionally. At 768+ the desktop/split layouts show consistent density, alignment, folder/account badges, reader hierarchy, and footer copy.

Static capture uses the unchanged resident mock corpus, so all 14 final10 width/theme PNGs are byte-identical to final8. That identity is archived in `native/evidence/static-final8-final10-compare.txt` and is not represented as new visual improvement. The realistic reader proof is interaction evidence instead:

- before: `native/evidence/realistic100k-keyboard-selection-empty-reader.png` shows a selected realistic row while the reader says `No conversation selected`;
- after: `native/shots/realistic-100k-positive-search.png` and `native/shots/realistic-250k-positive-search.png` are final10 physical captures after typing positive owner queries and selecting visible results.

Additional 100% interaction crops prove bounded recipient chips (`crop-recipient-overflow-320-100.png`), controlled long mixed-script search text (`crop-long-search-768-100.png`), the realistic-250k positive result row (`crop-realistic-250k-search-100.png`), and the corrected realistic-250k reader content at 100% scale (`crop-realistic-250k-reader-after-100.png`) without relying on scaled full-window review.

The final10 physical matrix contains **127 PASS / 0 FAIL / 4 BLOCKED across 131 rows**. All 19 driver stages completed with `rc=0`; manual inspection then caught two coordinate-only harness defects (Trash row and resumed-draft Edit button), those drivers were corrected and rerun successfully, and the invalid intermediate captures were overwritten. `native/evidence/matrix-check.txt` records **154 PNG references, 136 unique files, 0 missing, 0 black**. Raw driver output/rerun notes are in `native/evidence/physical-run.log`; final capture hashes are in `native/evidence/shots-sha256.txt`. Interactive 480 px compose/search captures were retaken on an isolated real native X11 Xvfb display because the normal VNC host was occupied by the concurrent soak and backing-store occlusion produced invalid black captures; provenance and exact hashes are in `native/evidence/responsive-480-xvfb-provenance.txt`, and they are not mockups.

Manual review of the fresh native captures covered desktop three-pane structure, folders including corrected Trash scope, account switching/empty account, reply/forward star/read/trash/undo, composer recipient validation/chips/attachment/draft/save/resume/send, restart draft recovery, malformed MIME rejection, offline/failure/retry/sync states, settings/theme/density/high-contrast/zoom, narrow/mobile navigation and discard confirmation, virtual scrolling/search open, realistic100k/250k search reader content, and long mixed ASCII/Cyrillic/Arabic search/recipient overflow. No blocked platform row is counted as passed.

## Platform blocker reproduction

The final10 X11 Present self-test again emitted `present-complete-notify serial=424242 ust=170640540428 local=170640541304 kind=1 mode=0 window=58720256`, proving only that the external listener can select/decode a requested MSC notification. The normal final10 probe ran for 7000 ms while real XTest Down/Escape input caused visible repaints: process CPU advanced by 156 ticks and the direct capture hash changed, yet the probe log remained empty and exited rc=1. This confirms that normal pixmap-completion events are not exposed to this listener on the current X11/software-wgpu path. Exact compositor scanout/frame-present measurement therefore remains blocked; it is not simulated or inferred. Logs are `platform/xcb-present-selftest-final10.log`, `platform/xcb-present-normal-final10.log`, and `platform/xcb-present-normal-final10.meta.txt`.

Other platform rows remain unavailable/blocked rather than passed:

- Blood 0.0.26 Linux has no xsettings/freedesktop dark-style query, so automatic OS theme following is upstream-blocked;
- the X11 backend has no XIM integration and this host has no Wayland socket/text-input session, so live IME composition is upstream/platform-blocked;
- Linux AT-SPI is upstream-disabled (`UI_LINUX_A11Y_ENABLED 0`) until real object registration/signals are wired, so external screen-reader tree inspection is blocked;
- no macOS or Windows host is available or permitted in this session, so those platforms are explicitly unvalidated.

Application-internal accessible labels, selection/checked state, keyboard focus, and responsive behavior are still tested; platform interoperability is not overclaimed.

## Transport fail-closed audit

The final10 fail-closed transport audit was refreshed. Exact `blood test` is 208/208 and `blood lint` has 0 findings. The application-source grep for `std.net`, `std.sys.Process`, `Tcp`, `Udp`, or `Socket` still has zero matches. A five-second final10 runtime strace (`security/strace-final10-network.txt`) contains 6678 lines and 11 `connect` calls, all local AF_UNIX X11/nscd plumbing, with **zero AF_INET/AF_INET6 endpoint connection attempts**. This runtime negative complements but does not replace the source audit; the binary is not yet run under seccomp or an equivalent network-deny sandbox.

Source-level audit remains clean: no `std.net`, `std.sys.Process`, TCP/UDP/socket API, OAuth client, provider network call, cleartext fallback, TLS bypass, or custom cryptography exists in application Blood source. Strict endpoint metadata validation rejects whitespace, empty/overlong labels, leading/trailing hyphens, userinfo/ports/paths, wildcards/underscores, non-ASCII input, single-label resolver-dependent names, numeric IP literals, and all-numeric final labels. This is configuration validation only, not TLS SAN verification.

Production transport remains disabled because upstream TLS/cryptography evidence is insufficient for real credentials/mail. Full audit details are in [`validation-transport-jan02-linux.md`](validation-transport-jan02-linux.md), [`security.md`](security.md), and [`tls-boundary-audit.md`](tls-boundary-audit.md).

## Memory/RSS soak

The first partial soak attempts are retained under `perf/superseded-invalid-xsendevent/` and `perf/superseded/` but excluded from all verdicts. The final harness uses explicit window activation plus focused XTest key events and arranges the two windows at 1280×900 so the list and reader remain visible. It runs realistic100k and realistic250k concurrently for 60 minutes: active input in the first half, no input in the second half.

The corrected final10 soak completed all 60 minutes for both realistic scales. End-state native captures in `perf/soak-realistic100k-end-state.png` and `perf/soak-realistic250k-end-state.png` show selection around owner-160/owner-136 with correct realistic reader content, proving that the corrected key path reached the application; provenance is in `perf/soak-end-state-provenance.txt`.

| Scale | active post-warm RSS drift | last-10-minute active RSS drift | idle RSS first→last | idle threads | idle CPU median/max |
|---:|---:|---:|---:|---:|---:|
| realistic100k | `201780→203068 KiB` (`+1288 KiB`) | `+196 KiB` | `203072→203072 KiB` (`0`) | constant 38 | `0.000% / 0.0333%` |
| realistic250k | `254720→259372 KiB` (`+4652 KiB`) | `+248 KiB` | `259376→259376 KiB` (`0`) | constant 38 | `0.000% / 0.0333%` |

Verdict: **no unbounded growth observed, but not byte-flat during active use**. The exact cause of the small active-phase high-water drift is unproven; plausible contributors are input/render allocation reuse, font/glyph/memo high-water behavior, or allocator fragmentation rather than a necessarily leaking object graph. A separate no-input realistic250k diagnostic on the same exact binary stayed exactly `252228 KiB` at every 30-second sample from 30 through 600 seconds and advanced only one CPU tick total (`perf/final10-realistic250k-idle-diagnostic-xvfb.csv`), supporting that post-startup idle RSS is flat and that the active drift is input/render-path dependent. This is evidence, not a leak-proof. Raw data and analysis are `perf/final10-soak-60min.csv` and `perf/final10-soak-60min-analysis.txt`.

## Git identity evidence

The required supported-identity inspection is archived in [`../evidence/2027-01-02-product-quality/git-identity-final10.txt`](../evidence/2027-01-02-product-quality/git-identity-final10.txt) and [`../evidence/2027-01-02-product-quality/git-identity-disposable-commit.txt`](../evidence/2027-01-02-product-quality/git-identity-disposable-commit.txt). The raw global config still contains Devin fallback identity, but the supported shell wrapper/environment exports Hermann Yakushev as both author and committer; a disposable commit in a discarded local clone confirmed `Hermann Yakushev <y.akushev00@gmail.com>` as both actual author and committer. The authenticated GitHub user validated before push is `yakushevhk` / Hermann Yakushev. No token was printed, committed, requested in chat, or used to bypass the wrapper; no force-push or history rewrite is part of this round.

## Honest limitations

- realistic100k direct-XCB time-to-visible p95 misses the <=60 ms goal by 3.815 ms; realistic250k passes the same upper-bound proxy;
- realistic250k final10 present-end proxy p95 misses <=60 ms by 5.423 ms even though input-to-present-start p95 is 6.147 ms;
- exact input-to-visible scanout/frame-present timing remains unavailable on this X11/software-rendering host;
- direct-XCB capture and `wgpuSurfacePresent` are upper-bound proxies, not exact compositor timing;
- startup first-content remains dominated by upstream GPU/font initialization and is not represented as a product-improvement victory;
- realistic lazy generated bodies are currently reader/mutation data and are not part of the unmaterialized large-corpus search oracle unless the conversation has been materialized;
- active input/render RSS was not byte-flat in the 60-minute soak even though the full idle half was exactly flat and no unbounded growth was observed;
- external AT-SPI/screen-reader validation, live IME, OS theme query, and macOS/Windows runtime validation remain blocked/unavailable;
- real Gmail/IMAP/SMTP/OAuth/network/send remain disabled pending independently satisfactory TLS/crypto and platform evidence.
