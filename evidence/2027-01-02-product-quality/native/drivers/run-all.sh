#!/usr/bin/env bash
set -u
repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
cd "$repo_root"
log=/tmp/bm-ux-physical.log
: > "$log"
run() {
  echo "=== $1 $(date +%H:%M:%S)" | tee -a "$log"
  bash "$1" >>"$log" 2>&1
  rc=$?
  echo "rc=$rc" >>"$log"
  return 0
}
for s in \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-desktop.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-ux-accessibility.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-space-activation.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-responsive-compose-search.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-audit-overflow.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-postcomposer.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-composer.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-draft-recovery.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-attachment.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-settings.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-mime-errors.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-accounts.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-narrow.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-corrected-final.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-narrow-fix.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-drive-narrow-discard-final.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-retest.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-virtual-smoke.sh \
  evidence/2027-01-02-product-quality/native/drivers/bm-realistic-search-smoke.sh; do
  if [ "$s" = evidence/2027-01-02-product-quality/native/drivers/bm-virtual-smoke.sh ] || [ "$s" = evidence/2027-01-02-product-quality/native/drivers/bm-realistic-search-smoke.sh ]; then
    echo "=== $s $(date +%H:%M:%S)" | tee -a "$log"
    bash "$s" evidence/2027-01-02-product-quality/native/shots >>"$log" 2>&1
    echo "rc=$?" >>"$log"
  else
    run "$s"
  fi
done
echo done | tee -a "$log"
