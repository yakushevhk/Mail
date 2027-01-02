#!/usr/bin/env bash
# Isolated 480 px responsive compose/search capture. This does not use
# bm_launch or pkill, so it can run without terminating concurrent measurement
# processes. Xvfb is still a real native X11 window path, but it is disclosed
# separately from the normal X11/VNC physical matrix host.
set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
bin=${1:-/tmp/bloodmail-pq-final10}
display_num=${2:-99}
out=evidence/2027-01-02-product-quality/native
cfg=/tmp/bmux-responsive-480-xvfb.prefs
state=/tmp/bmux-responsive-480-xvfb.state
rm -f "$cfg" "$cfg.bak" "$state" "$state.bak"
if ! DISPLAY=":$display_num" xdotool getdisplaygeometry >/dev/null 2>&1; then
  Xvfb ":$display_num" -screen 0 1000x900x24 >/tmp/bm-xvfb-${display_num}.log 2>&1 &
  xvfb_pid=$!
  sleep 1
else
  xvfb_pid=
fi
DISPLAY=":$display_num" BLOODMAIL_CONFIG="$cfg" BLOODMAIL_STATE="$state" "$bin" >/tmp/bm480-xvfb.out 2>/tmp/bm480-xvfb.err &
pid=$!
wid=
for i in $(seq 1 30); do
  for cand in $(DISPLAY=":$display_num" xdotool search --name BloodMail 2>/dev/null || true); do
    if DISPLAY=":$display_num" xprop -id "$cand" _NET_WM_PID 2>/dev/null | grep -q " = ${pid}$"; then wid=$cand; break; fi
  done
  [ -n "$wid" ] && break
  sleep 0.2
done
[ -n "$wid" ] || { echo no-window >&2; kill -KILL "$pid" 2>/dev/null || true; exit 1; }
DISPLAY=":$display_num" xdotool windowsize "$wid" 480 800
sleep 1.2
DISPLAY=":$display_num" xdotool windowactivate "$wid" 2>/dev/null || true
DISPLAY=":$display_num" xdotool mousemove --window "$wid" 160 24
sleep 0.1
DISPLAY=":$display_num" xdotool click 1
sleep 0.8
DISPLAY=":$display_num" xdotool type --delay 15 'Design review'
sleep 1.2
DISPLAY=":$display_num" import -window "$wid" "$out/shots/ux-search-480.png"
DISPLAY=":$display_num" xdotool key ctrl+a
sleep 0.2
DISPLAY=":$display_num" xdotool key BackSpace
sleep 0.7
DISPLAY=":$display_num" xdotool mousemove --window "$wid" 151 778
sleep 0.1
DISPLAY=":$display_num" xdotool click 1
sleep 1.3
DISPLAY=":$display_num" import -window "$wid" "$out/shots/ux-compose-480.png"
kill -KILL "$pid" 2>/dev/null || true
wait "$pid" 2>/dev/null || true
if [ -n "$xvfb_pid" ]; then kill "$xvfb_pid" 2>/dev/null || true; fi
