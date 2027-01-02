#!/usr/bin/env bash
set -euo pipefail
unset BLOODMAIL_FIXTURE
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
bin=${1:-/tmp/bloodmail-pq-final8}
tag=${2:-before}
out=evidence/2027-01-02-product-quality/native/static-${tag}
mkdir -p "$out" evidence/2027-01-02-product-quality/native/evidence
launch_static() {
  local cfg=$1 state=$2 theme=$3
  rm -f "$cfg" "$cfg.bak" "$state" "$state.bak"
  cat > "$cfg" <<EOF_PREFS
version=3
theme=${theme}
density=comfortable
list_width=396
high_contrast=0
zoom=100
EOF_PREFS
  pkill -f '^/tmp/bloodmail' 2>/dev/null || true
  sleep 0.3
  DISPLAY=:0 BLOODMAIL_CONFIG="$cfg" BLOODMAIL_STATE="$state" "$bin" >/tmp/bm-pq-static.out 2>/tmp/bm-pq-static.err &
  BM_PID=$!
  BM_WID=""
  for i in $(seq 1 30); do
    for wid in $(xdotool search --name BloodMail 2>/dev/null || true); do
      if xprop -id "$wid" _NET_WM_PID 2>/dev/null | grep -q " = ${BM_PID}$"; then BM_WID=$wid; break; fi
    done
    [ -n "$BM_WID" ] && break
    sleep 0.2
  done
  [ -n "$BM_WID" ] || { echo no-window >&2; return 1; }
}
for width in 320 390 480 768 1280 1440 1920; do
  for theme in dark light; do
    cfg="/tmp/bm-pq-static-${width}-${theme}.prefs"
    state="/tmp/bm-pq-static-${width}-${theme}.state"
    launch_static "$cfg" "$state" "$theme"
    wmctrl -i -r "$BM_WID" -e 0,0,0,"$width",800 || true
    sleep 1.8
    xdotool windowactivate "$BM_WID" 2>/dev/null || true
    sleep 0.4
    import -window "$BM_WID" "$out/static-${tag}-${width}-${theme}.png"
    kill -KILL "$BM_PID" 2>/dev/null || true
    wait "$BM_PID" 2>/dev/null || true
  done
done
sha256sum "$out"/*.png | tee evidence/2027-01-02-product-quality/native/evidence/static-${tag}-sha256.txt
