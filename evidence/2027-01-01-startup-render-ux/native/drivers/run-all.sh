#!/usr/bin/env bash
set -u
cd /home/ubuntu/repos/Mail
log=/tmp/bm-posting-physical.log
: > "$log"
run() {
  echo "=== $1 $(date +%H:%M:%S)" | tee -a "$log"
  bash "$1" >>"$log" 2>&1
  rc=$?
  echo "rc=$rc" >>"$log"
  return 0
}
for s in \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-drive-desktop.sh \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-drive-postcomposer.sh \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-drive-composer.sh \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-drive-attachment.sh \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-drive-settings.sh \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-drive-accounts.sh \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-drive-narrow.sh \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-drive-corrected-final.sh \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-drive-narrow-fix.sh \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-drive-narrow-discard-final.sh \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-retest.sh \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-virtual-smoke.sh \
  evidence/2027-01-01-startup-render-ux/native/drivers/bm-realistic-search-smoke.sh; do
  if [ "$s" = evidence/2027-01-01-startup-render-ux/native/drivers/bm-virtual-smoke.sh ] || [ "$s" = evidence/2027-01-01-startup-render-ux/native/drivers/bm-realistic-search-smoke.sh ]; then
    echo "=== $s $(date +%H:%M:%S)" | tee -a "$log"
    bash "$s" evidence/2027-01-01-startup-render-ux/native/shots >>"$log" 2>&1
    echo "rc=$?" >>"$log"
  else
    run "$s"
  fi
done
echo done | tee -a "$log"
