#!/usr/bin/env python3
"""Paired startup phase probe for the native fixture.

Measures process-spawn-to-X11-window visibility and, separately, the first
capture containing bright text/content pixels in the conversation-list region.
Unlike a titlebar-only probe, this avoids counting empty chrome as mail content.
A direct XCB GetImage helper keeps capture overhead near 1-3 ms instead of the
prior roughly 100 ms ImageMagick/PNG path. Also snapshots user/system CPU
ticks and minor/major faults at those timestamps. The content timestamp is an
observable-capture upper bound rather than compositor frame-present timing.
"""
import argparse
import csv
import os
import subprocess
import time
from pathlib import Path

PROBE_REGION = (220, 150, 520, 195)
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


def ensure_capture_helper():
    helper = Path("/tmp/bloodmail-xcb-count-bright")
    source = Path(__file__).with_name("xcb_count_bright.c")
    try:
        if helper.exists() and helper.stat().st_mtime >= source.stat().st_mtime:
            return str(helper)
        subprocess.run(["cc", "-O2", "-Wall", "-Wextra", "-o", str(helper), str(source), "-lxcb"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return str(helper)
    except Exception:
        return ""


def capture_content(helper, wid):
    """Count bright pixels with a direct XCB GetImage request.

    The previous ImageMagick path spent roughly 100 ms in process startup and
    PNG encode even for a tiny crop, which dominated the measured timestamp.
    This helper normally completes in about 1-3 ms on the validation X11 host;
    the remaining value is still an observable-capture upper bound, not a
    compositor frame-present timestamp.
    """
    try:
        out = subprocess.check_output([
            helper, wid,
            str(PROBE_REGION[0]), str(PROBE_REGION[1]),
            str(PROBE_REGION[2] - PROBE_REGION[0]), str(PROBE_REGION[3] - PROBE_REGION[1]),
            "100",
        ], text=True, stderr=subprocess.DEVNULL)
        return int(out.strip())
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
    helper = ensure_capture_helper()
    if wid and helper:
        capture_deadline = time.perf_counter() + max(0.2, timeout_ms / 1000.0)
        while time.perf_counter() < capture_deadline:
            pixels = capture_content(helper, wid)
            if pixels > 200:
                content_ms = (time.perf_counter_ns() - start) / 1e6
                content_stat = stat_snapshot(proc.pid)
                break
            if proc.poll() is not None:
                break
            time.sleep(0.004)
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
