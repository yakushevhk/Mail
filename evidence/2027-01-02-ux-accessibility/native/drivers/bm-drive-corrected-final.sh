set -euo pipefail
cd /home/ubuntu/repos/Mail
. evidence/2027-01-02-ux-accessibility/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-ux-accessibility/native
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmfinal-corrected.prefs /tmp/bmfinal-corrected.state
# Folder scopes: use measured row centers in the exact final 1280x800 layout.
bm_click 90 250 1.0
bm_shot "$out/shots/folder-starred.png"
bm_click 90 282 1.0
bm_shot "$out/shots/folder-sent.png"
bm_click 90 310 1.0
bm_shot "$out/shots/folder-drafts.png"
bm_click 90 338 1.0
bm_shot "$out/shots/folder-archive.png"
bm_click 90 394 1.0
bm_shot "$out/shots/folder-trash.png"
bm_click 90 216 1.0
bm_shot "$out/shots/folder-inbox-restored.png"
# Refresh cancellation: start sync and activate the banner Cancel control before completion.
bm_click 25 715 0.15
bm_click 548 157 1.0
bm_shot "$out/shots/rail-refresh-cancel.png"
bm_close
