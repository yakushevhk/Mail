#!/usr/bin/env bash
set -euo pipefail
cd /home/ubuntu/repos/Mail
. evidence/2027-01-02-ux-accessibility/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-ux-accessibility/native
pkill -f '^/tmp/bloodmail' 2>/dev/null || true
sleep 0.3
DISPLAY=:0 BLOODMAIL_CONFIG=/tmp/bmfix-composer.prefs BLOODMAIL_STATE=/tmp/bmret-composer.state /tmp/bloodmail-jan02-ux-final >/tmp/bmfix.out 2>/tmp/bmfix.err &
BM_PID=$!
sleep 2
BM_WID=""
for i in $(seq 1 20); do
  for wid in $(xdotool search --name BloodMail 2>/dev/null || true); do
    if xprop -id "$wid" _NET_WM_PID 2>/dev/null | grep -q " = ${BM_PID}$"; then BM_WID=$wid; break; fi
  done
  [ -n "$BM_WID" ] && break
  sleep 0.2
done
[ -n "$BM_WID" ] || { echo no-window >&2; exit 1; }
wmctrl -i -r "$BM_WID" -e 0,0,0,1280,800 || true
sleep 1
xdotool windowactivate "$BM_WID" 2>/dev/null || true
sleep 0.3
bm_click 90 326 1.4
bm_click 450 280 1.2
bm_click 735 400 1.6
bm_shot "$out/shots/draft-resumed.png"
xdotool key --window "$BM_WID" ctrl+Return; sleep 2.0
bm_shot "$out/shots/composer-send-demo.png"
bm_click 90 294 1.5
bm_shot "$out/shots/sent-folder-after-send.png"
bm_close
