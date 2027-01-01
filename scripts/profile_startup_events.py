#!/usr/bin/env python3
"""Paired startup phase probe for the native fixture.

Measures process-spawn-to-X11-window visibility and, separately, the first
capture containing non-black client pixels. Also snapshots user/system CPU
ticks and minor/major faults at those timestamps. The content timestamp is an
observable-capture upper bound rather than compositor frame-present timing.
"""
import argparse
import csv
import os
import subprocess
import time
from pathlib import Path

from PIL import Image

PROBE_REGION = (12, 8, 420, 48)
PROBE_GEOMETRY = f"{PROBE_REGION[2]-PROBE_REGION[0]}x{PROBE_REGION[3]-PROBE_REGION[1]}+{PROBE_REGION[0]}+{PROBE_REGION[1]}"


def run_quiet(cmd):
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)


def stat_snapshot(pid):
    try:
        parts = Path(f"/proc/{pid}/stat").read_text().split()
        status = Path(f"/proc/{pid}/status").read_text().splitlines()
        rss = 0
        threads = 0
        for line in status:
            if line.startswith("VmRSS:"):
                rss = int(line.split()[1])
            elif line.startswith("Threads:"):
                threads = int(line.split()[1])
        return {
            "minflt": int(parts[9]),
            "majflt": int(parts[11]),
            "utime": int(parts[13]),
            "stime": int(parts[14]),
            "rss_kb": rss,
            "threads": threads,
        }
    except Exception:
        return {"minflt": 0, "majflt": 0, "utime": 0, "stime": 0, "rss_kb": 0, "threads": 0}


def pid_owned_window(pid):
    try:
        ids = subprocess.check_output(["xdotool", "search", "--name", "BloodMail"], text=True).split()
    except Exception:
        return ""
    for candidate in ids:
        try:
            owner = subprocess.check_output(["xprop", "-id", candidate, "_NET_WM_PID"], text=True).strip().split()[-1]
            if int(owner) == pid:
                return candidate
        except Exception:
            pass
    return ""


def capture_content(wid, target):
    run_quiet(["import", "-window", wid, "-crop", PROBE_GEOMETRY, target])
    try:
        im = Image.open(target).convert("RGB")
        # Dark client background is exactly near-black before text/chrome is
        # rasterized. Count visibly non-black pixels rather than comparing with
        # a prior capture so the first painted frame is detected directly.
        return sum(1 for r, g, b in im.getdata() if max(r, g, b) > 20)
    except Exception:
        return 0


def measure_one(binary, label, run_ix, fixture, timeout_ms):
    cfg = f"/tmp/bloodmail-startup-profile-{label}.prefs"
    state = f"/tmp/bloodmail-startup-profile-{label}.state"
    for base in (cfg, state):
        for suffix in ("", ".bak"):
            try:
                os.unlink(base + suffix)
            except FileNotFoundError:
                pass
    env = os.environ.copy()
    env.update({
        "BLOODMAIL_CONFIG": cfg,
        "BLOODMAIL_STATE": state,
        "BLOODMAIL_FIXTURE": str(fixture),
        "DISPLAY": os.environ.get("DISPLAY", ":0"),
    })
    start = time.perf_counter_ns()
    proc = subprocess.Popen([binary], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    spawn_ms = (time.perf_counter_ns() - start) / 1e6
    deadline = time.perf_counter() + timeout_ms / 1000.0
    wid = ""
    window_ms = ""
    window_stat = None
    while time.perf_counter() < deadline:
        wid = pid_owned_window(proc.pid)
        if wid:
            window_ms = (time.perf_counter_ns() - start) / 1e6
            window_stat = stat_snapshot(proc.pid)
            break
        if proc.poll() is not None:
            break
        time.sleep(0.002)
    content_ms = ""
    content_stat = None
    pixels = 0
    if wid:
        capture_deadline = time.perf_counter() + max(0.2, timeout_ms / 1000.0)
        target = f"/tmp/bloodmail-startup-content-{label}.png"
        while time.perf_counter() < capture_deadline:
            pixels = capture_content(wid, target)
            if pixels > 24:
                content_ms = (time.perf_counter_ns() - start) / 1e6
                content_stat = stat_snapshot(proc.pid)
                break
            if proc.poll() is not None:
                break
            time.sleep(0.015)
    final_stat = stat_snapshot(proc.pid)
    try:
        proc.terminate()
        proc.wait(timeout=2)
    except Exception:
        try:
            proc.kill()
            proc.wait(timeout=2)
        except Exception:
            pass
    def stat_fields(prefix, st):
        if st is None:
            return ["", "", "", "", "", ""]
        return [st["utime"], st["stime"], st["minflt"], st["majflt"], st["rss_kb"], st["threads"]]
    return [
        run_ix, label, round(spawn_ms, 3), round(window_ms, 3) if window_ms != "" else "",
        round(content_ms, 3) if content_ms != "" else "", pixels,
        *stat_fields("window", window_stat), *stat_fields("content", content_stat),
        final_stat["utime"], final_stat["stime"], final_stat["minflt"], final_stat["majflt"], final_stat["rss_kb"], final_stat["threads"],
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("baseline")
    ap.add_argument("current")
    ap.add_argument("--fixture", default="1000")
    ap.add_argument("--runs", type=int, default=30)
    ap.add_argument("--timeout-ms", type=int, default=1200)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    header = [
        "run", "binary", "spawn_ms", "window_ms", "content_ms", "content_pixels",
        "window_utime", "window_stime", "window_minflt", "window_majflt", "window_rss_kb", "window_threads",
        "content_utime", "content_stime", "content_minflt", "content_majflt", "content_rss_kb", "content_threads",
        "final_utime", "final_stime", "final_minflt", "final_majflt", "final_rss_kb", "final_threads",
    ]
    with open(args.out, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for ix in range(1, args.runs + 1):
            writer.writerow(measure_one(args.baseline, "baseline", ix, args.fixture, args.timeout_ms))
            f.flush()
            writer.writerow(measure_one(args.current, "current", ix, args.fixture, args.timeout_ms))
            f.flush()


if __name__ == "__main__":
    main()
