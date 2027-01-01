set -euo pipefail
cd /home/ubuntu/repos/Mail
. evidence/2027-01-01-startup-render-ux/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-01-startup-render-ux/native
bm_launch /tmp/bloodmail-current /tmp/bmfinal-correct.prefs /tmp/bmfinal-correct.state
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
