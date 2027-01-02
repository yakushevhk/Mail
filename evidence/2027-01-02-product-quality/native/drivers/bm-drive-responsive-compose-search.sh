set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-product-quality/native
probe_width() {
  local width=$1
  bm_launch /tmp/bloodmail-pq-final10 "/tmp/bmux-responsive-${width}.prefs" "/tmp/bmux-responsive-${width}.state"
  bm_resize "$width" 800
  local sx sy cx cy
  if [ "$width" -lt 640 ]; then
    sx=160; sy=24; cy=778
    if [ "$width" -lt 400 ]; then cx=98; else cx=151; fi
  elif [ "$width" -lt 900 ]; then
    sx=$((width / 2)); sy=65; cx=75; cy=26
  else
    sx=$((width * 61 / 100)); sy=26; cx=75; cy=26
  fi
  bm_click "$sx" "$sy" 0.7
  bm_type 'Design review' 1.0
  bm_shot "$out/shots/ux-search-${width}.png"
  # Leave search through the clear control when present, then open composer.
  bm_key ctrl+a 0.2
  bm_key BackSpace 0.6
  bm_click "$cx" "$cy" 1.2
  bm_shot "$out/shots/ux-compose-${width}.png"
  bm_close
}
if [ "$#" -gt 0 ]; then
  for width in "$@"; do probe_width "$width"; done
else
  probe_width 320
  probe_width 480
  probe_width 768
  probe_width 1280
  probe_width 1920
fi
