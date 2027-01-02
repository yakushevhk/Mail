#!/usr/bin/env python3
"""Paired per-run search-input visible-capture comparison for two binaries.

Each pair launches baseline and current back-to-back with identical fixture,
window placement, query, warm-up, settle time, and final-byte XTest injection.
The measurement remains an input-to-observable-capture upper bound, not exact
compositor/frame-present timing.
"""
import argparse
import csv
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import measure_query_capture_proxy as single


def measure_once(binary, fixture, query, helper, cfg, state, settle_ms, type_delay_ms):
    for suffix in ("", ".bak"):
        for path in (cfg, state):
            try:
                os.unlink(path + suffix)
            except FileNotFoundError:
                pass
    env = os.environ.copy()
    env.update({
        "BLOODMAIL_CONFIG": cfg,
        "BLOODMAIL_STATE": state,
        "BLOODMAIL_FIXTURE": str(fixture),
        "DISPLAY": os.environ.get("DISPLAY", ":0"),
    })
    proc = subprocess.Popen([binary], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        deadline = time.time() + 5
        wid = ""
        while time.time() < deadline and not wid:
            wid = single.pid_owned_window(proc.pid)
            time.sleep(0.05)
        if not wid:
            raise RuntimeError("pid-owned BloodMail window not found")
        single.run(["wmctrl", "-i", "-r", wid, "-e", "0,0,0,1280,800"])
        time.sleep(1.0)
        single.run(["xdotool", "windowactivate", wid])
        time.sleep(0.5)
        single.run(["xdotool", "mousemove", "--window", wid, "760", "25", "click", "1"])
        time.sleep(0.8)
        # Build the lazy index outside the measured warm final-byte region.
        single.type_text(wid, query[:3], type_delay_ms)
        time.sleep(1.0)
        single.run(["xdotool", "key", "--window", wid, "ctrl+a"])
        time.sleep(0.1)
        single.type_text(wid, query[:-1], type_delay_ms)
        time.sleep(settle_ms / 1000.0)
        before = single.capture_hash(helper, wid, single.LIST_REGION)
        elapsed, current, changed, attempts = single.measure_visible_change(
            helper, wid, before, "warm-paired", single.LIST_REGION, query[-1]
        )
        return elapsed, changed, attempts, current
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("baseline")
    parser.add_argument("current")
    parser.add_argument("--fixture", default="realistic:100000")
    parser.add_argument("--query", default="owner-99998")
    parser.add_argument("--runs", type=int, default=20)
    parser.add_argument("--type-delay-ms", type=int, default=1)
    parser.add_argument("--settle-ms", type=int, default=900)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    if len(args.query) < 4:
        raise SystemExit("query must be at least four bytes")
    helper = single.compile_helper()
    with open(args.out, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["pair", "binary_label", "input_to_visible_capture_ms", "region_changed", "capture_attempts", "capture_hash"])
        for pair in range(1, args.runs + 1):
            for label, binary in (("baseline", args.baseline), ("current", args.current)):
                cfg = f"/tmp/bloodmail-query-paired-{label}.prefs"
                state = f"/tmp/bloodmail-query-paired-{label}.state"
                elapsed, changed, attempts, current_hash = measure_once(
                    binary, args.fixture, query=args.query, helper=helper,
                    cfg=cfg, state=state, settle_ms=args.settle_ms,
                    type_delay_ms=args.type_delay_ms,
                )
                writer.writerow([pair, label, elapsed, changed, attempts, current_hash])
                f.flush()


if __name__ == "__main__":
    main()
