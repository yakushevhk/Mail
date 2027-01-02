#!/usr/bin/env bash
set -euo pipefail
cd /home/ubuntu/repos/Mail
. evidence/2027-01-02-ux-accessibility/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-ux-accessibility/native

# Independent account/folder scope retest using row centers in the exact 1280x800 client image.
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmret-account.prefs /tmp/bmret-account.state
bm_click 100 556 1.6
bm_shot "$out/shots/account-unified.png"
bm_click 90 262 1.2
bm_shot "$out/shots/folder-starred.png"
bm_click 90 294 1.2
bm_shot "$out/shots/folder-sent.png"
bm_click 90 326 1.2
bm_shot "$out/shots/folder-drafts.png"
bm_click 90 358 1.2
bm_shot "$out/shots/folder-archive.png"
bm_click 90 422 1.4
bm_shot "$out/shots/folder-trash.png"
bm_click 90 230 1.2
bm_shot "$out/shots/folder-inbox-restored.png"
bm_close

# Independent multi-select retest: the prior workflow had scrolled before clicking.
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmret-multi.prefs /tmp/bmret-multi.state
bm_click 290 205 1.5
bm_shot "$out/shots/workflow-multi-select.png"
bm_close

# Independent narrow search retest without depending on the composer discard flow.
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmret-narrow.prefs /tmp/bmret-narrow.state
bm_resize 320 800
bm_click 160 24 1.0
bm_type 'Design review' 1.4
bm_shot "$out/shots/narrow-search.png"
bm_close

# Full composer/draft/send retest with corrected folder row centers and slower input.
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmret-composer.prefs /tmp/bmret-composer.state
xdotool key --window "$BM_WID" ctrl+n; sleep 1.5
bm_shot "$out/shots/composer-open.png"
bm_click 900 145 0.8
bm_type 'not-an-email' 1.0
bm_shot "$out/shots/composer-invalid-recipient.png"
xdotool key --window "$BM_WID" ctrl+a; sleep 0.3
bm_type 'recipient@example.com,' 1.0
bm_shot "$out/shots/composer-valid-recipient-chip.png"
bm_click 900 238 0.6
bm_type 'cc@example.com,' 0.6
bm_click 900 283 0.6
bm_type 'bcc@example.com,' 0.6
bm_click 900 327 0.6
bm_type 'Physical composer validation' 0.7
bm_click 900 487 0.6
bm_type 'First physical line.' 0.4
xdotool key --window "$BM_WID" Return; sleep 0.3
bm_type 'Second physical line.' 1.0
bm_shot "$out/shots/composer-multiline-body.png"
bm_click 815 687 1.2
bm_shot "$out/shots/composer-attachment.png"
bm_click 1160 101 1.5
bm_shot "$out/shots/composer-draft-saved.png"
bm_click 1232 102 1.2
bm_shot "$out/shots/composer-after-save-close-attempt.png"
# Discard the in-memory dirty composer if confirmation is present; the saved draft remains.
bm_click 1207 685 1.0 || true
bm_click 90 326 1.5
bm_shot "$out/shots/drafts-folder.png"
# Resume the selected physical draft through its explicit Edit draft action.
bm_click 735 400 1.6
bm_shot "$out/shots/draft-resumed.png"
xdotool key --window "$BM_WID" ctrl+Return; sleep 2.2
bm_shot "$out/shots/composer-send-demo.png"
bm_click 90 294 1.5
bm_shot "$out/shots/sent-folder-after-send.png"
bm_close
