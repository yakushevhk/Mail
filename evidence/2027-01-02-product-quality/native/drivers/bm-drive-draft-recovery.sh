set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-product-quality/native
cfg=/tmp/bmfinal-draft-recovery.prefs
state=/tmp/bmfinal-draft-recovery.state
bm_launch /tmp/bloodmail-pq-final10 "$cfg" "$state"
bm_key ctrl+n 1.0
bm_click 900 145 0.5
bm_type 'recovery@example.com,' 0.4
bm_click 900 327 0.4
bm_type 'Restart recovery draft' 0.3
bm_click 900 487 0.4
bm_type 'This body must survive process restart.' 1.4
bm_shot "$out/shots/draft-recovery-before-restart.png"
bm_close
bm_relaunch /tmp/bloodmail-pq-final10 "$cfg" "$state"
bm_click 90 322 1.2
bm_shot "$out/shots/draft-recovery-drafts-after-restart.png"
bm_click 450 290 1.3
bm_click 720 294 1.0
bm_shot "$out/shots/draft-recovery-resumed-after-restart.png"
bm_close
