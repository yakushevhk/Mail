set -euo pipefail
cd /home/ubuntu/repos/Mail
. evidence/2027-01-02-ux-accessibility/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-ux-accessibility/native
probe_width() {
  local width=$1
  bm_launch /tmp/bloodmail-jan02-ux-final "/tmp/bmux-responsive-${width}.prefs" "/tmp/bmux-responsive-${width}.state"
  bm_resize "$width" 800
  local sx sy cx cy
  if [ "$width" -lt 640 ]; then
    sx=160; sy=24; cx=98; cy=778
  elif [ "$width" -lt 900 ]; then
    sx=$((width / 2)); sy=65; cx=75; cy=26
  else
    sx=$((width * 61 / 100)); sy=26; cx=75; cy=26
  fi
  bm_click "$sx" "$sy" 0.7
  bm_type 'Design review' 1.0
  bm_shot "$out/shots/ux-search-${width}.png"
  # Leave search through the clear control when present, then open composer.
  xdotool key --window "$BM_WID" ctrl+a; sleep 0.2
  xdotool key --window "$BM_WID" BackSpace; sleep 0.6
  bm_click "$cx" "$cy" 1.2
  bm_shot "$out/shots/ux-compose-${width}.png"
  bm_close
}
probe_width 320
probe_width 768
probe_width 1280
probe_width 1920
