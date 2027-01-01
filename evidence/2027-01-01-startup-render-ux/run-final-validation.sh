#!/usr/bin/env bash
set -euo pipefail
cd /home/ubuntu/repos/Mail
EV=evidence/2027-01-01-startup-render-ux
PERF=$EV/perf
export DISPLAY=:0
pkill -f '^/tmp/bloodmail' 2>/dev/null || true
sleep 1

echo '=== focused sustained benches already captured during idle soak ==='

echo '=== paired shell startup/RSS n30 ==='
for scale in 1000 50000 100000; do
  BLOODMAIL_MEASURE_FIXTURE=$scale BLOODMAIL_MEASURE_OUT="$PERF/paired-startup-${scale}-n30.csv" \
    bash scripts/measure_performance.sh /tmp/bloodmail-final /tmp/bloodmail-final-rebuild 30 \
    > "$PERF/paired-startup-${scale}-n30.log" 2>&1
  python3 scripts/analyze_paired_performance.py "$PERF/paired-startup-${scale}-n30.csv" \
    > "$PERF/paired-startup-${scale}-n30-analysis.txt" 2>&1
done

echo '=== high resolution startup events ==='
for scale in 1000 100000; do
  python3 scripts/profile_startup_events.py /tmp/bloodmail-final /tmp/bloodmail-final-rebuild \
    --fixture "$scale" --runs 30 --out "$PERF/startup-events-final-${scale}.csv" \
    > "$PERF/startup-events-final-${scale}.log" 2>&1
  python3 "$PERF/analyze-startup-events.py" "$PERF/startup-events-final-${scale}.csv" \
    > "$PERF/startup-events-final-${scale}-analysis.txt"
done

echo '=== strace startup phases ==='
rm -rf /tmp/strace-final
python3 scripts/profile_startup_strace.py /tmp/bloodmail-final /tmp/bloodmail-final-rebuild \
  --fixture 1000 --out "$PERF/startup-strace-final-summary.csv" --work /tmp/strace-final \
  > "$PERF/startup-strace-final.log" 2>&1
tar -czf "$PERF/startup-strace-final.tar.gz" -C /tmp strace-final

echo '=== actual search keystrokes ==='
mkdir -p "$PERF/query-captures"
python3 scripts/profile_query_keystrokes.py /tmp/bloodmail-final-rebuild --runs 5 \
  --out "$PERF/query-keystrokes-final.csv" \
  --capture-prefix "$PERF/query-captures/final" \
  > "$PERF/query-keystrokes-final.log" 2>&1
python3 "$PERF/analyze-keystrokes.py" "$PERF/query-keystrokes-final.csv" \
  > "$PERF/query-keystrokes-final-analysis.txt"
python3 scripts/profile_query_keystrokes.py /tmp/bloodmail-final --runs 5 \
  --out "$PERF/query-keystrokes-baseline-recheck.csv" \
  --capture-prefix "$PERF/query-captures/baseline" \
  > "$PERF/query-keystrokes-baseline-recheck.log" 2>&1
python3 "$PERF/analyze-keystrokes.py" "$PERF/query-keystrokes-baseline-recheck.csv" \
  > "$PERF/query-keystrokes-baseline-recheck-analysis.txt"

echo '=== first-use index memory probes ==='
python3 "$PERF/index-memory/measure-scaled-index-rss.py" /tmp/bloodmail-final > "$PERF/index-memory/scaled-baseline.txt" 2>&1
python3 "$PERF/index-memory/measure-scaled-index-rss.py" /tmp/bloodmail-final-rebuild > "$PERF/index-memory/scaled-current.txt" 2>&1
python3 "$PERF/index-memory/measure-realistic-index-rss.py" /tmp/bloodmail-final > "$PERF/index-memory/realistic-baseline.txt" 2>&1
python3 "$PERF/index-memory/measure-realistic-index-rss.py" /tmp/bloodmail-final-rebuild > "$PERF/index-memory/realistic-current.txt" 2>&1
python3 - <<'PY' > "$PERF/index-memory/summary.txt"
import re
from pathlib import Path
root=Path('evidence/2027-01-01-startup-render-ux/perf/index-memory')
def val(path):
    s=(root/path).read_text()
    m=re.search(r'before_rss_kb (\d+) after_rss_kb (\d+) delta_kb (-?\d+)',s)
    return tuple(map(int,m.groups()))
sb=val('scaled-baseline.txt'); sc=val('scaled-current.txt')
rb=val('realistic-baseline.txt'); rc=val('realistic-current.txt')
print(f'scaled-100000 baseline: before {sb[0]} after {sb[1]} delta +{sb[2]}')
print(f'scaled-100000 current:  before {sc[0]} after {sc[1]} delta +{sc[2]}')
print(f'scaled delta reduction: {(1-sc[2]/sb[2])*100:.2f}%\n')
print(f'realistic-100000 baseline: before {rb[0]} after {rb[1]} delta +{rb[2]}')
print(f'realistic-100000 current:  before {rc[0]} after {rc[1]} delta +{rc[2]}')
print(f'realistic delta reduction: {(1-rc[2]/rb[2])*100:.2f}%')
PY

echo '=== static width/theme captures ==='
bash "$EV/native/drivers/capture-static-widths-baseline.sh" > /tmp/static-baseline-final.log 2>&1
bash "$EV/native/drivers/capture-static-widths.sh" > /tmp/static-after-final.log 2>&1
cat /tmp/static-baseline-final.log /tmp/static-after-final.log > "$EV/native/evidence/static-capture.log"
python3 - <<'PY' > "$EV/native/evidence/static-diff-summary.txt"
from pathlib import Path
from PIL import Image, ImageChops
root=Path('evidence/2027-01-01-startup-render-ux/native')
for width in (320,390,768,1280,1440,1920):
    for theme in ('dark','light'):
        a=Image.open(root/f'static-before/static-before-{width}-{theme}.png').convert('RGB')
        b=Image.open(root/f'static-after/static-after-{width}-{theme}.png').convert('RGB')
        if a.size != b.size:
            print(f'{width} {theme}: size mismatch {a.size} vs {b.size}')
            continue
        diff=ImageChops.difference(a,b).convert('L')
        data=diff.tobytes()
        changed=sum(1 for x in data if x)
        print(f'{width} {theme}: changed_pixels={changed} bbox={diff.getbbox()} identical={changed == 0}')
PY

echo '=== physical interaction matrix captures ==='
bash "$EV/native/drivers/run-all.sh" > /tmp/physical-run-wrapper-final.log 2>&1
cp /tmp/bm-posting-physical.log "$EV/native/evidence/physical-run.log" 2>/dev/null || cp /tmp/physical-run-wrapper-final.log "$EV/native/evidence/physical-run.log"
sha256sum /tmp/bloodmail-final-rebuild > "$EV/native/evidence/binary-sha256.txt"
(cd "$EV/native/shots" && sha256sum *.png) > "$EV/native/evidence/shots-sha256.txt"
python3 "$EV/native/check-matrix-evidence.py" > "$EV/native/evidence/matrix-check.txt" 2>&1 || true

echo '=== validation sequence complete ==='
