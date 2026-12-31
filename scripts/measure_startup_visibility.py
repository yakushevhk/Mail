#!/usr/bin/env python3
"""Measure process-start to BloodMail window visibility with optional cold-cache drops.

Visibility is a proxy for startup latency, not compositor frame-present latency. Cold mode
uses privileged drop_caches when available and records whether the drop succeeded.
"""
import argparse
import csv
import os
import subprocess
import time
from pathlib import Path


def window_pid_map():
    try:
        ids = subprocess.check_output(["xdotool", "search", "--name", "BloodMail"], text=True, stderr=subprocess.DEVNULL).split()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return {}
    out = {}
    for wid in ids:
        try:
            prop = subprocess.check_output(["xprop", "-id", wid, "_NET_WM_PID"], text=True, stderr=subprocess.DEVNULL)
            out[int(prop.strip().split()[-1])] = wid
        except (subprocess.CalledProcessError, ValueError, IndexError):
            pass
    return out


def drop_caches():
    sync = subprocess.run(["sync"], check=False)
    drop = subprocess.run(["sudo", "-n", "sh", "-c", "echo 3 > /proc/sys/vm/drop_caches"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    return sync.returncode == 0 and drop.returncode == 0


def measure(binary, label, run, mode, fixture, writer):
    cfg = f"/tmp/bloodmail-startup-{label}.prefs"
    state = f"/tmp/bloodmail-startup-{label}.state"
    for suffix in ("", ".bak"):
        for prefix in (cfg, state):
            try:
                os.unlink(prefix + suffix)
            except FileNotFoundError:
                pass
    dropped = False
    if mode == "cold":
        dropped = drop_caches()
    env = os.environ.copy()
    env.update({"DISPLAY": os.environ.get("DISPLAY", ":0"), "BLOODMAIL_CONFIG": cfg, "BLOODMAIL_STATE": state, "BLOODMAIL_FIXTURE": str(fixture)})
    start = time.perf_counter_ns()
    proc = subprocess.Popen([binary], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=env)
    visible = False
    deadline = time.time() + 5
    while time.time() < deadline:
        if proc.pid in window_pid_map():
            visible = True
            break
        if proc.poll() is not None:
            break
        time.sleep(0.005)
    end = time.perf_counter_ns()
    proc.terminate()
    try:
        proc.wait(timeout=4)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait(timeout=4)
    writer.writerow([run, label, mode, int(dropped), round((end - start) / 1_000_000, 3), int(visible)])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("baseline")
    p.add_argument("current")
    p.add_argument("--runs", type=int, default=5)
    p.add_argument("--mode", choices=["warm", "cold"], default="warm")
    p.add_argument("--fixture", type=int, default=1000)
    p.add_argument("--out", required=True)
    args = p.parse_args()
    if window_pid_map():
        raise SystemExit("existing BloodMail windows would invalidate startup measurement")
    with open(args.out, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["run", "binary", "mode", "cache_dropped", "window_visible_ms", "visible"])
        for i in range(1, args.runs + 1):
            measure(args.baseline, "baseline", i, args.mode, args.fixture, writer)
            measure(args.current, "current", i, args.mode, args.fixture, writer)
            f.flush()
            time.sleep(0.2)


if __name__ == "__main__":
    main()
