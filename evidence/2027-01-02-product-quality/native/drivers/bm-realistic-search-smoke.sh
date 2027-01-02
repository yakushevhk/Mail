#!/usr/bin/env bash
set -euo pipefail
out=${1:?out}
. evidence/2027-01-02-product-quality/native/drivers/bm-ui-lib.sh
mkdir -p "$out"
bm_launch /tmp/bloodmail-pq-final10 /tmp/bmrealistic-search.prefs /tmp/bmrealistic-search.state realistic:100000
bm_click 775 25 0.8
bm_type 'owner-99998' 1.6
bm_click 450 205 0.8
bm_shot "$out/realistic-100k-positive-search.png"
bm_close
bm_launch /tmp/bloodmail-pq-final10 /tmp/bmrealistic-search-250k.prefs /tmp/bmrealistic-search-250k.state realistic:250000
bm_click 775 25 0.8
bm_type 'owner-249998' 1.8
bm_click 450 205 0.8
bm_shot "$out/realistic-250k-positive-search.png"
bm_close
