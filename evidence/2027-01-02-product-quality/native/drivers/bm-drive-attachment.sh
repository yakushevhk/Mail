set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-product-quality/native
bm_launch /tmp/bloodmail-pq-final10 /tmp/bmfinal-correct.prefs /tmp/bmfinal-correct.state
# Correct attachment row selection and preview/export flow.
bm_click 450 610 1.4
bm_shot "$out/shots/workflow-attachment-thread.png"
bm_click 1197 345 1.6
bm_shot "$out/shots/workflow-attachment-preview.png"
bm_click 832 514 1.4
bm_shot "$out/shots/workflow-attachment-export-armed.png"
bm_click 832 514 1.8
bm_shot "$out/shots/workflow-attachment-export-complete.png"
bm_close
