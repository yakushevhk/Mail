#!/usr/bin/env python3
"""Measure native search-input-to-visible-capture upper-bound proxies.

The warm full-query measurement types all but the final query byte first, then
measures the final byte until direct X11 region hashes prove that the message
list pixels changed. The cold-index measurement separately measures the third
byte that lazily constructs the index until the search field itself changes.
Direct XCB capture keeps observer cost near 1-3 ms instead of the older
ImageMagick/PNG path, but these remain input-to-observable-capture upper
bounds, not exact compositor frame-present latency.
"""
import argparse
import csv
import os
import subprocess
import time
from pathlib import Path

LIST_REGION = (270, 145, 650, 360)
SEARCH_REGION = (675, 10, 875, 45)


def run(cmd):
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)


def compile_helper():
    source = Path(__file__).with_name("xcb_region_hash.c")
    helper = Path("/tmp/bloodmail-xcb-region-hash")
    if not helper.exists() or helper.stat().st_mtime < source.stat().st_mtime:
        subprocess.check_call(["cc", "-O2", "-Wall", "-Wextra", str(source), "-lxcb", "-o", str(helper)])
    return str(helper)


def type_text(wid, text):
    if text:
        run(["xdotool", "type", "--window", wid, "--delay", "1", text])


def capture_hash(helper, wid, region):
    x1, y1, x2, y2 = region
    out = subprocess.check_output([
        helper,
        wid,
        str(x1),
        str(y1),
        str(x2 - x1),
        str(y2 - y1),
    ], text=True, stderr=subprocess.DEVNULL)
    return out.strip()


def measure_capture_control(helper, wid, before_hash, region):
    """Measure one no-input capture+hash cycle for harness-cost context."""
    start = time.perf_counter_ns()
    current = capture_hash(helper, wid, region)
    elapsed_ms = (time.perf_counter_ns() - start) / 1_000_000
    return round(elapsed_ms, 3), current, int(current != before_hash)


def measure_visible_change(helper, wid, before_hash, mode, region, typed_text, timeout_s=2.5):
    """Type text and poll direct X11 hashes until the region visibly changes."""
    start = time.perf_counter_ns()
    type_text(wid, typed_text)
    deadline = time.perf_counter() + timeout_s
    attempt = 0
    current = before_hash
    elapsed_ms = timeout_s * 1000.0
    while time.perf_counter() < deadline:
        attempt += 1
        current = capture_hash(helper, wid, region)
        if current != before_hash:
            elapsed_ms = (time.perf_counter_ns() - start) / 1_000_000
            break
        # Avoid starving the single-threaded X11/render path with continuous
        # capture requests; this bounded polling quantum remains part of the
        # honestly reported upper bound.
        time.sleep(0.004)
    return round(elapsed_ms, 3), current, int(current != before_hash), attempt


def pid_owned_window(pid):
    found = subprocess.run(["xdotool", "search", "--name", "BloodMail"], text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False)
    for candidate in found.stdout.split():
        try:
            owner = subprocess.check_output(["xprop", "-id", candidate, "_NET_WM_PID"], text=True).strip().split()[-1]
            if int(owner) == pid:
                return candidate
        except Exception:
            pass
    return ""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("--fixture", default="100000")
    parser.add_argument("--query", default="Scaled conversation 99999")
    parser.add_argument("--runs", type=int, default=12)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    if len(args.query) < 4:
        raise SystemExit("query must be at least four bytes")
    helper = compile_helper()
    cfg = "/tmp/bloodmail-query-proxy.prefs"
    state = "/tmp/bloodmail-query-proxy.state"
    for suffix in ("", ".bak"):
        for path in (cfg, state):
            try:
                os.unlink(path + suffix)
            except FileNotFoundError:
                pass
    env = os.environ.copy()
    env.update({"BLOODMAIL_CONFIG": cfg, "BLOODMAIL_STATE": state, "BLOODMAIL_FIXTURE": str(args.fixture), "DISPLAY": os.environ.get("DISPLAY", ":0")})
    proc = subprocess.Popen([args.binary], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        deadline = time.time() + 5
        wid = ""
        while time.time() < deadline and not wid:
            wid = pid_owned_window(proc.pid)
            time.sleep(0.05)
        if not wid:
            raise SystemExit("pid-owned BloodMail window not found")
        run(["wmctrl", "-i", "-r", wid, "-e", "0,0,0,1280,800"])
        time.sleep(1)
        run(["xdotool", "windowactivate", wid])
        time.sleep(0.5)
        # Focus the command-bar search field in the exact native window.
        run(["xdotool", "mousemove", "--window", wid, "760", "25", "click", "1"])
        time.sleep(0.8)
        with open(args.out, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["run", "mode", "query_bytes", "input_to_visible_capture_ms", "capture_hash", "region_changed", "capture_attempts"])
            # Cold lazy-index creation is triggered by the third byte. The
            # search-field hash proves that the input update became observable
            # after the synchronous event/index work rather than merely being
            # delivered to the X server.
            type_text(wid, args.query[:2])
            time.sleep(0.4)
            before = capture_hash(helper, wid, SEARCH_REGION)
            for control in range(1, 4):
                elapsed, current, changed = measure_capture_control(helper, wid, before, SEARCH_REGION)
                writer.writerow([0, "capture-control-search-no-input", 0, elapsed, current, changed, 1])
            before = capture_hash(helper, wid, SEARCH_REGION)
            elapsed, current, changed, attempts = measure_visible_change(helper, wid, before, "cold", SEARCH_REGION, args.query[2])
            writer.writerow([1, "cold-index-third-byte", 3, elapsed, current, changed, attempts])
            f.flush()
            time.sleep(1.0)
            for i in range(1, args.runs + 1):
                run(["xdotool", "key", "--window", wid, "ctrl+a"])
                time.sleep(0.1)
                type_text(wid, args.query[:-1])
                time.sleep(0.35)
                before = capture_hash(helper, wid, LIST_REGION)
                elapsed, current, changed, attempts = measure_visible_change(helper, wid, before, f"warm-{i}", LIST_REGION, args.query[-1])
                writer.writerow([i, "warm-full-query-final-byte", len(args.query.encode()), elapsed, current, changed, attempts])
                f.flush()
                time.sleep(0.25)
            # No-input list captures quantify the lower-bound harness cost included
            # in every warm measurement. They are context, not a subtraction that
            # would turn the proxy into exact frame-present latency.
            control_before = capture_hash(helper, wid, LIST_REGION)
            for control in range(1, 6):
                elapsed, current, changed = measure_capture_control(helper, wid, control_before, LIST_REGION)
                writer.writerow([0, "capture-control-list-no-input", 0, elapsed, current, changed, 1])
                f.flush()
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


if __name__ == "__main__":
    main()
