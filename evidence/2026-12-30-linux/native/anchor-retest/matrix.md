# Focused anchor retest

Binary SHA256: `5cca39959eaad645084ef9ad9a33785e308ed8c9801b286508e05e5e806a909b` — exact match; no rebuild.
Working-tree commit reported by git: `4f2b8630b39b58aa96afde7cbca232b9beeb9475` (fix is present in the current source/working tree).
Fixture: `BLOODMAIL_FIXTURE=1000`; isolated config/state.

| # | Check | Result | Evidence |
|---:|---|---|---|
| 1 | Exact rebuilt binary hash | PASS | `binary-hash.txt` |
| 2 | Deep keyboard navigation/anchor precondition | PASS | `002_before_search_conv49_rows49-68.png` |
| 3 | Broad search preserving anchor while rows above are removed | PASS — conversation 49 remained pinned at top, rather than jumping to unrelated 41x rows | `003_search_anchor_conv49_preserved.png` |
| 4 | Clear search restores continuous list coherently around anchor | PASS — continuous rows roughly 49-68 restored | `004_clear_search_restored_conv49_rows49-68.png` |
| 5 | Continuous wheel scrolling smoke | PASS — rows roughly 51-70 appeared continuously | `005_smoke_wheel_rows51-70.png` |
| 6 | Single Down keyboard navigation smoke | PASS — conversation 51 selected/scrolled into view | `006_smoke_down_selected51.png` |

Note: one initial probe was invalid and discarded because `conversation 5` did not include the actual top viewport anchor conversation 44; it was not counted as an app result.
