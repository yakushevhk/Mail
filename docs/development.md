# Development guide

## Prerequisites

- Blood `0.0.26`
- Clang 16 or newer
- Git

Install Blood from the official instructions at <https://blood-lang.org/>. The compiler and standard library must remain together; use the official installer or verified release archive.

## Compiler selection

Ubuntu 22.04 repositories may ship Clang 14, which is too old for Blood. A newer Clang can be installed from <https://apt.llvm.org/> and selected explicitly:

```sh
export BLOOD_CC=/usr/bin/clang-18
```

Verify the toolchain with a scratch package before working on BloodMail:

```sh
blood --version
blood new blood-smoke
cd blood-smoke
blood check
blood test
blood run
```

## Repository workflow

Run the fast inner loop after each edit:

```sh
blood test
```

Before committing:

```sh
blood check
blood lint
blood test
blood build
```

The project intentionally keeps domain logic independent from native UI code so most regressions can be caught without opening a window.

## Style expectations

- Prefer small, composable functions over stateful convenience wrappers.
- Keep provider wire types out of the UI.
- Use explicit capability checks for provider-specific behavior.
- Write deterministic tests for parsing, filtering, sorting, and synchronization state transitions.
- Keep user-visible copy clear and non-technical in the primary UI surface.
- Do not commit credentials, tokens, real mail exports, or personal fixtures.

## Commit style

Commits should explain architectural intent, not just file movement. A good commit body covers:

- what changed
- why the change is shaped this way
- what was validated
- known limitations or follow-up work

## Native UI notes

Blood's `ui` package is itself under active upstream development. Platform-specific failures should be isolated with a minimal reproduction before changing product code. Headless tests are preferred for logic; live-window validation is reserved for interaction and rendering behavior that cannot be verified otherwise.
