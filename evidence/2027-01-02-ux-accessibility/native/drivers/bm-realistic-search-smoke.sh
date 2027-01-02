#!/usr/bin/env bash
set -euo pipefail
out=${1:?out}
. evidence/2027-01-02-ux-accessibility/native/drivers/bm-ui-lib.sh
mkdir -p "$out"
bm_launch /tmp/bloodmail-jan02-ux-final /tmp/bmrealistic-search.prefs /tmp/bmrealistic-search.state realistic:100000
bm_click 775 25 0.8
bm_type 'owner-99998' 1.6
bm_shot "$out/realistic-100k-positive-search.png"
bm_close
