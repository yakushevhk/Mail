set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-product-quality/native
bm_launch /tmp/bloodmail-pq-final10 /tmp/bmuxspace.prefs /tmp/bmuxspace.state
sleep 1
bm_click 290 205 1.2
bm_key Tab 0.8
bm_key Tab 0.8
bm_key space 1.2
bm_shot "$out/shots/ux-space-activates-focused-row.png"
bm_close
