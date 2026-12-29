#!/usr/bin/env bash
# Passive ten-minute RSS/thread/CPU soak for the deterministic native fixture.
set -u
BIN=${1:-./bloodmail}
MINUTES=${2:-10}
FIXTURE=${BLOODMAIL_SOAK_FIXTURE:-1000}
OUT=${BLOODMAIL_SOAK_OUT:-/tmp/bloodmail-soak.csv}
export DISPLAY=${DISPLAY:-:0}
killall bloodmail 2>/dev/null || true
sleep 0.25
BLOODMAIL_CONFIG=/tmp/bloodmail-soak.prefs BLOODMAIL_STATE=/tmp/bloodmail-soak.state BLOODMAIL_FIXTURE="$FIXTURE" "$BIN" >/tmp/bloodmail-soak.out 2>/tmp/bloodmail-soak.err &
pid=$!
printf 'sample,elapsed_seconds,rss_kb,threads,cpu_ticks\n' > "$OUT"
start=$(date +%s)
samples=$((MINUTES * 2 + 1))
for i in $(seq 0 "$samples"); do
  now=$(date +%s)
  rss=$(awk '/VmRSS:/ {print $2; exit}' "/proc/$pid/status" 2>/dev/null); rss=${rss:-0}
  threads=$(awk '/Threads:/ {print $2; exit}' "/proc/$pid/status" 2>/dev/null); threads=${threads:-0}
  cpu=$(awk '{print $14+$15}' "/proc/$pid/stat" 2>/dev/null); cpu=${cpu:-0}
  printf '%s,%s,%s,%s,%s\n' "$i" "$((now-start))" "$rss" "$threads" "$cpu" >> "$OUT"
  [ "$i" -lt "$samples" ] && sleep 30
done
kill "$pid" 2>/dev/null || true
wait "$pid" 2>/dev/null || true
cat "$OUT"
