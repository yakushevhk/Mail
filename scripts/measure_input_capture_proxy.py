#!/usr/bin/env python3
"""Measure honest input-to-image-capture proxies for native list interactions.

This is not frame-present latency: the number includes input delivery plus ImageMagick
window capture/encode time and is reported only as an upper-bound harness proxy.
"""
import argparse
import csv
import os
import subprocess
import time
from pathlib import Path


def run(cmd):
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("--fixture", type=int, default=100000)
    parser.add_argument("--runs", type=int, default=15)
    parser.add_argument("--out", default="/tmp/bloodmail-input-capture-proxy.csv")
    args = parser.parse_args()
    cfg = "/tmp/bloodmail-input-proxy.prefs"
    state = "/tmp/bloodmail-input-proxy.state"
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
        run(["wmctrl", "-r", "BloodMail", "-e", "0,0,0,1280,800"])
        time.sleep(1)
        ids = subprocess.check_output(["xdotool", "search", "--name", "BloodMail"], text=True).split()
        wid = ids[-1]
        with open(args.out, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["run", "action", "input_to_capture_ms", "capture_file_bytes"])
            actions = ["Down", "Down", "Page_Down", "Up", "Page_Up"]
            for i in range(args.runs):
                action = actions[i % len(actions)]
                target = f"/tmp/bloodmail-input-proxy-{i}.png"
                start = time.perf_counter_ns()
                run(["xdotool", "key", "--window", wid, action])
                run(["import", "-window", wid, target])
                end = time.perf_counter_ns()
                size = Path(target).stat().st_size if Path(target).exists() else 0
                writer.writerow([i + 1, action, round((end - start) / 1_000_000, 3), size])
                f.flush()
                time.sleep(0.4)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
