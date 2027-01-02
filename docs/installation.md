# Installation and building from source

BloodMail is currently a pre-alpha native Linux demo with a cross-platform product architecture. This page separates what is validated today from what is only planned.

## Support matrix

| Platform | Build from source | Runtime validation | Installable artifact |
|---|---:|---:|---:|
| Linux x86_64 | Supported | Validated on X11/software Vulkan in this repository | Portable tar archive + optional user-local install script |
| macOS arm64 | Upstream Blood host exists | Not validated for BloodMail in the current environment | Not published |
| Windows x86_64 | Upstream Blood host is experimental | Not validated for BloodMail in the current environment | Not published |

Do not treat cross-compilation as runtime validation. Do not connect any build to a real mailbox; production transport is intentionally fail-closed.

## Linux runtime requirements

- x86_64 Linux with X11 or a Blood-compatible Wayland/X11 path
- Vulkan-capable driver; the validation host uses software Vulkan/lavapipe
- normal desktop libraries required by the upstream Blood Linux host (`wayland`, `xcb`, FreeType, HarfBuzz, Fontconfig, xkbcommon)

## Portable archive installation

Release-candidate packaging creates a portable archive shaped like:

```text
bloodmail-<version>-linux-x86_64/
  bin/bloodmail
  share/doc/bloodmail/...
  install.sh
  SHA256SUMS
```

Verify the archive before extracting it:

```sh
sha256sum -c bloodmail-<version>-linux-x86_64.tar.gz.sha256
tar -xzf bloodmail-<version>-linux-x86_64.tar.gz
cd bloodmail-<version>-linux-x86_64
sha256sum -c SHA256SUMS
```

Run directly:

```sh
./bin/bloodmail
```

Or install into a user-local prefix (default `~/.local`):

```sh
./install.sh
# or
PREFIX="$HOME/.local" ./install.sh
```

The installer does not use sudo, does not install system service units, does not create a real mail account, and does not migrate user data. Remove it by deleting `$PREFIX/bin/bloodmail` and `$PREFIX/share/doc/bloodmail`.

## Build requirements

BloodMail uses Blood `0.0.26` and Clang 19 or newer for Linux native development. The upstream Linux UI host requires `wgpu-native` v29 and its native text/window dependencies. See [`development.md`](development.md) for exact environment notes.

## Build and validate from source

```sh
git clone https://github.com/yakushevhk/Mail.git
cd Mail

BLOOD_CC=/usr/bin/clang-19 blood check
BLOOD_CC=/usr/bin/clang-19 blood lint
BLOOD_CC=/usr/bin/clang-19 blood test
BLOOD_CC=/usr/bin/clang-19 blood bench
BLOOD_CC=/usr/bin/clang-19 blood build --release -o bloodmail
./bloodmail
```

Useful deterministic fixture controls:

```sh
BLOODMAIL_FIXTURE=realistic:100000 ./bloodmail
BLOODMAIL_FIXTURE=realistic:250000 ./bloodmail
BLOODMAIL_CONFIG=/tmp/bloodmail.prefs BLOODMAIL_STATE=/tmp/bloodmail.state ./bloodmail
```

The fixture corpus is synthetic. It is safe for screenshots, benchmarks, and UI review because it contains no real mailbox data.

## Package a validated Linux binary

After building and validating the exact binary:

```sh
scripts/package_release.sh --binary /path/to/bloodmail --version 0.1.0-rc.1 --out dist
```

The script creates the portable archive, an archive-level SHA256 file, internal `SHA256SUMS`, and release metadata. It does not sign the artifact and does not publish it anywhere.

## Safety boundary

Real Gmail/IMAP/SMTP/OAuth access is disabled because upstream TLS/cryptography and platform credential storage have not passed the documented audit. The application uses deterministic local mail and calendar fixtures only. Do not bypass that boundary with personal credentials or production endpoints.
