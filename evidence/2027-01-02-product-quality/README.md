# January 2 product-quality evidence

This evidence tree records the deterministic Linux validation round for application commit `6a5d367d118722f202e7e3777a875b5d8c7444e8` and validation binary `/tmp/bloodmail-pq-final10` (`d7652e352a7d6b65e0d8cbad9d3afe798a7fc0bbff38b299a2593ddc8b09615b`). The paired realistic-reader pre-fix baseline is reproducible from commit `0bbc59dc57f099607ba59c805f3012bcb4fd316b` as `/tmp/bloodmail-pq-final8` (`3ddafcdcc5a9bb83bb8396f01421b148c754c5591febd2cb2510a54b8610e041`).

## Layout

- `ci/` — exact hosted regression logs for the final measured source.
- `native/drivers/` — executable X11 physical workflow drivers; they use deterministic synthetic fixtures only.
- `native/physical/` — row-by-row physical validation matrix.
- `native/shots/` — real native interaction captures produced by the drivers.
- `native/static-after/` — exact final10 static width/theme atlas at 320/390/480/768/1280/1440/1920 in dark and light. Round-start `static-before` and intermediate pre-final8 `static-final` atlases are retained under `native/superseded-prefinal8/` for before/after comparison.
- `native/superseded-prefinal8/` — superseded intermediate final7/pre-fix captures retained only for audit continuity; final verdicts do not use them.
- `native/evidence/` — physical driver output, screenshot hashes, and matrix consistency output.
- `perf/` — raw paired startup/RSS/input/frame/soak CSVs, analysis output, benchmark output, reproducibility hashes, end-state soak captures, and the isolated no-input RSS diagnostic.
- `platform/` — exact frame-present/platform blocker probes and logs.
- `security/` — exact final10 network-syscall evidence for the fail-closed transport boundary.

## Reproduction

From a checkout of the evidence head on a Linux X11 host with the same Blood/wgpu toolchain, rebuild the two binaries at the commits above. The physical drivers use `/tmp/bloodmail-pq-final10`; the paired performance script accepts explicit binary paths:

```sh
evidence/2027-01-02-product-quality/perf/run-final-measurements.sh /path/to/final8 /path/to/final10 final8 final10
evidence/2027-01-02-product-quality/native/drivers/run-all.sh
evidence/2027-01-02-product-quality/native/drivers/capture-responsive-480-xvfb.sh /path/to/final10 99
python3 evidence/2027-01-02-product-quality/native/check-matrix-evidence.py
```

The scripts resolve the repository relative to their own location. Do not run the normal physical drivers concurrently with performance measurements: those drivers terminate `/tmp/bloodmail*` processes before each launch. The isolated 480 px Xvfb capture script is the documented exception because it does not call `pkill`; its separate-display provenance is recorded in `native/evidence/responsive-480-xvfb-provenance.txt`. Timings depend on the host compositor/rendering stack and are valid only as the labeled X11/wgpu upper-bound proxies; they are not exact scanout timestamps.

All evidence uses deterministic synthetic fixtures and loopback-only local state. No Gmail/IMAP/SMTP/OAuth endpoint, credential, real user mail, paid resource, deployment, or external transfer is part of this tree.
