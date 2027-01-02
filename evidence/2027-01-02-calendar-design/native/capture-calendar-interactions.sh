#!/usr/bin/env bash
set -euo pipefail
BIN=$1; OUT=$2
export DISPLAY=${DISPLAY:-:0}
window_for_pid() {
  local pid=$1 wid
  for wid in $(xdotool search --name BloodMail 2>/dev/null || true); do
    if xprop -id "$wid" _NET_WM_PID 2>/dev/null | grep -q " = ${pid}$"; then printf '%s\n' "$wid"; return 0; fi
  done
  return 1
}
for width in 320 480 768 1280 1920; do
  for theme in dark light; do
    cfg="/tmp/bloodmail-calint-${width}-${theme}.prefs"; state="/tmp/bloodmail-calint-${width}-${theme}.state"
    rm -f "$cfg" "$cfg.bak" "$state" "$state.bak"
    printf 'version=3\ntheme=%s\ndensity=comfortable\nlist_width=396\nhigh_contrast=0\nzoom=100\n' "$theme" > "$cfg"
    BLOODMAIL_CONFIG="$cfg" BLOODMAIL_STATE="$state" "$BIN" >/tmp/bloodmail-calint.out 2>/tmp/bloodmail-calint.err & pid=$!
    sleep 2.4
    wid=""
    for _ in 1 2 3 4 5 6 7 8 9 10; do wid=$(window_for_pid "$pid" || true); [ -n "$wid" ] && break; sleep .2; done
    [ -n "$wid" ] || { echo "no window $width $theme" >&2; kill "$pid" 2>/dev/null || true; exit 1; }
    wmctrl -i -r "$wid" -e 0,0,0,"$width",800 || true
    sleep 1.0
    xdotool windowactivate "$wid" 2>/dev/null || true
    xdotool key ctrl+2
    sleep 1.1
    import -window "$wid" "$OUT/calendar-week-${width}-${theme}.png"
    xdotool key m
    sleep .8
    import -window "$wid" "$OUT/calendar-month-${width}-${theme}.png"
    xdotool key d
    sleep .5
    xdotool key Down
    sleep .8
    import -window "$wid" "$OUT/calendar-day-detail-${width}-${theme}.png"
    kill "$pid" 2>/dev/null || true
    wait "$pid" 2>/dev/null || true
  done
done
