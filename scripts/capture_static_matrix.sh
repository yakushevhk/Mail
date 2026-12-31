#!/usr/bin/env bash
# Capture full native static inbox windows at the milestone widths/themes.
# This records real application windows; it does not synthesize or edit pixels.
set -euo pipefail
BIN=${1:?binary path required}
OUT=${2:?output directory required}
LABEL=${3:-after}
mkdir -p "$OUT"
export DISPLAY=${DISPLAY:-:0}
if xdotool search --name BloodMail >/dev/null 2>&1; then
  echo "existing BloodMail windows would invalidate capture" >&2
  exit 1
fi
window_for_pid() {
  local pid=$1 wid
  for wid in $(xdotool search --name BloodMail 2>/dev/null || true); do
    if xprop -id "$wid" _NET_WM_PID 2>/dev/null | grep -q " = ${pid}$"; then
      printf '%s\n' "$wid"
      return 0
    fi
  done
  return 1
}
for width in 320 390 768 1280 1440 1920; do
  for theme in dark light; do
    cfg="/tmp/bloodmail-static-${width}-${theme}.prefs"
    state="/tmp/bloodmail-static-${width}-${theme}.state"
    rm -f "$cfg" "$cfg.bak" "$state" "$state.bak"
    printf 'version=3\ntheme=%s\ndensity=comfortable\nlist_width=396\nhigh_contrast=0\nzoom=100\n' "$theme" > "$cfg"
    BLOODMAIL_CONFIG="$cfg" BLOODMAIL_STATE="$state" "$BIN" >/tmp/bloodmail-static-matrix.out 2>/tmp/bloodmail-static-matrix.err &
    pid=$!
    sleep 2.5
    wid=""
    for _ in 1 2 3 4 5 6 7 8 9 10; do
      wid=$(window_for_pid "$pid" || true)
      [ -n "$wid" ] && break
      sleep 0.2
    done
    [ -n "$wid" ] || { echo "window for pid $pid not found" >&2; kill "$pid" 2>/dev/null || true; exit 1; }
    wmctrl -i -r "$wid" -e 0,0,0,"$width",800 || true
    sleep 1.5
    import -window "$wid" "$OUT/static-${LABEL}-${width}-${theme}.png"
    kill "$pid" 2>/dev/null || true
    wait "$pid" 2>/dev/null || true
  done
done
