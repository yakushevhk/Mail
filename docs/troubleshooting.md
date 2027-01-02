# Troubleshooting

This guide covers the validated Linux demo. It does not cover real mailbox connectivity because production transport is intentionally disabled.

## The window does not open

Check the terminal output first. On Linux, the native host requires a working display and Vulkan path. On minimal or headless systems, use a real X11 session or Xvfb plus software Vulkan for validation. A missing display, missing `wgpu-native`, or missing Vulkan driver is an environment failure, not a mailbox failure.

Useful checks:

```sh
echo "$DISPLAY"
vulkaninfo --summary 2>/dev/null | head
ldd ./bloodmail | grep -E 'wgpu|xcb|wayland|freetype|harfbuzz|fontconfig|xkbcommon'
```

## The window opens blank or very slowly on a VM

The validation VM uses software rendering. First-frame and input-to-visible measurements are upper-bound X11 capture timings, not exact compositor frame-present timings. Large rounded-rectangle fragment passes are known to dominate the software renderer floor; current renderer evidence is in [`validation-render-floor-jan02-linux.md`](validation-render-floor-jan02-linux.md).

Do not benchmark on a busy desktop if you need comparable numbers. Use the paired scripts in `scripts/` and read [`performance.md`](performance.md) before changing renderer code.

## Light theme looks wrong at startup

The Linux/Windows host clear optimization depends on startup theme polarity matching the native opaque clear. If a stale preference file or manual edit produces an unexpected value, remove the isolated test files and restart:

```sh
rm -f /tmp/bloodmail.prefs /tmp/bloodmail.prefs.bak \
      /tmp/bloodmail.state /tmp/bloodmail.state.bak
```

If the user switches theme at runtime, mismatched panes intentionally use explicit fills instead of depending on the host clear. High-contrast mode also always uses explicit fills.

## Keyboard shortcuts appear not to work

Plain-letter shortcuts are suppressed while a text field owns typing focus. Click a list/reader area or use a modifier shortcut first. Important shortcuts:

- `N`: new composer outside text editing
- `Ctrl/Cmd+2`: Calendar workspace
- Calendar mode: Left/Right period, `D`/`W`/`M` mode, Up/Down event selection, Escape close detail
- Mail mode: Up/Down selection, PageUp/PageDown paging, `U` read/unread, `S` star, `E` archive, Delete trash
- `Ctrl/Cmd+Enter`: local deterministic demo send while composing

Linux and Windows map Ctrl to the toolkit's Cmd modifier; see [`architecture.md`](architecture.md) for details.

## Calendar events are not my real events

Expected. Calendar is currently a deterministic local fixture surface. It does not use CalDAV, system calendars, invitations, recurrence, reminders, or live account sync. The boundary copy in the UI is intentional.

## Search does not find realistic lazy body text immediately

Realistic large fixtures use lazy body materialization. Reader correctness and searchable lazy-body behavior are covered by exact tests, but the search implementation remains synthetic and local. Check [`performance.md`](performance.md) and the product-quality validation report before assuming a regression.

## Draft or preference recovery behaves unexpectedly

Preference and draft state are versioned local files with atomic writes and backup recovery. Corrupted primary files should fall back to backups. For disposable validation, always set isolated paths:

```sh
BLOODMAIL_CONFIG=/tmp/bloodmail-test.prefs \
BLOODMAIL_STATE=/tmp/bloodmail-test.state \
./bloodmail
```

Do not point these variables at real application data unless you intentionally want to test migration/recovery.

## “Send demo” did not send mail

Expected. Demo send is a local deterministic state transition. It never uses SMTP, Gmail, network sockets, credentials, or a real recipient. This is a safety feature, not a bug.

## Attachment preview/export looks artificial

Generated demo attachments are deterministic stand-ins. Imported `.eml` fixture bytes are parsed locally and preserved for safe preview/export validation. Remote content is not fetched.

## CI passes locally but fails on GitHub or vice versa

Compare exact commits, Blood version, and command output. The canonical Linux regression runs:

```sh
BLOOD_CC=/usr/bin/clang-19 blood check
BLOOD_CC=/usr/bin/clang-19 blood lint
BLOOD_CC=/usr/bin/clang-19 blood test
BLOOD_CC=/usr/bin/clang-19 blood bench
BLOOD_CC=/usr/bin/clang-19 blood build --release
```

Do not call a commit green from local tests alone; verify the exact GitHub run SHA, status, conclusion, and job output.

## Reporting a bug

Include:

1. exact commit SHA and binary SHA256;
2. Linux distribution, display server, GPU/driver or software-rendering note;
3. exact command/environment variables;
4. whether synthetic or imported fixture data was used;
5. a screenshot or terminal log with secrets removed.

Never include real mail content, credentials, OAuth tokens, or personal data in an issue.
