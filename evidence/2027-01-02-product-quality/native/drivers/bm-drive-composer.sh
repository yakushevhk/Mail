set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-product-quality/native
bm_launch /tmp/bloodmail-pq-final10 /tmp/bmfinal-composer.prefs /tmp/bmfinal-composer.state
# Compose validation, recipient chips, secondary recipients, multiline body, attachment.
bm_key ctrl+n 1.2
bm_shot "$out/shots/composer-open.png"
bm_click 900 145 0.7
bm_type 'not-an-email' 0.8
bm_shot "$out/shots/composer-invalid-recipient.png"
bm_key ctrl+a 0.2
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
bm_key Return 0.2
bm_type 'Second physical line.' 0.8
bm_shot "$out/shots/composer-multiline-body.png"
sleep 1.0
bm_shot "$out/shots/composer-draft-autosaved-inline.png"
bm_click 815 687 1.0
bm_shot "$out/shots/composer-attachment.png"
# Save draft, close, resume from Drafts, send demo.
bm_click 1160 101 1.2
bm_shot "$out/shots/composer-draft-saved.png"
bm_click 1232 102 1.5
bm_shot "$out/shots/composer-after-save-close-attempt.png"
# If unsaved confirmation still appeared, discard only the duplicate in-memory composer; the saved draft remains.
bm_click_red_confirmation 1.5 || true
bm_click 90 326 1.5
bm_shot "$out/shots/drafts-folder.png"
# Resume the selected physical draft through its explicit Edit draft action.
bm_click 735 317 1.6
bm_shot "$out/shots/draft-resumed.png"
bm_key ctrl+Return 2.2
bm_shot "$out/shots/composer-send-demo.png"
bm_click 90 294 1.5
bm_shot "$out/shots/sent-folder-after-send.png"
bm_close
