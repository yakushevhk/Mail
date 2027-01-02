set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-product-quality/native
bm_launch /tmp/bloodmail-pq-final10 /tmp/bmfinal-mime-error.prefs /tmp/bmfinal-mime-error.state "" fixtures/mime/malformed.eml
# Import the checked-in malformed synthetic fixture through the same Settings control.
bm_click 1245 25 1.2
xdotool mousemove --window "$BM_WID" 640 500
sleep 0.4
xdotool click 5
sleep 0.8
xdotool click 5
sleep 1.0
bm_click 857 649 1.6
bm_shot "$out/shots/mime-import-malformed-error.png"
bm_close
