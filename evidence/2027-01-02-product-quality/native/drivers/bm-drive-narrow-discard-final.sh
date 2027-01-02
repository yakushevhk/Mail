set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-product-quality/native
bm_launch /tmp/bloodmail-pq-final10 /tmp/bmfinal-narrowdiscard.prefs /tmp/bmfinal-narrowdiscard.state
bm_resize 320 800
bm_click 98 778 1.2
bm_click 180 72 0.5
bm_type 'mobile@example.com,' 0.5
bm_click 160 157 0.4
bm_type 'Narrow physical composer' 0.3
bm_click 160 300 0.4
bm_type 'Narrow line one.' 0.2
bm_key Return 0.2
bm_type 'Narrow line two.' 0.5
bm_click 75 515 1.0
bm_shot "$out/shots/narrow-composer-attachment.png"
bm_click 291 27 1.2
bm_shot "$out/shots/narrow-composer-close-confirm.png"
bm_click_red_confirmation 1.5
bm_shot "$out/shots/narrow-composer-discarded.png"
# Open the narrow menu after the toast fades and inspect Drafts: the discarded
# autosaved narrow draft must not remain as a thread row.
sleep 3.0
bm_click 28 778 1.0
bm_click 64 300 1.2
bm_shot "$out/shots/narrow-discard-drafts-scope.png"
bm_close
