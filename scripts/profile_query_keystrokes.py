#!/usr/bin/env python3
"""Profile observable native search updates after each actual keystroke.

This drives the real X11 window with xdotool and records the first cropped
capture that proves either the search field or message list pixels changed.
Timestamps are input-to-observable-capture upper bounds: they include X11,
capture/encode cost, and polling quantization, not exact compositor presents.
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


def capture_region(wid, target, region):
    x1, y1, x2, y2 = region
    run(["import", "-window", wid, "-crop", f"{x2-x1}x{y2-y1}+{x1}+{y1}", target])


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


def type_char(wid, ch):
    run(["xdotool", "type", "--window", wid, "--delay", "1", ch])


def pid_owned_window(pid):
    found = subprocess.run(["xdotool", "search", "--name", "BloodMail"], text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False)
    ids = found.stdout.split()
    for candidate in ids:
        try:
            owner = subprocess.check_output(["xprop", "-id", candidate, "_NET_WM_PID"], text=True).strip().split()[-1]
            if int(owner) == pid:
                return candidate
        except Exception:
            pass
    return ""


def measure_keystroke(wid, prefix, stem, ch, timeout_s=1.2):
    before_list = f"{stem}-before-list.png"
    before_search = f"{stem}-before-search.png"
    capture_region(wid, before_list, LIST_REGION)
    capture_region(wid, before_search, SEARCH_REGION)
    start = time.perf_counter_ns()
    type_char(wid, ch)
    deadline = time.perf_counter() + timeout_s
    list_ms = ""
    search_ms = ""
    list_changed = 0
    search_changed = 0
    attempts = 0
    while time.perf_counter() < deadline and (list_ms == "" or search_ms == ""):
        attempts += 1
        now = time.perf_counter_ns()
        if list_ms == "":
            target = f"{stem}-list-{attempts}.png"
            capture_region(wid, target, LIST_REGION)
            list_changed = pixels_changed(before_list, target)
            if list_changed > 0:
                list_ms = (time.perf_counter_ns() - start) / 1e6
        if search_ms == "":
            target = f"{stem}-search-{attempts}.png"
            capture_region(wid, target, SEARCH_REGION)
            search_changed = pixels_changed(before_search, target)
            if search_changed > 0:
                search_ms = (time.perf_counter_ns() - start) / 1e6
        if list_ms == "" or search_ms == "":
            time.sleep(0.015)
    elapsed = (time.perf_counter_ns() - start) / 1e6
    return {
        "prefix_len": len(prefix.encode()),
        "prefix": prefix,
        "list_ms": round(list_ms, 3) if list_ms != "" else "",
        "list_changed": list_changed,
        "search_ms": round(search_ms, 3) if search_ms != "" else "",
        "search_changed": search_changed,
        "attempts": attempts,
        "elapsed_budget_ms": round(elapsed, 3),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("binary")
    ap.add_argument("--fixture", default="realistic:100000")
    ap.add_argument("--query", default="owner-99998")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--out", required=True)
    ap.add_argument("--capture-prefix", default="/tmp/bloodmail-keys")
    args = ap.parse_args()
    cfg = "/tmp/bloodmail-keys.prefs"
    state = "/tmp/bloodmail-keys.state"
    for base in (cfg, state):
        for suffix in ("", ".bak"):
            try:
                os.unlink(base + suffix)
            except FileNotFoundError:
                pass
    env = os.environ.copy()
    env.update({"BLOODMAIL_CONFIG": cfg, "BLOODMAIL_STATE": state, "BLOODMAIL_FIXTURE": args.fixture, "DISPLAY": os.environ.get("DISPLAY", ":0")})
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
        time.sleep(1.2)
        run(["xdotool", "windowactivate", wid])
        time.sleep(0.4)
        run(["xdotool", "mousemove", "--window", wid, "760", "25", "click", "1"])
        time.sleep(0.6)
        with open(args.out, "w", newline="") as f:
            fields = ["run", "key_index", "prefix_len", "prefix", "list_ms", "list_changed", "search_ms", "search_changed", "attempts", "elapsed_budget_ms"]
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            for run_ix in range(1, args.runs + 1):
                run(["xdotool", "key", "--window", wid, "ctrl+a"])
                time.sleep(0.15)
                run(["xdotool", "key", "--window", wid, "BackSpace"])
                time.sleep(0.35)
                typed = ""
                for ix, ch in enumerate(args.query, 1):
                    typed += ch
                    stem = f"{args.capture_prefix}-r{run_ix}-k{ix}"
                    row = measure_keystroke(wid, typed, stem, ch)
                    row.update({"run": run_ix, "key_index": ix})
                    writer.writerow(row)
                    f.flush()
                    time.sleep(0.08)
                time.sleep(0.5)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=4)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


if __name__ == "__main__":
    main()
