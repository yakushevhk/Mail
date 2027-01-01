# January 1 posting-memory evidence

This evidence tree archives the exact final validation artifacts for the adaptive posting-list, exact substring-correctness, startup, RSS, input-proxy, soak, and native physical matrix round.

- `perf/` — paired n=12 startup/RSS CSVs and analyses, exact CI logs/extracts for both attempts, focused benchmark output, first-use index RSS probes, input-to-visible-capture proxy CSV, local gates, target evaluation, profiling context, and the 30-minute active+idle soak.
- `native/shots/` — 93 exact native interaction captures.
- `native/static-before/` and `native/static-after/` — exact-width/theme native window captures. The before images were recaptured from the exact `108e5393` baseline binary with `BLOODMAIL_FIXTURE` unset after an initially copied prior set was rejected for fixture-environment contamination.
- `native/physical/matrix.md` — row-by-row PASS/FAIL/BLOCKED matrix: 111 PASS / 0 FAIL / 3 BLOCKED across 114 rows.
- `native/evidence/` — binary hashes, capture hashes, static before/after byte-identity proof, matrix reference check, driver logs, and harness notes.
- `native/drivers/` — the physical capture drivers used for the matrix and static pairs.

All data is deterministic synthetic fixture data. No real account, credential, OAuth token, user mail, external mail endpoint, production setting, merge, deployment, or paid runner is involved.
