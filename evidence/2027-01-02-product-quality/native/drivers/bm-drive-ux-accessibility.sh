set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-product-quality/native
bm_launch /tmp/bloodmail-pq-final10 /tmp/bmuxa11y.prefs /tmp/bmuxa11y.state
sleep 1
# Desktop compact middle-pane bulk actions: labels must remain complete.
bm_click 290 205 1.2
bm_shot "$out/shots/ux-bulk-actions-desktop.png"
# Keyboard focus geometry on a row action and then on a thread row.
bm_key Tab 0.8
bm_shot "$out/shots/ux-focus-action.png"
bm_key Tab 0.8
bm_shot "$out/shots/ux-focus-thread-row.png"
# Enter must activate the focused row in multi-pane layout rather than only
# opening the previously selected row.
bm_key Return 1.2
bm_shot "$out/shots/ux-enter-activates-focused-row.png"
# Narrow single-pane bulk actions use the stacked readable layout.
bm_close
bm_launch /tmp/bloodmail-pq-final10 /tmp/bmuxa11y-narrow.prefs /tmp/bmuxa11y-narrow.state
bm_resize 320 800
sleep 0.5
bm_click 31 207 1.2
bm_shot "$out/shots/ux-bulk-actions-320.png"
bm_close
python3 - <<'PY'
from pathlib import Path
from PIL import Image
base = Path('evidence/2027-01-02-product-quality/native/shots')
for name, box in [
    ('ux-focus-action.png', (560, 240, 700, 330)),
    ('ux-focus-thread-row.png', (250, 300, 680, 410)),
]:
    src = base / name
    if src.exists():
        im = Image.open(src).crop(box)
        im = im.resize(((box[2] - box[0]) * 3, (box[3] - box[1]) * 3))
        im.save(base / name.replace('.png', '-crop3x.png'))
PY
