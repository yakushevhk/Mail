set -euo pipefail
cd /home/ubuntu/repos/Mail
. evidence/2027-01-02-ux-accessibility/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-ux-accessibility/native
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmuxspace.prefs /tmp/bmuxspace.state
sleep 1
bm_click 290 205 1.2
bm_key Tab 0.8
bm_key Tab 0.8
bm_key space 1.2
bm_shot "$out/shots/ux-space-activates-focused-row.png"
bm_close
