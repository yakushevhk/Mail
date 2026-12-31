#!/usr/bin/env bash
set -u
cd /home/ubuntu/repos/Mail
log=/tmp/bm-37-physical.log
: > "$log"
run() {
  echo "=== $1 $(date +%H:%M:%S)" | tee -a "$log"
  bash "$1" >>"$log" 2>&1
  rc=$?
  echo "rc=$rc" >>"$log"
  return 0
}
for s in \
  /tmp/bm-next-drivers/bm-drive-desktop.sh \
  /tmp/bm-next-drivers/bm-drive-postcomposer.sh \
  /tmp/bm-next-drivers/bm-drive-composer.sh \
  /tmp/bm-next-drivers/bm-drive-attachment.sh \
  /tmp/bm-next-drivers/bm-drive-settings.sh \
  /tmp/bm-next-drivers/bm-drive-accounts.sh \
  /tmp/bm-next-drivers/bm-drive-narrow.sh \
  /tmp/bm-next-drivers/bm-drive-corrected-final.sh \
  /tmp/bm-next-drivers/bm-drive-narrow-fix.sh \
  /tmp/bm-next-drivers/bm-drive-narrow-discard-final.sh \
  /tmp/bm-next-retest.sh \
  /tmp/bm-next-virtual-smoke.sh; do
  if [ "$s" = /tmp/bm-next-virtual-smoke.sh ]; then
    echo "=== $s $(date +%H:%M:%S)" | tee -a "$log"
    bash "$s" evidence/2026-12-31-next-performance/native/shots >>"$log" 2>&1
    echo "rc=$?" >>"$log"
  else
    run "$s"
  fi
done
echo done | tee -a "$log"
