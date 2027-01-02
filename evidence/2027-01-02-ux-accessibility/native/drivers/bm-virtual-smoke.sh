#!/usr/bin/env bash
set -euo pipefail
out=${1:?out}
. evidence/2027-01-02-ux-accessibility/native/drivers/bm-ui-lib.sh
mkdir -p "$out"
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmnext-virtual.prefs /tmp/bmnext-virtual.state 1000
bm_shot "$out/virtual-1k-initial.png"
bm_key Page_Down 1.2
bm_shot "$out/virtual-1k-pagedown.png"
for i in 1 2 3 4 5 6 7 8; do xdotool key --window "$BM_WID" Page_Down; sleep 0.12; done
sleep 1.0
bm_shot "$out/virtual-1k-deep.png"
bm_key Page_Up 1.0
bm_shot "$out/virtual-1k-pageup.png"
bm_click 775 25 0.8
bm_type 'Scaled conversation 500' 1.1
bm_shot "$out/virtual-1k-search.png"
bm_click 450 170 1.2
bm_shot "$out/virtual-1k-search-open.png"
bm_close
