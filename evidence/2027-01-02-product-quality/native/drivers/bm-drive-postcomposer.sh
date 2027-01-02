set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-product-quality/native
bm_launch /tmp/bloodmail-pq-final10 /tmp/bmfinal-post.prefs /tmp/bmfinal-post.state
bm_click 450 170 1.2
# Star/read toggles.
bm_key s 1.2
bm_key u 1.2
bm_shot "$out/shots/workflow-star-read-toggles.png"
# Archive and undo.
bm_key e 1.2
bm_shot "$out/shots/workflow-archive-undo.png"
bm_click 720 760 1.4
bm_shot "$out/shots/workflow-archive-undo-restored.png"
# Trash and undo.
bm_key Delete 1.2
bm_shot "$out/shots/workflow-trash-undo.png"
bm_click 720 760 1.4
bm_shot "$out/shots/workflow-trash-undo-restored.png"
# More menu and label action.
bm_click 1245 78 1.2
bm_shot "$out/shots/workflow-more-menu.png"
bm_click 827 145 1.4
bm_shot "$out/shots/workflow-label-action.png"
# Open attachment-bearing Elena thread, preview, explicit export arm/confirm.
bm_click 450 480 1.4
bm_shot "$out/shots/workflow-attachment-thread.png"
bm_click 1207 348 1.5
bm_shot "$out/shots/workflow-attachment-preview.png"
bm_click 832 514 1.4
bm_shot "$out/shots/workflow-attachment-export-armed.png"
bm_click 832 514 1.8
bm_shot "$out/shots/workflow-attachment-export-complete.png"
bm_key Escape 1.2
# Keyboard selection/page navigation.
bm_key Down 1.2
bm_shot "$out/shots/workflow-key-down.png"
bm_key Page_Down 1.2
bm_shot "$out/shots/workflow-key-pagedown.png"
bm_key Page_Up 1.2
bm_shot "$out/shots/workflow-key-pageup.png"
# Multi-select checkbox and bulk bar.
bm_click 295 170 1.2
bm_shot "$out/shots/workflow-multi-select.png"
# Splitter drag from list/reader boundary.
xdotool mousemove --window "$BM_WID" 660 400 mousedown 1 mousemove --window "$BM_WID" 720 400 mouseup 1
sleep 1.5
bm_shot "$out/shots/workflow-splitter-after.png"
bm_close
