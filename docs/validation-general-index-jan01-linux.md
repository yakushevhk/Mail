# Linux validation — January 1 general search, startup, and UI evidence

**Exact application commit:** `108e5393d1259050e747eb6c81f513cc9c2b8cc8`  
**Evidence/documentation commit:** the final PR head containing this file; a commit cannot embed its own hash.  
**Exact tested binary SHA-256:** `8a98658b6ce268c64e5ef5a2b588214f8de33d9e566e40180b1fcdd3ef437f94`  
**Environment:** Linux X11/VNC session VM, Blood `0.0.26`, Clang 19, deterministic synthetic fixtures only.

This round did not connect Gmail, IMAP, SMTP, OAuth, or any mail endpoint. No real account, credential, key, certificate, user mail, production setting, paid runner, external transfer, merge, or deployment was used.

## Verdict summary

| Area | Verdict | Exact result |
|---|---|---|
| Automated correctness | **PASS** | `blood check` pass, `blood lint` 0 findings, `blood test` 185/185, exact application CI benches pass |
| Exact application CI | **PASS** | [run 53121529420](https://github.com/yakushevhk/Mail/actions/runs/53121529420), commit `108e539`, success |
| General realistic search correctness | **PASS** | differential indexed-vs-oracle tests cover distinct realistic 1k/50k/100k corpora, Unicode, duplicate subjects, collisions, arbitrary prefix/substrings, multi-account filtering, update, delete, and compose-edit maintenance |
| General realistic search speed | **PASS** | exact hosted CI positive terminal owner query: indexed `9.2596 µs` median / `9.2714 µs` p95 versus oracle full scan `3317.329 µs` median / `3323.693 µs` p95 at 100k |
| Broad scaled-prefix p95 | **PASS** | exact hosted CI `0.895512 ms` p95 versus `<=2.283 ms`; quiet local n=120 p95 `1.226611/1.379173 ms` in two repeats |
| Startup proxy evidence | **MIXED** | higher-resolution paired n=15 medians `22.494/27.009/22.511 ms` pass `<=29 ms`; legacy shell harness medians `32/30/35 ms` fail the absolute threshold and are disclosed, though 100k improves 35.2% in shell and 46.5% in the supplemental probe |
| Supplemental startup probe | **PASS with caveat** | higher-resolution warm visibility medians: 1k `22.494 ms`, 50k `27.009 ms`, 100k `22.511 ms`; 100k baseline `42.063 ms` → current `22.511 ms` is a 46.5% reduction. Still not frame-present timing |
| 1k warm RSS | **PASS** | paired median `163604 KiB` versus `<=164668 KiB` by 1064 KiB |
| 50k warm RSS | **PASS** | paired median `172684 KiB` versus `<=173848 KiB` by 1164 KiB |
| 100k warm RSS | **PASS** | paired median `181944 KiB` versus `<=183316 KiB` by 1372 KiB |
| Real end-to-end UI query evidence | **PASS as upper-bound proxy** | positive realistic 100k owner query warm input-to-visible-capture median `111.739 ms`; no-input list capture control median `37.048 ms`; not frame-present latency |
| 30-minute active+idle soak | **PARTIAL** | fully idle RSS exactly flat, idle CPU median `0.000%`/mean `0.004%`, threads constant; active-input realization is bounded but final idle RSS `177632/184236 KiB` exceeds the paired 50k/100k ceilings by `3784/920 KiB` and is not relabelled as a ceiling pass |
| Native physical matrix | **PASS with harness BLOCKED rows** | 111 PASS / 0 FAIL / 3 BLOCKED across 114 rows; blocked harness rows are not counted as passes |
| Production Gmail/IMAP/OAuth transport | **BLOCKED** | reviewed/audited mail-grade TLS assurance remains unavailable; transport stays fail-closed |

## Application changes measured here

The application sequence is:

1. `c09f1f950779813f1061fb499697cd729810678f` — general incremental trigram/token-prefix corpus index, realistic mixed-corpus generation, and differential oracle tests.
2. `791798cfe31d8986a307a891df10a47fa6399648` — smaller default native scene and overlap of 100k corpus construction with native window initialization; the complete corpus is installed before the first event-loop draw.
3. `df735ce5990f1ce899067b67fa21f4732cf24f8e` — real query-capture proxy measurement and scaled/realistic query evidence.
4. `18d73b2f7d6e86c6c3e1fbeba98ad3df2c0eb4ab` — warm incremental update benchmark and tighter capture crops.
5. `15dd4aa7983e4b167c31b12ecdf6b780029eaf2a` — correction of realistic terminal-owner benchmark/test probes from an empty special-case query to positive indexed lookups.
6. `7c23bd6fec6ec1ebe50d977406dda1c560e47449` — explicit no-input capture-control rows; evidence tooling only, no runtime change.
7. `9b78c7237eb763eeb307f626e23a66a1ee1354e5` — local draft-discard lifecycle correction: confirming Discard removes a materialized autosaved draft thread/message instead of leaving it in Drafts.
8. `108e5393d1259050e747eb6c81f513cc9c2b8cc8` — composer placeholder and narrow discard-confirmation copy polish observed during physical review.

These are not cosmetic changes. Static before/after captures are expected to be visually identical except for the narrow discard toast/scope evidence affected by the lifecycle correction and are used as regression evidence.

## General search-index design and correctness

The general index is in `model.blood` and is wired through `ui_shell.blood`:

- exact lowercase ASCII byte trigrams map to stable document slots;
- ASCII alphabetic token prefixes of length 3–12 map to stable document slots;
- `positions` maps stable slots back to current vector positions after vector deletion/reordering;
- `alive` supports incremental deletion without stale rows;
- update operations remove old posting entries and insert new posting entries without rebuilding the corpus;
- candidate rows are filtered through the same account, folder/custom-label, unread, sort, and visibility projection as the oracle;
- pure alphabetic token-prefix queries can use token-prefix postings authoritatively because token-prefix presence necessarily implies substring presence;
- trigram candidates are still verified with the exact full-scan oracle because one trigram is necessary but not sufficient for a longer arbitrary substring;
- duplicate posting entries are deduplicated only when materialized-message indexing makes duplicates possible;
- unmaterialized scaled body text is deliberately not indexed. A query that can occur in that virtual body declines the index and uses the exact scan, preserving semantics instead of materializing a large generated body solely for indexing.

The scaled numeric inverse fast path from the previous round was removed. Scaled and realistic corpora now use the same general index. This addresses the prior synthetic-only speed claim: the fast result is no longer limited to generated decimal subjects.

### Realistic corpus shape

`realistic_threads(count)` deterministically mixes:

- ordinary multi-account synthetic work/personal threads;
- duplicate `Quarterly planning` subjects;
- Unicode names/subjects/snippets such as `Résumé café`;
- collision-heavy `prefix-collision-alpha-*` and `prefix-collision-alpina-*` subjects;
- Inbox/Archive/Sent/Drafts distribution and unified/per-account filtering.

Differential tests compare indexed row order and row identity against a forced oracle full scan at distinct 1k, 50k, and 100k sizes. Queries include exact phrases, length 3/4/5 prefixes, Unicode text, collision prefixes, arbitrary inner substrings, positive owner probes, snippet terms, no-match probes, and account-filtered search. Incremental tests cover subject update, vector deletion with position shifts, and compose-draft maintenance.

### Positive benchmark correction

The first realistic benchmark used `owner-99999`. Inspection of the real capture showed an empty list because index 99999 is intentionally displaced by the Unicode-subject fixture branch. That empty probe is retained under `perf/query-captures-rejected-owner-99999/` and is not used as a pass. Final benchmarks/tests use positive terminal owner subjects: `owner-998`, `owner-49998`, and `owner-99998`.

## Performance evidence

### Paired n=15 process measurements

Baseline is exact prior application `37f4d45994eeb56ea36d1d5c79729d33d8fc46c6`; current is the exact local validation binary for final application source `108e5393d1259050e747eb6c81f513cc9c2b8cc8`. Fifteen alternating paired runs per fixture used the same host, display, config/state isolation, and measurement script. Window-visible startup is a proxy, not frame-present timing, and the shell harness has a 10 ms polling quantum.

| Fixture | Build | Startup median/mean | RSS median | PSS median | Threads | Idle CPU median |
|---:|---|---:|---:|---:|---:|---:|
| 1k | baseline | 30 ms / 33.867 ms | 164836 KiB | 105876 KiB | 36 | 0.000% |
| 1k | final | 32 ms / 34.800 ms | 163604 KiB | 104553 KiB | 36 | 0.000% |
| 50k | baseline | 34 ms / 37.000 ms | 173848 KiB | 114924 KiB | 36 | 0.000% |
| 50k | final | 30 ms / 34.067 ms | 172684 KiB | 113717 KiB | 36 | 0.000% |
| 100k | baseline | 54 ms / 53.800 ms | 183268 KiB | 124314 KiB | 36 | 0.000% |
| 100k | final | 35 ms / 41.800 ms | 181944 KiB | 123016 KiB | 38 | 0.000% |

The legacy shell harness does **not** meet the absolute `<=29 ms` median in this final run: final medians are 32/30/35 ms at 1k/50k/100k. That failure is explicit. At 100k the same-feature median reduction is nevertheless 35.2%, independently satisfying the `>=20%` alternative even in this noisy harness; 1k and 50k do not satisfy the 20% alternative. The 100k current process retains two `PoolTasks` workers (38 rather than 36 threads) after overlapping corpus construction with window initialization; this tradeoff is explicit. RSS ceilings pass at all three scales.

Raw CSVs and target evaluation are in [`../evidence/2027-01-01-general-index/perf/`](../evidence/2027-01-01-general-index/perf/).

### Supplemental startup visibility probe

A separate Python/xdotool probe with millisecond precision measured warm startup visibility for n=15 pairs at 1k/50k/100k:

| Fixture | Baseline median | Final median | Paired delta median | Final verdict |
|---:|---:|---:|---:|---|
| 1k | 22.172 ms | 22.494 ms | +0.112 ms | PASS vs <=29 ms; no improvement claimed |
| 50k | 33.688 ms | 27.009 ms | −11.034 ms | PASS vs <=29 ms; 19.8% median reduction, just below the 20% alternative |
| 100k | 42.063 ms | 22.511 ms | −18.464 ms | PASS vs <=29 ms and 46.5% median reduction |

This probe still includes process-spawn/xdotool/xprop polling overhead and is not frame-present timing. It supplements rather than replaces the shell paired evidence.

### General indexed/oracle benchmarks

Exact hosted CI [run 53121529420](https://github.com/yakushevhk/Mail/actions/runs/53121529420) passed 185/185 tests and all 24 benchmark entry points. Key positive-query results:

| Corpus | Indexed median/p95 | Oracle full-scan median/p95 | Indexed speedup |
|---:|---:|---:|---:|
| realistic 1k | 0.4838 µs / 0.4871 µs | 33.816 µs / 33.954 µs | about 70× median |
| realistic 50k | 3.8330 µs / 3.8655 µs | 1577.705 µs / 1589.971 µs | about 412× median |
| realistic 100k | 9.2596 µs / 9.2714 µs | 3317.329 µs / 3323.693 µs | about 358× median |

The indexed benchmark uses positive terminal query `owner-99998` at 100k. Local warm n=40 results are consistent: indexed `7.9351 µs` median versus oracle `3291.830 µs` median at 100k. Warm incremental update remains costly — local `7.618535 ms` median / `8.308041 ms` p95 for a forward+reverse subject-update pair — because compact posting vectors must be scanned to remove old entries. That limitation is explicit and is not hidden inside query-speed claims.

Supplemental exact-native index-memory probes show why the index remains lazy rather than resident at startup: scaled 100k RSS moved from `183380 KiB` before typing to `272932 KiB` after building the query index (`+89552 KiB`), and realistic 100k RSS moved from `197332 KiB` to `278732 KiB` (`+81400 KiB`). These are single exploratory probes, archived with per-byte samples under [`../evidence/2027-01-01-general-index/perf/index-memory/`](../evidence/2027-01-01-general-index/perf/index-memory/). They do not invalidate the paired startup/idle RSS ceilings because the index is deliberately not built until a query of at least three bytes is entered, but they are an explicit memory-cost limitation of the current compact posting-vector representation.

Scaled broad prefix `Scaled` exact CI is `0.878146 ms` median / `0.895512 ms` p95, passing `<=2.283 ms`. Quiet local focused n=120 repeats are `1.132984/1.226611 ms` and `1.140782/1.379173 ms` median/p95. An initial no-extra-warmup local sweep had scheduler/outlier noise and is retained as raw evidence but is not the quiet final result.

### Real end-to-end UI query latency proxy

The real UI measurement is separate from reducer microbenchmarks. It types into the exact native window and polls cropped X11 captures until visible pixels change. It includes input delivery, application processing, rendering, capture, PNG encode, pixel comparison, and polling; it is therefore an upper bound, not frame-present latency.

| Workload | Warm input-to-visible-capture median | No-input list capture-control median | Cold-index third byte |
|---|---:|---:|---:|
| scaled 100k exact `Scaled conversation 99999` | 166.214 ms | 41.690 ms | 2243.123 ms |
| realistic 100k positive `owner-99998` | 111.739 ms | 37.048 ms | 1177.762 ms |

All 12 warm runs per workload produced positive visible pixel changes. No-input controls produced zero positive changes, as expected. The realistic final capture visibly shows the positive matching row. Capture-control rows quantify part of the harness cost but are not subtracted to claim exact application latency. Cold-index measurements include synchronous first-index construction at the third byte and are upper bounds dominated by that design; they are reported separately rather than compared with warm queries.

### Thirty-minute active+idle soak

The exact validation binary ran two concurrent instances at physical geometry `1000x900`, one with the scaled 50k fixture and one with the scaled 100k fixture. During the first 15 minutes the harness sent real X11 keys every four seconds; during the final 15 minutes it left both windows idle. Samples every 30 seconds are archived in [`../evidence/2027-01-01-general-index/perf/soak-final/`](../evidence/2027-01-01-general-index/perf/soak-final/).

| Scale | Active realization | Fully idle RSS | Fully idle CPU | Threads |
|---:|---|---|---|---|
| 50k | 60s warm active `176732 KiB` → last active `177628 KiB` (+896 KiB) | exactly flat `177632 KiB` for 15 minutes | mean `0.004%`, median `0.000%`, max interval `0.067%` | exactly 36 after startup |
| 100k | 60s warm active `183916 KiB` → last active `184216 KiB` (+300 KiB) | exactly flat `184236 KiB` for 15 minutes | mean `0.004%`, median `0.000%`, max interval `0.033%` | exactly 38 after startup |

The regression evidence passes the flat-idle/CPU/thread-growth goals: once input stopped, RSS span was exactly `0 KiB` for the entire 15-minute idle phase and CPU stayed far below `0.2%`. It does **not** pass a strict interpretation of the 50k/100k paired RSS ceilings after active input: final idle RSS exceeds `173848 KiB` by `3784 KiB` at 50k and `183316 KiB` by `920 KiB` at 100k. That active-input realization cost is reported separately rather than hidden behind the exactly flat idle slope. The 100k instance also retains the two persistent startup-overlap worker threads, hence 38 rather than 36 threads.

## TLS/security status

Production transport remains fail-closed. This round did not add TLS or weaken the prior audit. The first-party `tls`/`tls.io` boundary remains insufficient for production because the packages self-declare early pre-alpha/unaudited, OCSP/CRL revocation is absent, and independent cross-platform/root-store/constant-time assurance is unavailable. No custom crypto, certificate-verification bypass, real Gmail/IMAP/SMTP/OAuth endpoint, credential, account, user mail, delivery, deploy, merge, or external transfer was used.

The exact validation binary was run under `strace -f` for six seconds with an isolated synthetic fixture. The trace contains 6429 lines and 11 `connect` calls. All observed connections are local `AF_UNIX` desktop/X11/nscd plumbing; there are zero IPv4 or IPv6 endpoint connection attempts. Raw and analyzed evidence are [`../evidence/2027-01-01-general-index/native/evidence/strace-final-108e539.txt`](../evidence/2027-01-01-general-index/native/evidence/strace-final-108e539.txt) and [`../evidence/2027-01-01-general-index/native/evidence/strace-final-108e539-analysis.txt`](../evidence/2027-01-01-general-index/native/evidence/strace-final-108e539-analysis.txt).

Exact requirements remain in [`transport-readiness-dec31.md`](transport-readiness-dec31.md) and [`tls-boundary-audit.md`](tls-boundary-audit.md).

## Native physical evidence

Exact final matrix result: **111 PASS / 0 FAIL / 3 BLOCKED across 114 rows**. The blocked rows are true OS-theme following (unsupported OS theme query), external AT-SPI tree inspection in this X11/VNC harness, and exact input-to-present timing. They are not counted as passes.

The interaction matrix was rerun on the exact final binary after the draft-discard and composer-copy commits. Personal inspection confirmed that the narrow dirty-composer confirmation now uses the untruncated `Keep` action, the recipient field uses `Add recipient` without duplicating a committed chip, confirming Discard shows the truthful `Draft discarded locally` toast, and the subsequent narrow Drafts scope contains only the pre-existing provider-migration draft rather than the discarded narrow physical draft. The composer send/resume/Sent evidence was regenerated after correcting window-coordinate harness errors; those retests are genuine final-binary captures.

Ninety-three interaction PNGs are hash-listed in [`../evidence/2027-01-01-general-index/native/evidence/shots-sha256.txt`](../evidence/2027-01-01-general-index/native/evidence/shots-sha256.txt). Static width/theme captures were also regenerated at 320/390/768/1280/1440/1920 in dark and light.

Static captures cover exact widths 320/390/768/1280/1440/1920 in dark and light. Because this round changes search indexing/startup/memory rather than visual styling, before/after pairs are expected to be visually identical. Interaction captures cover compose, draft resume, thread/selection, folder/account switching, keyboard navigation, empty/offline/error states, attachment export, local mock transport states, settings/accessibility, narrow single-pane navigation, search, multi-select, archive/trash/undo, and virtual scrolling.

Row-level evidence is in [`../evidence/2027-01-01-general-index/native/physical/matrix.md`](../evidence/2027-01-01-general-index/native/physical/matrix.md); raw captures, hashes, driver scripts, and verification notes are in [`../evidence/2027-01-01-general-index/native/`](../evidence/2027-01-01-general-index/native/).

## Honest limitations

- startup remains a window-visibility proxy rather than frame-present timing; the legacy shell paired harness misses the absolute `<=29 ms` threshold while the supplemental probe passes it, and only the 100k scale satisfies the `>=20%` same-feature-improvement alternative;
- the 100k startup overlap keeps two persistent `PoolTasks` worker threads (38 total rather than 36), an explicit thread-count tradeoff;
- warm general indexed queries are fast, but incremental update/delete is much more expensive because compact posting vectors require removal scans;
- realistic/scaled index memory is substantial at 100k because token/trigram postings are resident after first use (`+81400/+89552 KiB` in the supplemental native probes); it is not a claim of production-scale memory efficiency;
- exact input-to-present timing remains unsupported without correlated input/frame-present timestamps;
- macOS/Windows runtime validation remains blocked without real authorized machines;
- live platform IME/Cyrillic committed input remains blocked in this Linux VNC harness;
- exact public render-node/allocation counters remain unsupported in Blood 0.0.26;
- OS theme query is unsupported in Blood 0.0.26;
- synthetic loopback readiness is not provider interoperability proof;
- real Gmail/IMAP/SMTP/OAuth/network/send remain disabled pending the exact upstream evidence in [`transport-readiness-dec31.md`](transport-readiness-dec31.md).
