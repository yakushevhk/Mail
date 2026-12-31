# Native physical evidence — December 31 transport-readiness milestone

Exact application source: `27d446a7eaf9f5f4c2400087321125701b0fe2f7`  
Exact tested binary SHA256: `3d5efed7173d44ad6c86e219e807f034de409aedcd617061f9b186d4464f2c15`

All captures are real native X11 windows of the deterministic synthetic fixture. They are not generated mockups. No real account, credential, OAuth flow, mail content, network endpoint, or external send was used.

- `static-before/` — exact baseline application `6e43d0c39f164dc4bf4693e04a9fc9c91278d091`, widths 320/390/768/1280/1440 in dark/light.
- `static-after/` — exact final application `27d446a7eaf9f5f4c2400087321125701b0fe2f7`, same widths/themes.
- `shots/` — interaction/state captures for the exact final binary.
- `physical/matrix.md` — row-by-row PASS/BLOCKED accounting.
- `evidence/` — binary hashes, exported synthetic attachment sample, and final `strace` network evidence.
- `drivers/` — shell drivers used for the physical interaction captures; they are archived for provenance, not as product code.

The before/after static pairs are expected to look identical: this milestone intentionally did not make another cosmetic-only redesign. They are in fact byte-identical for each width/theme because the fixture uses fixed timestamps, the native chrome is deterministic, and no drawing code changed between those two application commits. They are not copied after the fact: `static-before/` and `static-after/` were captured in separate exact-binary passes; the capture stderr log is retained in `evidence/static-matrix-capture.err`. The milestone changes are transport-readiness, search/index, allocation, embedded-fixture, and idle-loop behavior.
