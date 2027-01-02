#!/usr/bin/env bash
# Run the exact final paired performance sequence after no other BloodMail
# process is active. Each harness creates fresh config/state files and selects
# PID-owned windows; timings are X11/wgpu observable upper bounds, not exact
# compositor frame-present timestamps.
set -euo pipefail
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)
cd "$repo_root"
baseline=${1:-/tmp/bloodmail-pq-final5}
current=${2:-/tmp/bloodmail-pq-final8}
baseline_tag=${3:-final5}
current_tag=${4:-final8}
out=evidence/2027-01-02-product-quality/perf
mkdir -p "$out"
for spec in 100000:owner-99998 250000:owner-249998; do
  scale=${spec%%:*}
  query=${spec#*:}
  python3 scripts/profile_startup_events.py "$baseline" "$current" \
    --runs 20 --fixture "realistic:${scale}" \
    --out "$out/startup-events-${baseline_tag}-${current_tag}-n20-realistic${scale}.csv"
  python3 evidence/2027-01-02-product-quality/perf/analyze-startup-events.py \
    "$out/startup-events-${baseline_tag}-${current_tag}-n20-realistic${scale}.csv" \
    > "$out/startup-events-${baseline_tag}-${current_tag}-n20-realistic${scale}-analysis.txt"
  python3 scripts/measure_query_capture_paired.py "$baseline" "$current" \
    --runs 20 --fixture "realistic:${scale}" --query "$query" \
    --settle-ms 900 --out "$out/input-visible-${baseline_tag}-${current_tag}-paired-n20-realistic${scale}.csv"
  python3 evidence/2027-01-02-product-quality/perf/analyze-query-paired.py \
    "$out/input-visible-${baseline_tag}-${current_tag}-paired-n20-realistic${scale}.csv" \
    > "$out/input-visible-${baseline_tag}-${current_tag}-paired-n20-realistic${scale}-analysis.txt"
  for binary_tag in "$baseline_tag" "$current_tag"; do
    if [ "$binary_tag" = "$baseline_tag" ]; then binary=$baseline; else binary=$current; fi
    python3 scripts/measure_search_frame_latency.py "$binary" \
      --runs 20 --fixture "realistic:${scale}" --query "$query" \
      --settle-ms 900 --out "$out/frame-latency-${binary_tag}-realistic${scale}-n20.csv"
    python3 evidence/2027-01-02-product-quality/perf/analyze-frame-latency.py \
      "$out/frame-latency-${binary_tag}-realistic${scale}-n20.csv" \
      > "$out/frame-latency-${binary_tag}-realistic${scale}-n20-analysis.txt"
  done
done
