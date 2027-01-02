# Platform validation boundary — January 2, 2027 (Linux)

**Status:** Linux/X11 is the only physically validated platform in this milestone. macOS and Windows runtime validation remains unavailable in this session: no macOS/Windows host, hardware, credential, paid runner, child session, or external service is available or permitted. These platforms are therefore explicitly unvalidated rather than implicitly passed.

## Exact frame-present measurement

The closest server-visible Linux signal investigated is X11 Present `CompleteNotify`. The measurement-only probe in `scripts/xcb_present_probe.c` now validates its own event selection and wire decoding with `xcb_present_notify_msc`:

```text
complete serial=424242 ust=161503822438 local=161503823518 kind=1 mode=0 window=56623104
```

The same corrected listener observed **no** normal pixmap-completion events during a 4.5 second real-input probe that caused visible repaints. Because the self-test event was received and decoded, the absence is attributed to the X server/upstream presentation path rather than simple event-selection failure. Exact input-to-visible scanout/frame-present timing remains **blocked**.

Current performance reports therefore use two clearly labeled upper-bound proxies:

- direct XCB pixel capture, normally 1–3 ms of observer cost;
- an LD_PRELOAD `wgpuSurfacePresent` tracer, which measures present call start/end but not compositor scanout.

Neither is represented as exact frame-present timing.

## OS theme query

Blood 0.0.26 Linux shell state contains an application-set `theme_light` value, but the Linux backend has no xsettings/`org.freedesktop.appearance/color-scheme`/desktop dark-style query in the inspected source. `System` therefore remains a documented dark fallback in the application; true OS-theme following is **blocked upstream**, not silently claimed.

## IME and Unicode input

The Wayland backend contains optional `zwp_text_input_v3` integration, but this validation host has no Wayland session (`WAYLAND_DISPLAY` is unset and no Wayland socket exists). The X11 backend contains no `XOpenIM`/`XCreateIC`/XIM integration in the inspected Blood 0.0.26 source. Live native IME composition on Linux X11 is therefore **blocked upstream/platform-unavailable**.

Synthetic Unicode input through `xdotool` is not accepted as proof of application corruption: upstream XKB handling notes that map notifications do not carry the keysym payload at send time and that a remap restored before drain cannot be recovered. A controlled 200 ms typing cadence produced correct Cyrillic in the harness; rapid synthetic Unicode keymap remapping can produce false corruption. IME correctness still requires a real compositor/input-method platform test.

## AT-SPI / screen-reader interoperability

Linux AT-SPI is upstream-disabled in Blood 0.0.26: `UI_LINUX_A11Y_ENABLED` is `0`, and the adapter comment says `UI_CAP_A11Y` remains gated off until full `org.a11y.Bus` object registration and signal payloads are wired. The validation environment additionally lacks `pyatspi` and shows no AT-SPI bus entries. External screen-reader tree inspection is therefore **blocked**.

Application-internal semantic labels, roles, selectable/selected state, focus geometry, keyboard activation, and visible focus evidence remain validated through unit tests and physical screenshots, but platform assistive-technology interoperability is not claimed.

## CPU profiling

`perf_event_paranoid` is `4` on the validation host and `perf stat` exits with an observability permission error. Hardware/CPU-counter attribution is unavailable; performance evidence uses wall-clock timestamps, `/proc` CPU ticks/RSS, direct XCB capture, and syscall/present tracing instead.

## Cross-platform statement

| platform | status |
| --- | --- |
| Linux X11/VNC software rendering | physically validated; exact frame-present still blocked |
| Linux Wayland IME | unavailable in this session; no compositor/socket |
| Linux AT-SPI | upstream-disabled and host inspection unavailable |
| macOS | unavailable host; not validated |
| Windows | unavailable host; not validated |

No blocked row is counted as a pass, and no static mockup is used as a substitute for real native evidence.
