#!/usr/bin/env python3
"""Measure native search-input-to-visible-capture upper-bound proxies.

The warm full-query measurement types all but the final query byte first, then
measures the final byte until a cropped X11 capture proves that the message-list
pixels changed. The cold-index measurement separately measures the third byte
that lazily constructs the index until the search field itself becomes visible.
These are real end-to-end UI input-to-observable-update upper bounds, not
frame-present latency: capture/encode time and capture polling quantization are
included.
"""
import argparse
import csv
import os
import subprocess
import time
from pathlib import Path

from PIL import Image, ImageChops

LIST_REGION = (270, 145, 650, 360)
SEARCH_REGION = (675, 10, 875, 45)


def run(cmd):
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)


def type_text(wid, text):
    if text:
        run(["xdotool", "type", "--window", wid, "--delay", "1", text])


def capture_region(wid, target, region):
    x1, y1, x2, y2 = region
    geometry = f"{x2 - x1}x{y2 - y1}+{x1}+{y1}"
    run(["import", "-window", wid, "-crop", geometry, target])


def pixels_changed(before_path, after_path):
    try:
        before = Image.open(before_path).convert("RGB")
        after = Image.open(after_path).convert("RGB")
        if before.size != after.size:
            return -1
        diff = ImageChops.difference(before, after).convert("L")
        return sum(1 for value in diff.tobytes() if value > 8)
    except Exception:
        return -1


def measure_capture_control(wid, before_path, target, region):
    """Measure one no-input capture+compare cycle for harness-cost context."""
    start = time.perf_counter_ns()
    capture_region(wid, target, region)
    changed = pixels_changed(before_path, target)
    elapsed_ms = (time.perf_counter_ns() - start) / 1_000_000
    size = Path(target).stat().st_size if Path(target).exists() else 0
    return round(elapsed_ms, 3), size, changed


def measure_visible_change(wid, before_path, capture_prefix, mode, region, typed_text, timeout_s=2.5):
    """Type text and poll cropped captures until the region visibly changes.

    The reported timestamp is completion of the first capture that observed the
    changed pixels. It therefore remains an upper bound even though the crop
    makes capture cost much smaller than a full-window PNG encode.
    """
    start = time.perf_counter_ns()
    type_text(wid, typed_text)
    deadline = time.perf_counter() + timeout_s
    attempt = 0
    changed = 0
    target = ""
    elapsed_ms = timeout_s * 1000.0
    while time.perf_counter() < deadline:
        attempt += 1
        target = f"{capture_prefix}-{mode}-{attempt}.png"
        capture_region(wid, target, region)
        changed = pixels_changed(before_path, target)
        if changed > 0:
            elapsed_ms = (time.perf_counter_ns() - start) / 1_000_000
            break
        # Avoid starving the single-threaded X11/render path with continuous
        # ImageMagick captures; this bounded polling quantum is part of the
        # honestly reported upper bound.
        time.sleep(0.02)
    size = Path(target).stat().st_size if target and Path(target).exists() else 0
    return round(elapsed_ms, 3), size, changed, attempt


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("--fixture", default="100000")
    parser.add_argument("--query", default="Scaled conversation 99999")
    parser.add_argument("--runs", type=int, default=12)
    parser.add_argument("--out", required=True)
    parser.add_argument("--capture-prefix", default="/tmp/bloodmail-query-proxy")
    args = parser.parse_args()
    if len(args.query) < 4:
        raise SystemExit("query must be at least four bytes")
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
        time.sleep(3)
        ids = subprocess.check_output(["xdotool", "search", "--name", "BloodMail"], text=True).split()
        wid = ""
        for candidate in ids:
            try:
                owner = subprocess.check_output(["xprop", "-id", candidate, "_NET_WM_PID"], text=True).strip().split()[-1]
                if int(owner) == proc.pid:
                    wid = candidate
                    break
            except Exception:
                pass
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
            writer.writerow(["run", "mode", "query_bytes", "input_to_visible_capture_ms", "capture_file_bytes", "pixels_changed", "capture_attempts"])
            # Cold lazy-index creation is triggered by the third byte. The
            # search-field crop proves that the input update became observable
            # after the synchronous event/index work rather than merely being
            # delivered to the X server.
            type_text(wid, args.query[:2])
            time.sleep(0.4)
            before = f"{args.capture_prefix}-cold-before.png"
            capture_region(wid, before, SEARCH_REGION)
            for control in range(1, 4):
                elapsed, size, changed = measure_capture_control(wid, before, f"{args.capture_prefix}-search-control-{control}.png", SEARCH_REGION)
                writer.writerow([0, "capture-control-search-no-input", 0, elapsed, size, changed, 1])
            before = f"{args.capture_prefix}-cold-before.png"
            capture_region(wid, before, SEARCH_REGION)
            elapsed, size, changed, attempts = measure_visible_change(wid, before, args.capture_prefix, "cold", SEARCH_REGION, args.query[2])
            writer.writerow([1, "cold-index-third-byte", 3, elapsed, size, changed, attempts])
            f.flush()
            time.sleep(1.0)
            for i in range(1, args.runs + 1):
                run(["xdotool", "key", "--window", wid, "ctrl+a"])
                time.sleep(0.1)
                type_text(wid, args.query[:-1])
                time.sleep(0.35)
                before = f"{args.capture_prefix}-warm-{i}-before.png"
                capture_region(wid, before, LIST_REGION)
                elapsed, size, changed, attempts = measure_visible_change(wid, before, args.capture_prefix, f"warm-{i}", LIST_REGION, args.query[-1])
                writer.writerow([i, "warm-full-query-final-byte", len(args.query.encode()), elapsed, size, changed, attempts])
                f.flush()
                time.sleep(0.25)
            # No-input list captures quantify the lower-bound harness cost included
            # in every warm measurement. They are context, not a subtraction that
            # would turn the proxy into exact frame-present latency.
            control_before = f"{args.capture_prefix}-list-control-before.png"
            capture_region(wid, control_before, LIST_REGION)
            for control in range(1, 6):
                elapsed, size, changed = measure_capture_control(wid, control_before, f"{args.capture_prefix}-list-control-{control}.png", LIST_REGION)
                writer.writerow([0, "capture-control-list-no-input", 0, elapsed, size, changed, 1])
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
