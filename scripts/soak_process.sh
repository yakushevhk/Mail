#!/usr/bin/env bash
# Passive RSS/thread/CPU soak for the deterministic native fixture.
set -u
BIN=${1:-./bloodmail}
MINUTES=${2:-10}
FIXTURE=${BLOODMAIL_SOAK_FIXTURE:-1000}
OUT=${BLOODMAIL_SOAK_OUT:-/tmp/bloodmail-soak.csv}
export DISPLAY=${DISPLAY:-:0}
killall bloodmail 2>/dev/null || true
sleep 0.25
CONFIG=${BLOODMAIL_SOAK_CONFIG:-/tmp/bloodmail-soak.prefs}
STATE=${BLOODMAIL_SOAK_STATE:-/tmp/bloodmail-soak.state}
APP_OUT=${BLOODMAIL_SOAK_APP_OUT:-/tmp/bloodmail-soak.out}
APP_ERR=${BLOODMAIL_SOAK_APP_ERR:-/tmp/bloodmail-soak.err}
rm -f "$CONFIG" "$STATE"
BLOODMAIL_CONFIG="$CONFIG" BLOODMAIL_STATE="$STATE" BLOODMAIL_FIXTURE="$FIXTURE" "$BIN" >"$APP_OUT" 2>"$APP_ERR" &
pid=$!
printf 'sample,elapsed_seconds,rss_kb,threads,cpu_ticks\n' > "$OUT"
start=$(date +%s)
samples=$((MINUTES * 2))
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
