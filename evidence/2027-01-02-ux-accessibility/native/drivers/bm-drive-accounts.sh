set -euo pipefail
cd /home/ubuntu/repos/Mail
. evidence/2027-01-02-ux-accessibility/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-ux-accessibility/native
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmfinal-accounts.prefs /tmp/bmfinal-accounts.state
bm_click 100 611 1.2
bm_shot "$out/shots/account-personal.png"
bm_click 100 644 1.2
bm_shot "$out/shots/account-work.png"
bm_click 100 678 1.2
bm_shot "$out/shots/account-empty.png"
bm_click 100 556 1.2
bm_shot "$out/shots/account-unified.png"
# Folder scopes.
bm_click 90 262 1.0
bm_shot "$out/shots/folder-starred.png"
bm_click 90 294 1.0
bm_shot "$out/shots/folder-sent.png"
bm_click 90 326 1.0
bm_shot "$out/shots/folder-drafts.png"
bm_click 90 358 1.0
bm_shot "$out/shots/folder-archive.png"
bm_click 90 422 1.0
bm_shot "$out/shots/folder-trash.png"
bm_click 90 232 1.0
bm_shot "$out/shots/folder-inbox-restored.png"
# Rail discoverability: collapse/restore sidebar, unread filter, refresh sync/cancel.
bm_click 25 111 1.2
bm_shot "$out/shots/rail-sidebar-collapsed.png"
bm_click 25 111 1.2
bm_shot "$out/shots/rail-sidebar-restored.png"
bm_click 25 179 1.2
bm_shot "$out/shots/rail-unread-filter.png"
bm_click 25 715 1.2
bm_shot "$out/shots/rail-refresh-syncing.png"
# Cancel control in the syncing banner, if visible at center-right reader/list boundary.
bm_click 1235 80 1.2
bm_shot "$out/shots/rail-refresh-cancel.png"
bm_close
