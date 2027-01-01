# Linux validation — January 1 posting memory, exact search, startup, and UI evidence

**Exact application commit:** `bec41946af332955ae52dd3413b3d3909f0e4f33`  
**Evidence/documentation commit:** the final PR head containing this file; a commit cannot embed its own hash.  
**Exact tested binary SHA-256:** `85dfbbb6887ff7cb185161ce7c2a7e517182f4ef1b0ebc2cf314d9ebaf9a06ae`  
**Environment:** Linux X11/VNC session VM, Blood `0.0.26`, Clang 19, deterministic synthetic fixtures only.

This round did not connect Gmail, IMAP, SMTP, OAuth, or any mail endpoint. No real account, credential, key, certificate, user mail, production setting, paid runner, external transfer, merge, or deployment was used.

## Verdict summary

| Area | Verdict | Exact result |
|---|---|---|
| Automated correctness | **PASS** | `blood check` pass, `blood lint` 0 findings, `blood test` 189/189, exact application CI benches pass |
| Exact application CI | **PASS** | [run 53143385686](https://github.com/yakushevhk/Mail/actions/runs/53143385686), commit `bec4194`, success on attempts 1 and 2 |
| Exact oracle semantics | **PASS** | differential indexed-vs-oracle tests cover realistic 1k/50k/100k, Unicode, duplicate subjects, collisions, arbitrary substring/prefix, negative queries, multi-account filtering, update, delete, and compose maintenance |
| First-use index memory | **PASS** | scaled 100k delta reduced 56.84% and realistic 100k delta reduced 54.23%, both above the >=25% goal; residual cost remains disclosed |
| Broad scaled-prefix p95 | **MIXED** | strict target is `<=940287 ns`; quiet hosted attempt 2 p95 `897026 ns` passes, hosted attempt 1 p95 `1015578 ns` fails, so the result is not represented as perfectly reproducible |
| Warm incremental mutation | **MIXED** | exact hosted p95 `6278471/4014793 ns` passes `<=7980000 ns` in both attempts, but archived local sustained n=40 p95 `14182329 ns` fails |
| Startup proxy | **FAIL** | apples-to-apples paired shell-harness medians `30/31.5/30 ms` at 1k/50k/100k versus `<=29 ms`; host/window startup floor remains a measured blocker |
| Paired warm RSS | **PASS** | medians `163592/172536/181634 KiB` at 1k/50k/100k versus ceilings `164668/173848/183316 KiB` |
| Post-active soak RSS | **PASS, tight at 50k** | final flat-idle `172856/181504 KiB` versus `173848/183316 KiB`; margins `992/1812 KiB` |
| Idle CPU/thread regression | **PASS** | fully idle RSS span exactly `0 KiB` for 15 minutes, idle CPU mean `0.0056/0.0033%`, median `0.000%`, threads constant at 38 |
| Realistic input-to-visible proxy | **PASS as upper-bound proxy** | realistic 100k warm final-byte median 99.3825 ms versus <=111.739 ms; not frame-present latency |
| Native physical matrix | **PASS with harness BLOCKED rows** | 111 PASS / 0 FAIL / 3 BLOCKED across 114 rows; blocked harness rows are not counted as passes |
| Production Gmail/IMAP/OAuth transport | **BLOCKED** | reviewed/audited mail-grade TLS assurance remains unavailable; transport stays fail-closed |

## Application changes measured here

The application sequence after the January 1 general-index baseline `108e5393d1259050e747eb6c81f513cc9c2b8cc8` is:

1. `3534569720b5e7f181cf571c107efd5fe873fe3b` — adaptive sparse/dense trigram posting storage, direct sparse token postings, packed token keys, logical-set duplicate insertion, and reduced input-time allocation churn.
2. `a7924a39d85dbd935b9eb32f1b43e30595841443` — posting-map values as dense vector indexes to avoid remove/reinsert churn, plus fused row metadata construction.
3. `1dfca4cb095595557902723edf9d67f59e45d2f4` — impossible mock-reader lookup fast path and elimination of reader-frame whole-message/attachment copies.
4. `4747d850086e5152ef3c124a604905415ef2f0d9` — empty startup shell instead of duplicate mock-corpus construction, parallel 50k/100k fixture construction during native window initialization, and fused direct Newest metadata.
5. `f3a3abd2e9d8a25e803809e9f4a7c4668985cb09` — exact interior-substring correction, merged token/trigram candidate evaluation, direct flattened exact projection, compact u32 row entries, and regressions for oracle ordering/interior matches.
6. `bec41946af332955ae52dd3413b3d3909f0e4f33` — removal of duplicate persistent slot-id strings, exact slot resolution from authoritative source-vector ids/positions, append-stable compose source order, and fail-closed index invalidation for physical MIME-import sorting.

These are runtime/data-structure changes, not cosmetic changes. Static before/after captures are expected to be visually identical and are regression evidence rather than redesign evidence.

## General search-index design and correctness

The adaptive index is in `model.blood` and is wired through `ui_shell.blood`:

- exact lowercase ASCII byte trigrams map to stable document slots;
- ASCII alphabetic token prefixes of length 3–12 map to stable document slots;
- short posting lists remain sorted sparse `u32` vectors; dense trigram lists switch to bitmap words, while broad token postings remain direct sparse vectors because bitmap conversion was slower in the measured workload;
- posting insertion is a logical-set no-op for duplicates, and posting-map values are indexes into dense posting vectors rather than values repeatedly removed/reinserted;
- `positions` maps stable slots back to current vector positions after vector deletion, without duplicating every thread id in a persistent string-keyed map;
- `alive` supports incremental deletion without stale rows;
- update operations remove old posting entries and insert new posting entries without rebuilding the corpus; rare mutation-time slot lookup scans compact slot metadata and compares authoritative source-vector ids rather than trusting a hash;
- candidate rows are filtered through the same account, folder/custom-label, unread, sort, and visibility projection as the oracle;
- token-prefix hits are positive-authoritative because token-prefix presence necessarily implies substring presence, but they are not complete for exact substring search: a query can occur inside a token without being that token's prefix;
- query evaluation therefore merges sorted token hits with the selected trigram candidate superset, oracle-checking only trigram-only candidates. Token hits are used alone only when exact logical cardinality equality proves that no interior-substring candidates remain;
- trigram-only candidates are verified with the exact full-scan oracle because one trigram is necessary but not sufficient for a longer arbitrary substring;
- compose/send keeps source-vector order append-stable while projection sorting owns display ordering; the rare MIME-import physical sort invalidates the lazy index fail-closed;
- unmaterialized scaled body text is deliberately not indexed. A query that can occur in that virtual body declines the index and uses the exact scan, preserving semantics instead of materializing a large generated body solely for indexing.

### Realistic corpus shape

`realistic_threads(count)` deterministically mixes ordinary multi-account synthetic work/personal threads, duplicate `Quarterly planning` subjects, Unicode names/subjects/snippets such as `Résumé café`, collision-heavy `prefix-collision-alpha-*` and `prefix-collision-alpina-*` subjects, Inbox/Archive/Sent/Drafts distribution, and unified/per-account filtering.

Differential tests compare indexed row order and row identity against a forced oracle full scan at distinct 1k, 50k, and 100k sizes. Queries include exact phrases, length 3/4/5 prefixes, Unicode text, collision prefixes, arbitrary inner substrings, positive owner probes, snippet terms, no-match probes, and account-filtered search. Incremental tests cover subject update, vector deletion with position shifts, and compose-draft maintenance. The direct flattened projection regression proves that indexed row order exactly matches the oracle even when token postings supply the fast path.

## Performance evidence

### Exact hosted CI

Exact application CI [run 53143385686](https://github.com/yakushevhk/Mail/actions/runs/53143385686) for `bec4194` passed check, lint, 189/189 tests, all 26 benchmark entry points, and release build on both attempts. CI release SHA-256: `0b4f171bc104d95a506f6e5707dcb960756595f09746bcfc639f1997534452d3`.

| Benchmark | Attempt 1 median/p95 / peak | Attempt 2 median/p95 / peak | Target verdict |
|---|---:|---:|---|
| realistic indexed search 1k | — | `444.3 ns / 447.9 ns / 3.1 MiB` | PASS |
| realistic indexed search 50k | — | `3291.9 ns / 3319.2 ns / 37.1 MiB` | PASS |
| realistic indexed search 100k | — | `8523.6 ns / 8603.0 ns / 71.4 MiB` | PASS |
| realistic oracle search 100k | — | `3351025 ns / 3361706 ns / 36.2 MiB` | comparison; indexed is about 393× faster median |
| broad scaled-prefix update 100k | `979358 / 1015578 ns / 56.8 MiB` | `872228 / 897026 ns / 56.8 MiB` | PASS on quiet attempt 2 vs `<=940287 ns`, but hosted jitter is explicit because attempt 1 missed |
| realistic incremental update 100k | `6194046 / 6278471 ns / 73.7 MiB` | `3986745 / 4014793 ns / 73.7 MiB` | PASS vs `<=7980000 ns` in both attempts |

The first hosted attempt is retained rather than hidden because its broad-prefix p95 exceeds the strict target. The second quiet attempt passes the same target. This is evidence of host jitter around a narrow margin, not proof of a perfectly reproducible hosted margin. Raw logs and key-line extracts are in [`../evidence/2027-01-01-posting-memory/perf/`](../evidence/2027-01-01-posting-memory/perf/). Local focused sustained runs are also archived: broad prefix n=120 was `1050753 ns` median / `2073358 ns` p95, and realistic incremental n=40 was `8065267 ns` median / `14182329 ns` p95. Those local sustained p95 values miss the strict targets and are not hidden; the passing evidence is the exact hosted CI plus local correctness gates, not a claim of uniformly quiet local latency.

### Benchmark memory comparison

Exact hosted benchmark peak-RSS comparison between prior application CI 53121529420 at `108e5393` and final application CI 53143385686 at `bec4194`:

| Workload | Prior peak | Final peak | Reduction |
|---|---:|---:|---:|
| realistic incremental update 100k | 116.1 MiB | 73.7 MiB | 36.5% |
| typed broad-prefix update 100k | 107.3 MiB | 56.8 MiB | 47.1% |
| realistic indexed search 100k | 114.7 MiB | 71.4 MiB | 37.8% |

These are benchmark peak-RSS allocation evidence, not process first-use deltas. Process first-use probes are below.

### First-use index memory process probes

Single exact-native probes measured RSS immediately before typing and after the first lazy query index was built. They are one process per build/workload rather than paired medians, but use the same window geometry, fixture, query, and host.

| Workload | Baseline before→after / delta | Final before→after / delta | First-use index RSS reduction | Verdict |
|---|---:|---:|---:|---|
| scaled 100k, query `Scaled conversation 99999` | 183684→273448 KiB, +89764 KiB | 183296→222036 KiB, +38740 KiB | 56.84% lower | PASS vs >=25% |
| realistic mixed Unicode/multi-account 100k, query `owner-99998` | 197888→279544 KiB, +81656 KiB | 197044→234416 KiB, +37372 KiB | 54.23% lower | PASS vs >=25% |

Per-byte samples and the exact probe scripts are archived in [`../evidence/2027-01-01-posting-memory/perf/index-memory/`](../evidence/2027-01-01-posting-memory/perf/index-memory/). The remaining first-use cost is still substantial and is not hidden; it is simply much lower than the baseline representation.

### Paired n=12 process measurements

Baseline is exact prior application binary for `108e5393d1259050e747eb6c81f513cc9c2b8cc8` (`8a98658b6ce268c64e5ef5a2b588214f8de33d9e566e40180b1fcdd3ef437f94`); current is the exact local validation binary for `bec41946af332955ae52dd3413b3d3909f0e4f33` (`85dfbbb6887ff7cb185161ce7c2a7e517182f4ef1b0ebc2cf314d9ebaf9a06ae`). Twelve alternating paired runs per fixture used the same host, display, config/state isolation, and required shell measurement harness. Window-visible startup is a proxy, not frame-present timing, and the harness has a 10 ms polling quantum.

| Fixture | Build | Startup median/mean | RSS median | PSS median | Threads | Idle CPU median |
|---:|---|---:|---:|---:|---:|---:|
| 1k | baseline | 30 ms / 30.917 ms | 163572 KiB | 104561 KiB | 36 | 0.000% |
| 1k | final | 30 ms / 30.833 ms | 163592 KiB | 104530 KiB | 36 | 0.000% |
| 50k | baseline | 32 ms / 37.583 ms | 172612 KiB | 113656 KiB | 36 | 0.000% |
| 50k | final | 31.5 ms / 36.167 ms | 172536 KiB | 113470 KiB | 38 | 0.000% |
| 100k | baseline | 30.5 ms / 31.833 ms | 181850 KiB | 122945 KiB | 38 | 0.000% |
| 100k | final | 30 ms / 31.417 ms | 181634 KiB | 122618 KiB | 38 | 0.000% |

The apples-to-apples shell harness does **not** meet `<=29 ms`: final medians are 30/31.5/30 ms. That is a strict target failure, not a pass. The host/window initialization floor dominates the measurement; startup changes did not produce a reproducible >=20% same-feature improvement at these scales in this harness. RSS ceilings pass at all three scales: final margins are 1076/1312/1682 KiB at 1k/50k/100k. The 50k overlap keeps two persistent pool worker threads (38 rather than 36), an explicit thread-count tradeoff; idle CPU median remains zero.

Raw CSVs and analysis are in [`../evidence/2027-01-01-posting-memory/perf/`](../evidence/2027-01-01-posting-memory/perf/).

### Real end-to-end UI query latency proxy

The real UI measurement is separate from reducer microbenchmarks. It types into the exact native window and polls cropped X11 captures until visible pixels change. It includes input delivery, application processing, rendering, capture, PNG encode, pixel comparison, and polling; it is therefore an upper bound, not frame-present latency.

| Measurement | Result |
|---|---:|
| realistic mixed 100k positive `owner-99998`, warm final-byte median | **99.3825 ms** |
| warm runs with positive visible pixel changes | 12/12 |
| warm final-byte range | 95.910–193.920 ms |
| no-input list capture-control median | 37.822 ms |
| cold-index third byte | 384.484 ms |

The warm median passes `<=111.739 ms`. Capture-control rows quantify part of harness cost but are not subtracted to claim exact application latency. Cold-index measurement includes synchronous first-index construction at the third byte and is reported separately rather than compared with warm queries. Raw CSV: [`../evidence/2027-01-01-posting-memory/perf/query-proxy-realistic.csv`](../evidence/2027-01-01-posting-memory/perf/query-proxy-realistic.csv).

### Thirty-minute active+idle soak

The exact validation binary ran two concurrent instances at physical geometry `1000x900`, one with the scaled 50k fixture and one with the scaled 100k fixture. During the first 15 minutes the harness sent real X11 keys every four seconds; during the final 15 minutes it left both windows idle. Samples every 30 seconds are archived in [`../evidence/2027-01-01-posting-memory/perf/soak-final/`](../evidence/2027-01-01-posting-memory/perf/soak-final/).

| Scale | Active realization after 60s warm sample | Fully idle RSS | Fully idle CPU | Threads |
|---:|---|---|---|---|
| 50k | 172124→172844 KiB (+720 KiB) | exactly flat 172856 KiB for 15 minutes | mean 0.0056%, median 0.000%, max interval 0.0333% | exactly 38 after startup |
| 100k | 181308→181496 KiB (+188 KiB) | exactly flat 181504 KiB for 15 minutes | mean 0.0033%, median 0.000%, max interval 0.0333% | exactly 38 after startup |

The strict post-active ceilings pass in this clean run: final idle `172856 KiB` is 992 KiB below `173848 KiB` at 50k, and `181504 KiB` is 1812 KiB below `183316 KiB` at 100k. The 50k margin is tight and should not be overgeneralized. Fully idle RSS span was exactly `0 KiB` for 15 minutes, CPU was far below `0.2%`, and thread counts were constant. An exploratory overlapping-window run was explicitly rejected and is not used as evidence; a rapid-key smaps probe is archived only as profiling context in `perf/active-memory-smaps-probe.txt`.

## TLS/security status

Production transport remains fail-closed. This round did not add TLS or weaken the prior audit. The first-party `tls`/`tls.io` boundary remains insufficient for production because the packages self-declare early pre-alpha/unaudited, OCSP/CRL revocation is absent, and independent cross-platform/root-store/constant-time assurance is unavailable. No custom crypto, certificate-verification bypass, real Gmail/IMAP/SMTP/OAuth endpoint, credential, account, user mail, delivery, deploy, merge, or external transfer was used. Exact requirements remain in [`transport-readiness-dec31.md`](transport-readiness-dec31.md) and [`tls-boundary-audit.md`](tls-boundary-audit.md).

## Native physical evidence

Exact final matrix result: **111 PASS / 0 FAIL / 3 BLOCKED across 114 rows**. The blocked rows are true OS-theme following (unsupported OS theme query), external AT-SPI tree inspection in this X11/VNC harness, and exact input-to-present timing. They are not counted as passes.

The interaction matrix was rerun on the exact final binary. Personal inspection covered the key corrected composer/draft lifecycle, Sent projection, realistic positive indexed search, narrow single-pane/discard flow, settings/accessibility, offline/failure states, and virtual-scroll/search evidence. The narrow dirty-composer confirmation uses the untruncated `Keep` action, confirming Discard shows the truthful local discard flow, and the subsequent narrow Drafts scope contains only the pre-existing provider-migration draft rather than the discarded narrow physical draft. Composer send/resume/Sent evidence is genuine final-binary capture; the Sent folder shows the locally completed synthetic item and explicitly states that nothing left the device.

Ninety-three interaction PNGs are hash-listed in [`../evidence/2027-01-01-posting-memory/native/evidence/shots-sha256.txt`](../evidence/2027-01-01-posting-memory/native/evidence/shots-sha256.txt). Every PNG reference in the matrix resolves on disk (`referenced_pngs=118 unique=103 missing=0`; static and interaction references included). Static width/theme captures were regenerated at 320/390/768/1280/1440/1920 in dark and light.

The first copied static-before set was rejected because the prior harness had inherited a 1k `BLOODMAIL_FIXTURE` environment. Fresh exact baseline static images were recaptured from binary `8a98658b6ce268c64e5ef5a2b588214f8de33d9e566e40180b1fcdd3ef437f94` with `BLOODMAIL_FIXTURE` unset, using the same geometry/theme/config procedure as the final binary. All 12 final before/after width/theme pairs are byte-identical, as expected for a non-cosmetic runtime/data-structure round; exact hashes are in [`../evidence/2027-01-01-posting-memory/native/evidence/static-sha256.txt`](../evidence/2027-01-01-posting-memory/native/evidence/static-sha256.txt).

Interaction captures cover compose, draft resume, thread/selection, folder/account switching, keyboard navigation, empty/offline/error/loading states, attachment preview/export, local mock transport states, settings/accessibility, narrow single-pane navigation, search, multi-select, archive/trash/undo, responsive layouts, and virtual scrolling.

Row-level evidence is in [`../evidence/2027-01-01-posting-memory/native/physical/matrix.md`](../evidence/2027-01-01-posting-memory/native/physical/matrix.md); raw captures, hashes, driver scripts, and verification notes are in [`../evidence/2027-01-01-posting-memory/native/`](../evidence/2027-01-01-posting-memory/native/).

## Honest limitations

- startup remains a window-visibility proxy rather than frame-present timing; the required apples-to-apples shell harness misses `<=29 ms` at all three scales, so the startup target is a measured failure/host-floor blocker;
- broad hosted CI p95 is jitter-sensitive: one exact run missed the strict target and one exact rerun passed it; local sustained n=120 p95 also missed, so the pass is not represented as a large or uniform reproducible margin;
- the 50k/100k startup overlap keeps two persistent `PoolTasks` worker threads (38 total rather than 36 at 1k), an explicit thread-count tradeoff;
- warm general indexed queries are fast, but incremental update/delete remains much more expensive than queries because posting entries must be removed for edited/deleted text; hosted CI passes the strict warm-incremental target, while the archived local sustained n=40 run does not;
- process first-use index memory remains substantial even after the measured reduction; exact deltas are reported rather than hidden;
- exact input-to-present timing remains unsupported without correlated input/frame-present timestamps;
- macOS/Windows runtime validation remains blocked without real authorized machines;
- live platform IME/Cyrillic committed input remains blocked in this Linux VNC harness;
- exact public render-node/allocation counters remain unsupported in Blood 0.0.26;
- OS theme query is unsupported in Blood 0.0.26;
- synthetic loopback readiness is not provider interoperability proof;
- real Gmail/IMAP/SMTP/OAuth/network/send remain disabled pending the exact upstream evidence in [`transport-readiness-dec31.md`](transport-readiness-dec31.md).
