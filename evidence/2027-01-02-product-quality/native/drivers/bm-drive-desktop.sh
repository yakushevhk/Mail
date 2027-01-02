set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-product-quality/native
bm_launch /tmp/bloodmail-pq-final10 /tmp/bmfinal-desktop.prefs /tmp/bmfinal-desktop.state
bm_shot "$out/shots/workflow-desktop-initial.png"
# Search exact, empty, restored, broad, result selection, unread filter, sort.
bm_click 775 25 0.8
bm_type 'Design review' 1.0
bm_shot "$out/shots/workflow-search-exact.png"
bm_key ctrl+a 0.3
bm_type 'zz-no-such-conversation' 1.0
bm_shot "$out/shots/workflow-search-no-result.png"
bm_click 858 25 1.0
bm_shot "$out/shots/workflow-search-cleared.png"
bm_click 775 25 0.7
bm_type 'the' 1.0
bm_shot "$out/shots/workflow-search-broad.png"
bm_click 450 205 1.2
bm_shot "$out/shots/workflow-search-result-open.png"
bm_click 315 113 1.0
bm_shot "$out/shots/workflow-unread-filter.png"
bm_click 410 113 1.0
bm_shot "$out/shots/workflow-sort-toggle.png"
# Restore unfiltered list and open first thread.
bm_click 858 25 1.0
bm_click 450 170 1.0
# Collapse/expand conversation.
bm_click 1208 384 1.0
bm_shot "$out/shots/workflow-conversation-collapsed.png"
bm_click 1208 384 1.0
bm_shot "$out/shots/workflow-conversation-expanded.png"
# Reply/reply-all/forward composer prefills; close each unmodified composer.
bm_click 720 78 1.0
bm_shot "$out/shots/workflow-reply-composer.png"
bm_click 1232 102 1.5
bm_shot "$out/shots/workflow-composer-close-confirm.png"
bm_click_red_confirmation 1.5
bm_click 820 78 1.0
bm_shot "$out/shots/workflow-replyall-composer.png"
bm_click 1232 102 1.5
bm_click_red_confirmation 1.5
bm_click 915 78 1.0
bm_shot "$out/shots/workflow-forward-composer.png"
bm_click 1232 102 1.5
bm_click_red_confirmation 1.5
# Star/read toggles.
bm_key s 1.0
bm_key u 1.0
bm_shot "$out/shots/workflow-star-read-toggles.png"
# Archive and undo.
bm_key e 1.0
bm_shot "$out/shots/workflow-archive-undo.png"
bm_click 720 760 1.2
bm_shot "$out/shots/workflow-archive-undo-restored.png"
# Trash and undo.
bm_key Delete 1.0
bm_shot "$out/shots/workflow-trash-undo.png"
bm_click 720 760 1.2
bm_shot "$out/shots/workflow-trash-undo-restored.png"
# More menu and label action.
bm_click 1245 78 1.0
bm_shot "$out/shots/workflow-more-menu.png"
bm_click 827 145 1.2
bm_shot "$out/shots/workflow-label-action.png"
# Open attachment-bearing Elena thread, preview, explicit export arm/confirm.
bm_click 450 480 1.2
bm_shot "$out/shots/workflow-attachment-thread.png"
bm_click 1207 348 1.2
bm_shot "$out/shots/workflow-attachment-preview.png"
bm_click 832 514 1.0
bm_shot "$out/shots/workflow-attachment-export-armed.png"
bm_click 832 514 1.4
bm_shot "$out/shots/workflow-attachment-export-complete.png"
bm_key Escape 1.0
# Keyboard selection/page navigation.
bm_key Down 1.0
bm_shot "$out/shots/workflow-key-down.png"
bm_key Page_Down 1.0
bm_shot "$out/shots/workflow-key-pagedown.png"
bm_key Page_Up 1.0
bm_shot "$out/shots/workflow-key-pageup.png"
# Multi-select checkbox and bulk bar.
bm_click 290 205 1.0
bm_shot "$out/shots/workflow-multi-select.png"
# Splitter drag from list/reader boundary.
xdotool mousemove --window "$BM_WID" 660 400 mousedown 1 mousemove --window "$BM_WID" 720 400 mouseup 1
sleep 1.2
bm_shot "$out/shots/workflow-splitter-after.png"
bm_close
