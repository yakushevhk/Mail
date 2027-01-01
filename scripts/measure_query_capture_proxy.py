#!/usr/bin/env python3
"""Measure native search-input-to-image-capture upper-bound proxies.

The warm full-query measurement types all but the final query byte first, then
measures the final byte through X11 input delivery and ImageMagick window capture.
This is not frame-present latency and includes capture/encode time. The cold-index
measurement separately measures the third byte that lazily constructs the index.
"""
import argparse
import csv
import os
import subprocess
import time
from pathlib import Path

from PIL import Image, ImageChops


def run(cmd):
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)



def list_region_changed(before_path, after_path):
    """Return changed pixel count in the message-list region.

    The crop intentionally excludes the search field and caret so a match is
    evidence that the visible result list changed, not merely that text input
    focus or caret state changed. Coordinates are physical X11 pixels for the
    1280x800 window arranged by this script.
    """
    try:
        before = Image.open(before_path).convert("RGB").crop((240, 110, 650, 700))
        after = Image.open(after_path).convert("RGB").crop((240, 110, 650, 700))
        if before.size != after.size:
            return -1
        diff = ImageChops.difference(before, after).convert("L")
        return sum(1 for value in diff.getdata() if value > 8)
    except Exception:
        return -1

def type_text(wid, text):
    if text:
        run(["xdotool", "type", "--window", wid, "--delay", "1", text])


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
        wid = ids[-1]
        run(["wmctrl", "-i", "-r", wid, "-e", "0,0,0,1280,800"])
        time.sleep(1)
        run(["xdotool", "windowactivate", wid])
        time.sleep(0.5)
        # Focus the command-bar search field in the exact native window.
        run(["xdotool", "mousemove", "--window", wid, "760", "48", "click", "1"])
        time.sleep(0.8)
        with open(args.out, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["run", "mode", "query_bytes", "input_to_capture_ms", "capture_file_bytes", "list_region_pixels_changed"])
            # Cold lazy-index creation is triggered by the third byte.
            type_text(wid, args.query[:2])
            time.sleep(0.2)
            target = f"{args.capture_prefix}-cold.png"
            before_target = f"{args.capture_prefix}-cold-before.png"
            run(["import", "-window", wid, before_target])
            start = time.perf_counter_ns()
            type_text(wid, args.query[2])
            run(["import", "-window", wid, target])
            end = time.perf_counter_ns()
            changed = list_region_changed(before_target, target)
            writer.writerow([1, "cold-index-third-byte", 3, round((end - start) / 1_000_000, 3), Path(target).stat().st_size if Path(target).exists() else 0, changed])
            f.flush()
            time.sleep(1.0)
            for i in range(1, args.runs + 1):
                run(["xdotool", "key", "--window", wid, "ctrl+a"])
                time.sleep(0.1)
                type_text(wid, args.query[:-1])
                time.sleep(0.25)
                target = f"{args.capture_prefix}-warm-{i}.png"
                before_target = f"{args.capture_prefix}-warm-{i}-before.png"
                run(["import", "-window", wid, before_target])
                start = time.perf_counter_ns()
                type_text(wid, args.query[-1])
                run(["import", "-window", wid, target])
                end = time.perf_counter_ns()
                changed = list_region_changed(before_target, target)
                writer.writerow([i, "warm-full-query-final-byte", len(args.query.encode()), round((end - start) / 1_000_000, 3), Path(target).stat().st_size if Path(target).exists() else 0, changed])
                f.flush()
                time.sleep(0.25)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


if __name__ == "__main__":
    main()
