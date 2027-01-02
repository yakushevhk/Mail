#!/usr/bin/env bash
set -euo pipefail

usage() {
    cat <<'USAGE'
Usage: scripts/package_release.sh --binary PATH [--version VERSION] [--out DIR]

Create an unsigned portable Linux release-candidate archive from an exact
validated BloodMail binary. The script does not publish, sign, deploy, or
install anything system-wide.
USAGE
}

binary=""
version="0.1.0-rc.1"
out="dist"
while [ "$#" -gt 0 ]; do
    case "$1" in
        --binary) binary="${2:?missing binary path}"; shift 2 ;;
        --version) version="${2:?missing version}"; shift 2 ;;
        --out) out="${2:?missing output directory}"; shift 2 ;;
        -h|--help) usage; exit 0 ;;
        *) echo "unknown argument: $1" >&2; usage >&2; exit 2 ;;
    esac
done

if [ -z "$binary" ] || [ ! -x "$binary" ]; then
    echo "error: --binary must point to an executable validated binary" >&2
    exit 2
fi
if [ "$(uname -s)" != "Linux" ]; then
    echo "error: portable packaging is currently validated only on Linux" >&2
    exit 2
fi

arch="$(uname -m)"
name="bloodmail-${version}-linux-${arch}"
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
out_dir="$out"
mkdir -p "$out_dir"
out_dir=$(cd "$out_dir" && pwd)
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
root="$stage/$name"
mkdir -p "$root/bin" "$root/share/doc/bloodmail/docs"

install -m 0755 "$binary" "$root/bin/bloodmail"
install -m 0644 "$repo_root/README.md" "$root/share/doc/bloodmail/README.md"
install -m 0644 "$repo_root/CHANGELOG.md" "$root/share/doc/bloodmail/CHANGELOG.md"
install -m 0644 "$repo_root/LICENSE" "$root/share/doc/bloodmail/LICENSE"
for doc in installation.md troubleshooting.md security.md architecture.md providers.md performance.md screenshot-atlas.md release-checklist.md; do
    if [ -f "$repo_root/docs/$doc" ]; then
        install -m 0644 "$repo_root/docs/$doc" "$root/share/doc/bloodmail/docs/$doc"
    fi
done

cat > "$root/install.sh" <<'INSTALL'
#!/usr/bin/env bash
set -euo pipefail
prefix="${PREFIX:-$HOME/.local}"
mkdir -p "$prefix/bin" "$prefix/share/doc/bloodmail"
install -m 0755 "$(dirname "$0")/bin/bloodmail" "$prefix/bin/bloodmail"
rm -rf "$prefix/share/doc/bloodmail.tmp"
mkdir -p "$prefix/share/doc/bloodmail.tmp"
cp -R "$(dirname "$0")/share/doc/bloodmail/." "$prefix/share/doc/bloodmail.tmp/"
rm -rf "$prefix/share/doc/bloodmail"
mv "$prefix/share/doc/bloodmail.tmp" "$prefix/share/doc/bloodmail"
printf 'Installed BloodMail to %s/bin/bloodmail\n' "$prefix"
printf 'This is a deterministic demo build; real mail transport is disabled.\n'
INSTALL
chmod 0755 "$root/install.sh"

binary_sha=$(sha256sum "$root/bin/bloodmail" | awk '{print $1}')
source_sha=$(cd "$repo_root" && git rev-parse HEAD 2>/dev/null || printf 'unknown')
cat > "$root/RELEASE-METADATA.txt" <<META
name: BloodMail
version: $version
platform: linux-$arch
source_commit: $source_sha
binary_sha256: $binary_sha
transport: deterministic local demo only; real Gmail/IMAP/SMTP/OAuth disabled
signature: unsigned development archive
generated_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)
META

(
    cd "$root"
    sha256sum bin/bloodmail install.sh RELEASE-METADATA.txt share/doc/bloodmail/README.md share/doc/bloodmail/CHANGELOG.md share/doc/bloodmail/LICENSE > SHA256SUMS
)

mkdir -p "$out_dir"
tar -C "$stage" -czf "$out_dir/$name.tar.gz" "$name"
(
    cd "$out_dir"
    sha256sum "$name.tar.gz" > "$name.tar.gz.sha256"
)
printf '%s\n' "$out_dir/$name.tar.gz"
printf '%s\n' "$out_dir/$name.tar.gz.sha256"
