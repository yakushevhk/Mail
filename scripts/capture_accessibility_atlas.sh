#!/usr/bin/env bash
# Capture deterministic native accessibility/theme atlas windows for documentation.
# Uses synthetic fixtures and isolated preference/state files only.
set -euo pipefail
BIN=${1:-./bloodmail}
OUT_DIR=${2:-assets}
export DISPLAY=${DISPLAY:-:0}
mkdir -p "$OUT_DIR"

capture_case() {
  local name=$1 theme=$2 density=$3 contrast=$4 zoom=$5 fixture=$6
  local prefs="/tmp/bloodmail-atlas-${name}.prefs"
  local state="/tmp/bloodmail-atlas-${name}.state"
  rm -f "$prefs" "$prefs.bak" "$prefs.tmp" "$state" "$state.bak" "$state.tmp"
  cat > "$prefs" <<EOF
version=3
theme=${theme}
density=${density}
list_width=396
high_contrast=${contrast}
zoom=${zoom}
EOF
  killall bloodmail 2>/dev/null || true
  sleep 0.3
  BLOODMAIL_CONFIG="$prefs" BLOODMAIL_STATE="$state" BLOODMAIL_FIXTURE="$fixture" "$BIN" >/tmp/bloodmail-atlas.out 2>/tmp/bloodmail-atlas.err &
  local pid=$!
  local win=''
  for _ in $(seq 1 100); do
    win=$(xdotool search --name BloodMail 2>/dev/null | tail -1 || true)
    [ -n "$win" ] && break
    sleep 0.05
  done
  if [ -z "$win" ]; then
    echo "failed to find BloodMail window for ${name}" >&2
    kill "$pid" 2>/dev/null || true
    return 1
  fi
  wmctrl -i -r "$win" -e 0,120,70,2320,1720 2>/dev/null || true
  sleep 1.8
  import -window "$win" "$OUT_DIR/${name}.png"
  kill "$pid" 2>/dev/null || true
  wait "$pid" 2>/dev/null || true
}

capture_case linux-atlas-light-standard light comfortable 0 100 100
capture_case linux-atlas-light-contrast light comfortable 1 100 100
capture_case linux-atlas-dark-standard dark comfortable 0 100 100
capture_case linux-atlas-dark-contrast dark comfortable 1 100 100
capture_case linux-atlas-light-zoom-compact light compact 0 130 100
capture_case linux-atlas-dark-zoom-roomy dark roomy 1 130 100
killall bloodmail 2>/dev/null || true
