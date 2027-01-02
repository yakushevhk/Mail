set -euo pipefail
cd /home/ubuntu/repos/Mail
. evidence/2027-01-02-ux-accessibility/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-ux-accessibility/native
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmfinal-narrow.prefs /tmp/bmfinal-narrow.state
bm_resize 320 800
bm_shot "$out/shots/narrow-inbox.png"
# Open reader and use bottom Back.
bm_click 160 204 1.4
bm_shot "$out/shots/narrow-reader.png"
bm_click 38 778 1.3
bm_shot "$out/shots/narrow-back-list.png"
# Bottom navigation menu sheet and empty account.
bm_click 38 778 1.3
bm_shot "$out/shots/narrow-menu-sheet.png"
bm_click 110 650 1.3
bm_shot "$out/shots/narrow-empty-account.png"
# Return to unified account through menu.
bm_click 296 27 1.0
bm_click 38 778 1.0
bm_click 110 535 1.3
bm_shot "$out/shots/narrow-unified-restored.png"
# Narrow composer validation, recipient chip, Cc/Bcc, multiline body, attachment.
bm_click 98 778 1.3
bm_shot "$out/shots/narrow-composer-open.png"
bm_click 180 72 0.6
bm_type 'bad-recipient' 0.7
bm_shot "$out/shots/narrow-composer-validation.png"
xdotool key --window "$BM_WID" ctrl+a; sleep 0.2
bm_type 'mobile@example.com,' 0.7
bm_click 55 115 0.9
bm_shot "$out/shots/narrow-composer-cc-bcc.png"
bm_click 160 157 0.5
bm_type 'Narrow physical composer' 0.4
bm_click 160 300 0.5
bm_type 'Narrow line one.' 0.2
xdotool key --window "$BM_WID" Return; sleep 0.2
bm_type 'Narrow line two.' 0.5
bm_click 75 466 1.0
bm_shot "$out/shots/narrow-composer-attachment.png"
# Close dirty composer and capture confirmation.
bm_click 291 27 1.2
bm_shot "$out/shots/narrow-composer-close-confirm.png"
# Narrow search interaction after discarding if possible; discard is the right/bottom confirmation control.
bm_click 250 500 1.0
bm_click 160 24 0.8
bm_type 'Design review' 1.0
bm_shot "$out/shots/narrow-search.png"
bm_close
# 390px reachability spot check.
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmfinal-390.prefs /tmp/bmfinal-390.state
bm_resize 390 800
bm_shot "$out/shots/narrow390-inbox.png"
bm_click 195 204 1.3
bm_shot "$out/shots/narrow390-reader.png"
bm_close
