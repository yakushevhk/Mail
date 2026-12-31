set -euo pipefail
cd /home/ubuntu/repos/Mail
. /tmp/bm-ui-lib.sh
out=evidence/2026-12-31-transport-readiness/native
bm_launch /tmp/bloodmail-27d446a /tmp/bmfixtrash.prefs /tmp/bmfixtrash.state
bm_click 90 410 1.0
bm_shot "$out/shots/folder-trash.png"
bm_close
