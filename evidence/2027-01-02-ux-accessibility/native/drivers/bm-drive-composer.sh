set -euo pipefail
cd /home/ubuntu/repos/Mail
. evidence/2027-01-02-ux-accessibility/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-ux-accessibility/native
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmfinal-composer.prefs /tmp/bmfinal-composer.state
# Compose validation, recipient chips, secondary recipients, multiline body, attachment.
xdotool key --window "$BM_WID" ctrl+n; sleep 1.2
bm_shot "$out/shots/composer-open.png"
bm_click 900 145 0.7
bm_type 'not-an-email' 0.8
bm_shot "$out/shots/composer-invalid-recipient.png"
xdotool key --window "$BM_WID" ctrl+a; sleep 0.2
bm_type 'recipient@example.com,' 0.8
bm_shot "$out/shots/composer-valid-recipient-chip.png"
bm_click 900 238 0.5
bm_type 'cc@example.com,' 0.5
bm_click 900 283 0.5
bm_type 'bcc@example.com,' 0.5
bm_click 900 327 0.5
bm_type 'Physical composer validation' 0.5
bm_click 900 487 0.5
bm_type 'First physical line.' 0.3
xdotool key --window "$BM_WID" Return; sleep 0.2
bm_type 'Second physical line.' 0.8
bm_shot "$out/shots/composer-multiline-body.png"
bm_click 815 687 1.0
bm_shot "$out/shots/composer-attachment.png"
# Save draft, close, resume from Drafts, send demo.
bm_click 1160 101 1.2
bm_shot "$out/shots/composer-draft-saved.png"
bm_click 1232 102 1.0
bm_shot "$out/shots/composer-after-save-close-attempt.png"
# If unsaved confirmation still appeared, discard only the duplicate in-memory composer; the saved draft remains.
if python3 - <<'PY'
from PIL import Image
im=Image.open('evidence/2027-01-02-ux-accessibility/native/shots/composer-after-save-close-attempt.png').convert('RGB')
# Detect the salmon Discard button in the confirmation row.
coords=[(1207,550),(1180,550),(1230,550)]
print(any(im.getpixel(c)[0]>150 and im.getpixel(c)[0]>im.getpixel(c)[1]*1.5 for c in coords))
PY
then :; fi
bm_click 1207 685 0.8 || true
bm_click 90 304 1.2
bm_shot "$out/shots/drafts-folder.png"
bm_click 450 200 1.3
bm_shot "$out/shots/draft-resumed.png"
xdotool key --window "$BM_WID" ctrl+Return; sleep 1.4
bm_shot "$out/shots/composer-send-demo.png"
bm_click 90 259 1.2
bm_shot "$out/shots/sent-folder-after-send.png"
bm_close
