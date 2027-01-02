bm_launch() {
  local bin=$1 cfg=$2 state=$3 fixture=${4:-} mime_fixture=${5:-}
  pkill -f '^/tmp/bloodmail' 2>/dev/null || true
  sleep 0.3
  rm -f "$cfg" "$cfg.bak" "$state" "$state.bak"
  if [ -n "$mime_fixture" ]; then
    DISPLAY=:0 BLOODMAIL_CONFIG="$cfg" BLOODMAIL_STATE="$state" BLOODMAIL_FIXTURE="$fixture" BLOODMAIL_MIME_FIXTURE="$mime_fixture" "$bin" >/tmp/bm-ui.out 2>/tmp/bm-ui.err &
  elif [ -n "$fixture" ]; then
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
bm_relaunch() {
  local bin=$1 cfg=$2 state=$3 fixture=${4:-}
  pkill -f '^/tmp/bloodmail' 2>/dev/null || true
  sleep 0.3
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

bm_click() { xdotool mousemove --window "$BM_WID" "$1" "$2"; sleep 0.08; xdotool click 1; sleep "${3:-1.1}"; }
# Keyboard and text input use real focused XTest events. Window-directed
# xdotool events were observed to be ignored by this shell for navigation, so
# they are not sufficient interaction proof.
bm_key_now() { xdotool windowactivate "$BM_WID" 2>/dev/null || true; sleep 0.08; xdotool key "$1"; }
bm_key() { bm_key_now "$1"; sleep "${2:-0.8}"; }
bm_type() { xdotool windowactivate "$BM_WID" 2>/dev/null || true; sleep 0.08; xdotool type --delay 15 "$1"; sleep "${2:-0.8}"; }
bm_shot() { import -window "$BM_WID" "$1"; }

# Discard confirmation buttons move vertically when draft-autosave status
# appears during the slow X11 repaint. Locate the actual destructive red
# button in a fresh capture instead of hard-coding one race-prone y coordinate.
bm_click_red_confirmation() {
  local scan=/tmp/bm-red-confirmation.png xy
  bm_shot "$scan"
  xy=$(python3 evidence/2027-01-02-product-quality/native/drivers/find-red-button-center.py "$scan" 2>/dev/null || true)
  [ -n "$xy" ] || return 1
  bm_click $xy "${1:-1.4}"
}
bm_resize() { wmctrl -i -r "$BM_WID" -e 0,0,0,"$1","${2:-800}" || true; sleep 1.2; }
bm_close() { kill -KILL "$BM_PID" 2>/dev/null || true; wait "$BM_PID" 2>/dev/null || true; }
