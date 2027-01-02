set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-product-quality/native
bm_launch /tmp/bloodmail-pq-final10 /tmp/bmfinal-settings.prefs /tmp/bmfinal-settings.state
# Settings open and appearance controls.
bm_click 1245 25 1.3
bm_shot "$out/shots/settings-open.png"
bm_click 912 205 1.2
bm_shot "$out/shots/settings-theme-light.png"
bm_click 940 119 1.2
bm_shot "$out/shots/inbox-light-theme.png"
bm_click 1245 25 1.2
bm_click 912 205 1.2
bm_shot "$out/shots/settings-theme-dark.png"
bm_click 897 266 1.0
bm_click 927 329 1.0
bm_click 916 394 1.2
bm_shot "$out/shots/settings-accessibility-toggled.png"
# Sync state: Ready -> Syncing -> Offline -> Failed.
bm_click 926 581 1.2
bm_shot "$out/shots/settings-syncing.png"
bm_click 926 581 1.2
bm_shot "$out/shots/settings-offline.png"
bm_click 940 119 1.2
bm_shot "$out/shots/offline-banner.png"
bm_click 1245 25 1.2
bm_click 926 581 1.2
bm_shot "$out/shots/settings-failed.png"
bm_click 940 119 1.2
bm_shot "$out/shots/failure-banner.png"
# Truthful local retry/reconnect control.
bm_click 1204 25 1.5
bm_shot "$out/shots/reconnect-failure-retry.png"
# Reopen settings and scroll to MIME/import/diagnostics section.
bm_click 1245 25 1.2
xdotool mousemove --window "$BM_WID" 640 500
sleep 0.4
xdotool click 5
sleep 0.8
xdotool click 5
sleep 1.0
bm_shot "$out/shots/settings-scrolled.png"
bm_click 857 649 1.5
bm_shot "$out/shots/mime-import-embedded-success.png"
bm_click 895 594 1.2
bm_shot "$out/shots/fixture-scale-cycle.png"
bm_close
