# Calendar/design validation — Linux, 2 January 2027

This report covers the scoped independent calendar and mailbox visual-design iteration. It follows the renderer/content-surface commit and uses the public independent Bloodmail project only as a behavior/product reference. No reference source, artwork, icons, branding, logo, or other protected material is copied or redistributed.

## Implemented scope

- Added a deterministic local Calendar workspace with Day, Week, and Month modes.
- Added fixture events with title, account, day offset, start/end minute, location, and notes.
- Added wide and compact layouts: seven-column week grid where width permits, vertical agenda cards on compact widths, month grid on wide layouts, and truthful compact month event-count indicators instead of one-character vertical event-title columns.
- Added event detail cards with time, date, account email, location, notes, close control, empty state, and unavailable-event recovery copy.
- Added unified/per-account calendar fixture filtering so account selection does not leak other accounts' fixture events.
- Added workspace keyboard behavior: Ctrl/Cmd+2 opens Calendar, Left/Right navigate periods, D/W/M choose modes in Calendar, Up/Down step through visible events, and Escape closes event detail.
- Added a compose-forward sidebar and truthful label chips to the mailbox design iteration. Product/Operations labels come from model data or deterministic scaled-fixture labels; compact phone rows use deliberate short `Prod`/`Ops` chip copy rather than vertically wrapped or accidentally cropped labels.
- Updated architecture and independent competitive-gap documentation.

The calendar is intentionally disclosed as a deterministic local fixture. It does not claim CalDAV, live system-calendar integration, recurrence, invitations, editing, notifications, or real account synchronization.

## Automated validation

Exact implementation-tree results:

```text
blood check  — pass
blood lint   — 0 findings
blood test   — 221/221 pass
blood bench  — 31/31 benchmark entry points pass
release build — pass
```

Validation binary SHA-256:

```text
b61fe9e37a6131fef1df469f03b9764734ac5d65f299fcfb0dd5516b6c8229e2
```

Regression coverage includes:

- wide week-grid event node and detail accessibility content;
- compact vertical-agenda event node and detail accessibility content;
- Day and Month mode navigable fixture content;
- unified/per-account fixture isolation;
- direct reducer keyboard stepping, wraparound, Day filtering, and Escape close behavior;
- input-driven Ctrl/Cmd+2 workspace switching, Day mode, Down event selection, and Escape close behavior;
- truthful materialized/scaled label-chip model data;
- existing 210 renderer, search, composer, transport-boundary, MIME, accessibility, responsive, and performance tests.

## Real native captures

Final captures are stored in `../evidence/2027-01-02-calendar-design/native/`:

- `static-after-320/390/480/768/1280/1440/1920-dark/light.png` mailbox static windows;
- `calendar-week-320/480/768/1280/1920-dark/light.png` real keyboard-driven Calendar week/agenda captures;
- `calendar-month-320/480/768/1280/1920-dark/light.png` real keyboard-driven Month captures;
- `calendar-day-detail-320/480/768/1280/1920-dark/light.png` real keyboard-driven Day/detail captures.

Capture provenance: real X11 application windows driven with keyboard input on the validation display, unmodified except for lossless file storage. They are not mockups or edited composites.

## Manual visual review results

Reviewed real captures at 320/480/768/1280/1920 in dark and light. Concrete defects found and fixed during the iteration:

1. Label chips initially wrapped one character per line in narrow rows and expanded row height. Fixed with bounded chip geometry.
2. Full `Product`/`Operations` chips consumed too much phone-row subject width. Fixed with deliberate compact `Prod`/`Ops` copy on phone-width rows; desktop panes retain full labels.
3. Compact Month initially squeezed event titles into vertical one-character columns. Fixed with compact event-count indicators; users open a day for titles/details.
4. Compact mode buttons initially ellipsized into `D...`/`...` fragments. Fixed with compact full-label buttons using reduced padding rather than inaccessible one-letter accessible names.

Remaining visual limitations are documented rather than hidden: compact period copy may wrap to two lines at 320px; Day mode is intentionally simple and sparse; Month compact mode is an indicator grid rather than a title grid; the calendar has no editing or recurrence model yet.

## Exact-head performance evidence

Calendar does not participate in the mail list/search hot path unless the Calendar workspace is visible. Exact paired input-to-visible validation was run after the final binary was produced, with no compile/capture validation running concurrently:

| Fixture / positive query | exact final10 baseline median/p95 | exact current median/p95 | paired median delta | verdict |
|---|---:|---:|---:|---|
| realistic 100k / `owner-99998` | 45.663 / 67.188 ms | 25.687 / 32.761 ms | -21.553 ms | PASS ≤60 ms p95 |
| realistic 250k / `owner-249998` | 41.335 / 61.342 ms | 21.956 / 37.578 ms | -18.224 ms | PASS ≤60 ms p95 |

Raw evidence: `../evidence/2027-01-02-calendar-design/perf/paired100k.csv`, `paired250k.csv`, and `paired-summary.txt`. These are input-to-visible upper-bound X11 observable-capture timings, not exact compositor/frame-present timings. One 250k pair has a positive outlier (`+33.6 ms`), so the median improvement is not a per-frame guarantee. A fresh 60-minute active+idle soak remains required before release-candidate performance claims for this exact head.

## Portable package validation

`scripts/package_release.sh --binary /tmp/bloodmail-calendar-final --version 0.1.0-rc.1 --out /tmp/bm-release-package-test` produced an unsigned portable Linux archive. The outer archive checksum verified, the archive extracted into a clean disposable directory, internal `SHA256SUMS` verified, `install.sh` installed into a disposable user prefix without sudo, and the installed binary matched the exact validated binary byte-for-byte. Evidence is in `../evidence/2027-01-02-calendar-design/package/`. This is packaging-smoke evidence only, not a signed release or publication.

## Limitations

- No CalDAV, live calendar accounts, system-calendar integration, invitations, recurrence, editing, drag-and-drop, reminders, or notifications.
- No real mail accounts, credentials, user mail, external transport, live sends, deployment, or merge.
- Exact frame-present timing, macOS/Windows runtime validation, external AT-SPI/Orca validation, OS theme query, and live IME remain blocked or unavailable.
- Static and interaction screenshots prove Linux/X11 behavior only.
