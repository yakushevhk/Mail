bm_launch() {
  local bin=$1 cfg=$2 state=$3 fixture=${4:-}
  pkill -f '^/tmp/bloodmail' 2>/dev/null || true
  sleep 0.3
  rm -f "$cfg" "$cfg.bak" "$state" "$state.bak"
  if [ -n "$fixture" ]; then
    DISPLAY=:0 BLOODMAIL_CONFIG="$cfg" BLOODMAIL_STATE="$state" BLOODMAIL_FIXTURE="$fixture" "$bin" >/tmp/bm-ui.out 2>/tmp/bm-ui.err &
  else
    DISPLAY=:0 BLOODMAIL_CONFIG="$cfg" BLOODMAIL_STATE="$state" "$bin" >/tmp/bm-ui.out 2>/tmp/bm-ui.err &
  fi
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
  [ -n "$BM_WID" ] || { echo no-window >&2; return 1; }
  wmctrl -i -r "$BM_WID" -e 0,0,0,1280,800 || true
  sleep 1
  xdotool windowactivate "$BM_WID" 2>/dev/null || true
  sleep 0.3
}
bm_click() { xdotool mousemove --window "$BM_WID" "$1" "$2" click 1; sleep "${3:-1.1}"; }
bm_key() { xdotool key --window "$BM_WID" "$1"; sleep "${2:-0.8}"; }
bm_type() { xdotool type --window "$BM_WID" --delay 15 "$1"; sleep "${2:-0.8}"; }
bm_shot() { import -window "$BM_WID" "$1"; }
bm_resize() { wmctrl -i -r "$BM_WID" -e 0,0,0,"$1","${2:-800}" || true; sleep 1.2; }
bm_close() { kill -KILL "$BM_PID" 2>/dev/null || true; wait "$BM_PID" 2>/dev/null || true; }
