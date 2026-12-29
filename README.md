# BloodMail

**A fast, native, privacy-conscious desktop mail client written in [Blood](https://blood-lang.org/).**

BloodMail is being built as a polished Gmail-first mail client for macOS, Windows, and Linux. It pairs Blood's memory-safe, zero-GC runtime with a native desktop UI and a provider-oriented mail architecture designed for Gmail today and standards-based IMAP/SMTP next.

> **Status:** early architecture and application shell. Blood itself is pre-alpha; cryptography and TLS in the Blood ecosystem are explicitly unaudited upstream. Do not use this repository for production mail yet.

![BloodMail inbox on Linux](assets/linux-inbox.png)

## Vision

Modern desktop mail should feel instant, calm, and trustworthy. BloodMail is designed around three principles:

1. **Native speed** — a retained native UI, local-first data flow, and aggressive use of incremental sync.
2. **Gmail without lock-in** — excellent Gmail support while keeping the provider boundary clean enough for generic IMAP/SMTP accounts.
3. **Transparent engineering** — documented architecture, testable domain logic, no hidden telemetry, and explicit security limitations.

## Planned experience

- Unified inbox across accounts
- Gmail labels, categories, stars, archive, trash, snooze, and muting
- Fast local search over synchronized metadata and bodies
- Three-pane desktop layout optimized for keyboard and mouse
- Rich composer with drafts, attachments, signatures, and undo history
- Offline-first reading, queueing, and conflict-tolerant synchronization
- Compact, comfortable, and wide layout density modes
- Native light and dark themes

## Platform support

| Platform | Current status | Notes |
|---|---:|---|
| Linux x86_64 | Development target | Blood native UI host under active upstream development |
| macOS arm64 | Planned development target | Native UI support exists in Blood; validation pending |
| Windows x86_64 | Planned experimental target | Blood Windows support is experimental upstream |

## Architecture

BloodMail is intentionally split into small, testable layers:

```text
┌─────────────────────────────────────────────────────┐
│ Native desktop UI                                   │
│ three-pane shell, composer, command surface         │
├─────────────────────────────────────────────────────┤
│ Application state                                   │
│ selection, navigation, sync status, drafts          │
├─────────────────────────────────────────────────────┤
│ Mail domain                                         │
│ messages, threads, labels, contacts, search, rules  │
├─────────────────────────────────────────────────────┤
│ Provider boundary                                   │
│ Gmail API, IMAP/SMTP, mock provider, capability map │
├─────────────────────────────────────────────────────┤
│ Local persistence                                   │
│ cache, indexes, credentials references, preferences │
└─────────────────────────────────────────────────────┘
```

Detailed documentation lives in [`docs/`](docs/):

- [Architecture](docs/architecture.md)
- [Provider integration strategy](docs/providers.md)
- [Gmail integration setup](docs/gmail-setup.md)
- [Security and privacy model](docs/security.md)
- [Development guide](docs/development.md)
- [Roadmap](docs/roadmap.md)

## Development

BloodMail uses Blood `0.0.26`. Linux native UI development requires Clang 19 or newer, `wgpu-native` v29, a Vulkan driver, and the Wayland/XCB/xkbcommon/FreeType/HarfBuzz/Fontconfig development packages documented in `docs/development.md`.

```sh
# Install Blood using the official instructions at https://blood-lang.org/
export PATH="$HOME/.local/blood:$PATH"

# Validate the package
blood check
blood lint
blood test

# Run the desktop application
blood run
```

On machines where `clang` is not the default compiler, point Blood at a supported binary:

```sh
BLOOD_CC=/usr/bin/clang-19 blood test
BLOOD_CC=/usr/bin/clang-19 blood run
```

See [docs/development.md](docs/development.md) for complete setup instructions.

## Contributing

The project is not yet open for external feature contributions because the architecture is still moving quickly. Issues describing desired workflows, interaction details, and provider compatibility requirements are welcome.

## License

MIT. See [LICENSE](LICENSE).
