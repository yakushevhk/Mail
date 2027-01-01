#!/usr/bin/env bash
# Reproducible local-process performance probe for the deterministic native fixture.
# It measures process startup-to-window visibility (a proxy, not compositor present),
# RSS/PSS/thread count, and idle CPU. It does not measure GPU present timing.
set -u
BASE_BIN=${1:-/tmp/mail-base-a6/bloodmail}
CUR_BIN=${2:-./bloodmail}
RUNS=${3:-5}
FIXTURE=${BLOODMAIL_MEASURE_FIXTURE:-1000}
OUT=${BLOODMAIL_MEASURE_OUT:-/tmp/bloodmail-perf.csv}
export DISPLAY=${DISPLAY:-:0}
printf 'run,binary,first_window_ms,rss_kb,pss_kb,threads,idle_cpu_percent\n' > "$OUT"
new_bloodmail_window() {
  local before="$1" ids id
  ids=$(xdotool search --name BloodMail 2>/dev/null || true)
  for id in $ids; do
    case " $before " in
      *" $id "*) ;;
      *) echo "$id"; return 0 ;;
    esac
  done
  return 1
}

measure_one() {
  local run=$1 label=$2 bin=$3
  killall bloodmail bloodmail-base 2>/dev/null || true
  sleep 0.25
  local cfg="/tmp/bloodmail-measure-${label}.prefs"
  local state="/tmp/bloodmail-measure-${label}.state"
  rm -f "$cfg" "$cfg.bak" "$state" "$state.bak"
  local start end visible pid rss pss threads cpu1 cpu2 ticks cpu existing
  existing=$(xdotool search --name BloodMail 2>/dev/null | tr '\n' ' ' || true)
  start=$(date +%s%N)
  BLOODMAIL_CONFIG="$cfg" BLOODMAIL_STATE="$state" BLOODMAIL_FIXTURE="$FIXTURE" "$bin" >/tmp/bloodmail-measure.out 2>/tmp/bloodmail-measure.err &
  pid=$!
  visible=''
  for _ in $(seq 1 400); do
    if new_bloodmail_window "$existing" >/dev/null 2>&1; then visible=1; break; fi
    sleep 0.01
  done
  end=$(date +%s%N)
  sleep 2
  rss=$(awk '/VmRSS:/ {print $2; exit}' "/proc/$pid/status" 2>/dev/null); rss=${rss:-0}
  pss=$(awk '/^Pss:/ {print $2; exit}' "/proc/$pid/smaps_rollup" 2>/dev/null); pss=${pss:-0}
  threads=$(awk '/Threads:/ {print $2; exit}' "/proc/$pid/status" 2>/dev/null); threads=${threads:-0}
  cpu1=$(awk '{print $14+$15}' "/proc/$pid/stat" 2>/dev/null || echo 0)
  sleep 3
  cpu2=$(awk '{print $14+$15}' "/proc/$pid/stat" 2>/dev/null || echo 0)
  ticks=$(getconf CLK_TCK)
  cpu=$(python3 - "$cpu1" "$cpu2" "$ticks" <<'PY'
import sys
a,b,t=map(float,sys.argv[1:])
print(f"{((b-a)/t/3.0*100.0):.3f}")
PY
)
  # Sampling is complete at this point. Terminate the fixture process
  # immediately; graceful UI shutdown can otherwise dominate harness wall
  # time without changing any sampled startup/RSS/CPU value.
  kill -KILL "$pid" 2>/dev/null || true
  wait "$pid" 2>/dev/null || true
  printf '%s,%s,%s,%s,%s,%s,%s\n' "$run" "$label" "$(( (end-start)/1000000 ))" "$rss" "$pss" "$threads" "$cpu" >> "$OUT"
}
for run in $(seq 1 "$RUNS"); do
  measure_one "$run" baseline "$BASE_BIN"
  measure_one "$run" current "$CUR_BIN"
done
cat "$OUT"
