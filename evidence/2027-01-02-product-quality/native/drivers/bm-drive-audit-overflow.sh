set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
out=evidence/2027-01-02-product-quality/native
long_query='owner-99998 оченьдлинныйзапрос БезРезультатов صفحةالبريد1234567890 overflow-overflow-overflow'
recipients='first@example.com,second@example.com,verylongrecipientname@verylongdomainexample.com,четвертый@example.com,rtl-مستخدم@example.com,'
bin=${1:-/tmp/bloodmail-pq-final10}
# Unicode xdotool input uses temporary keymap remapping; a slower cadence keeps
# Cyrillic/Arabic bytes ordered instead of turning harness input into false app corruption.
bm_type_unicode() {
  xdotool windowactivate "$BM_WID" 2>/dev/null || true
  sleep 0.08
  xdotool type --delay 200 "$1"
  sleep "${2:-0.8}"
}
tag=${2:-final}
for width in 320 480 768 1280; do
  bm_launch "$bin" "/tmp/bmpq-${tag}-${width}.prefs" "/tmp/bmpq-${tag}-${width}.state"
  bm_resize "$width" 800
  if [ "$width" -lt 640 ]; then
    bm_click $((width / 2)) 25 0.8
  elif [ "$width" -lt 900 ]; then
    bm_click 384 70 0.8
  else
    bm_click 800 25 0.8
  fi
  bm_type_unicode "$long_query" 1.2
  bm_shot "$out/shots/${tag}-long-search-${width}.png"
  bm_key Escape 0.5
  if [ "$width" -lt 640 ]; then
    bm_click $((width * 3 / 10)) 775 1.0
    bm_click 82 72 0.7
  else
    bm_click 65 25 1.0
    if [ "$width" -lt 900 ]; then bm_click 500 145 0.7; else bm_click 1000 145 0.7; fi
  fi
  bm_type_unicode "$recipients" 1.4
  bm_shot "$out/shots/${tag}-recipient-overflow-${width}.png"
  bm_close
done
