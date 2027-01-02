# Development guide

## Prerequisites

- Blood `0.0.26`
- Clang 19 or newer for Linux native UI builds
- `wgpu-native` v29 when opening or rendering the Linux native UI
- Vulkan driver support
- Git

Install Blood from the official instructions at <https://blood-lang.org/>. The compiler and standard library must remain together; use the official installer or verified release archive.

## Compiler selection

Ubuntu 22.04 repositories may ship Clang 14, which is too old for Blood. A newer Clang can be installed from <https://apt.llvm.org/> and selected explicitly:

```sh
export BLOOD_CC=/usr/bin/clang-19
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

## Linux native UI dependencies

Blood's Linux UI host uses native Wayland/XCB windowing, Vulkan through `wgpu-native`, FreeType, HarfBuzz, Fontconfig, and DBus. On Ubuntu the development packages are:

```sh
sudo apt-get install \
  libwayland-dev libxcb1-dev libxcb-randr0-dev libxkbcommon-dev \
  libfreetype-dev libharfbuzz-dev libfontconfig-dev libdbus-1-dev \
  mesa-vulkan-drivers
```

Download the Linux x86_64 release archive for `wgpu-native` v29 and install it under `/usr/local` (the include layout must contain `include/webgpu/webgpu.h` and `include/webgpu/wgpu.h`, and the library path must contain `libwgpu_native.so`). Rebuild after changing these native dependencies; Blood intentionally treats them as part of the native link input.

A build can still typecheck and run pure tests without the window renderer, but `ui.run` exits with status `2` when `wgpu-native` is absent.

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
blood bench --samples 5
blood build
```

The project intentionally keeps domain logic independent from native UI code so most regressions can be caught without opening a window. Native interaction behavior still requires live-window validation; the current Linux matrix artifacts are summarized in `docs/performance.md`.

## Linux regression CI

`.github/workflows/linux-regression.yml` runs on the free public `ubuntu-24.04` GitHub-hosted runner. It downloads the official Blood 0.0.26 Linux x86-64 archive and `wgpu-native` v29.0.1.1 by exact SHA-256, installs Clang 19.1.7 from the official LLVM apt repository using a pinned repository-key hash and package version, fetches the lockfile-pinned Blood package receipts, then runs frozen check, lint, tests, deterministic benches, and a release build. The workflow uploads only small text evidence (versions, check/lint/test output, bench output, binary checksum); it does not redistribute source or dependency archives and does not use real mail credentials or network access.

Reproducible native evidence helpers:

```sh
# alternating baseline/current startup, RSS/PSS/thread, and idle-CPU samples
./scripts/measure_performance.sh /path/to/baseline-bloodmail ./bloodmail 20

# passive RSS/thread/CPU soak; use 30 for the release-evidence interval
./scripts/soak_process.sh ./bloodmail 30
python3 scripts/soak_concurrent_scales.py ./bloodmail --minutes 30 --scales 50000,100000

# deterministic light/dark, contrast, density, and zoom window atlas
./scripts/capture_accessibility_atlas.sh ./bloodmail assets

# alternating direct-XCB first-visible-content probes; n>=30 is used for release evidence
python3 scripts/profile_startup_events.py /path/to/baseline-bloodmail ./bloodmail --fixture 100000 --runs 30 --out /tmp/first-content.csv

# direct-XCB actual-input visible-change probes on a realistic mixed 100k fixture
python3 scripts/measure_query_capture_proxy.py ./bloodmail --fixture realistic:100000 --runs 12 --out /tmp/input-latency.csv

# unsigned portable Linux archive from an exact validated binary
scripts/package_release.sh --binary ./bloodmail --version 0.1.0-rc.1 --out dist

# optional diagnostic dynamic-library stage tracer (not linked into the app)
cc -O2 -shared -fPIC $(pkg-config --cflags freetype2 fontconfig harfbuzz xkbcommon xcb) \
  scripts/startup_stage_trace.c -o /tmp/bloodmail-stage-trace.so \
  -lxcb -lwgpu_native -lfontconfig -lfreetype -lharfbuzz -lxkbcommon -ldl -lpthread
```

These scripts use isolated `BLOODMAIL_CONFIG`/`BLOODMAIL_STATE` files and synthetic fixtures. `BLOODMAIL_SOAK_FIXTURE`, `BLOODMAIL_SOAK_CONFIG`, and `BLOODMAIL_SOAK_STATE` can isolate concurrent fixture-scale soak runs. The performance script waits for a newly created BloodMail window id, so pre-existing passive soak windows do not create false zero millisecond startup measurements. They do not access real accounts or networks. Direct-XCB timing helpers reduce observer cost but still report observable-capture upper bounds, not compositor frame-present timing.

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
