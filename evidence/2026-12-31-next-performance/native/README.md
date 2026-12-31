# Native physical evidence — December 31 next performance

Exact interactive binary: `/tmp/bloodmail-37f4d45`  
SHA-256: `71211ba6cb0a6638b3c5c956fabebe2349f09013fe723d0f1d37094f22661b13`  
Application commit: `37f4d45994eeb56ea36d1d5c79729d33d8fc46c6`

All captures are real native X11 windows driven with isolated synthetic fixture,
config, and state files. They are not mockups or generated composites. Static
baseline captures use exact prior application `27d446a7eaf9f5f4c2400087321125701b0fe2f7`;
final captures use the exact binary above.

- `static-before/` and `static-after/` — 320/390/768/1280/1440/1920 px dark+light full-window pairs.
- `shots/` — physically driven interaction states, composer/draft/send flows, settings, search, accounts/folders, and exact 1k virtual scrolling.
- `physical/matrix.md` — row-by-row accounting: 110 PASS / 0 FAIL / 3 BLOCKED across 113 rows; blocked rows are never counted as passes.
- `drivers/` — archived shell drivers used for the physical captures.
- `evidence/` — binary/static hashes, driver logs, shot freshness/hash comparison/verification notes, exported synthetic attachment proof, and network-syscall audit output.

No real account, credential, OAuth token, public endpoint, user mail, external
content, or real send is represented.
