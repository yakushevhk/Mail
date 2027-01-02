set -euo pipefail
cd /home/ubuntu/repos/Mail
. evidence/2027-01-02-ux-accessibility/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-ux-accessibility/native
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmfinal-narrowfix.prefs /tmp/bmfinal-narrowfix.state
bm_resize 320 800
bm_click 98 778 1.2
bm_click 180 72 0.5
bm_type 'mobile@example.com,' 0.5
bm_click 160 157 0.4
bm_type 'Narrow physical composer' 0.3
bm_click 160 300 0.4
bm_type 'Narrow line one.' 0.2
xdotool key --window "$BM_WID" Return; sleep 0.2
bm_type 'Narrow line two.' 0.5
bm_click 75 515 1.0
bm_shot "$out/shots/narrow-composer-attachment.png"
bm_click 291 27 1.2
bm_shot "$out/shots/narrow-composer-close-confirm.png"
bm_click 264 459 1.2
bm_shot "$out/shots/narrow-composer-discarded.png"
bm_click 160 24 0.8
bm_type 'Design review' 1.0
bm_shot "$out/shots/narrow-search.png"
bm_close
