#!/usr/bin/env python3
"""Concurrent BloodMail fixture-scale soak with a bounded active-input phase, then idle.

The input phase uses focused XTest key events for list navigation. Window-directed
`xdotool key --window` events were physically tested and are not sufficient here: they
can be ignored by this shell. Samples are process RSS, thread
count, and CPU ticks; this is not a frame-present or compositor latency measurement.
"""
import argparse
import csv
import os
import subprocess
import time
from pathlib import Path


def read_proc(pid: int):
    try:
        status = Path(f"/proc/{pid}/status").read_text()
        stat = Path(f"/proc/{pid}/stat").read_text().split()
        rss = 0
        threads = 0
        for line in status.splitlines():
            if line.startswith("VmRSS:"):
                rss = int(line.split()[1])
            elif line.startswith("Threads:"):
                threads = int(line.split()[1])
        cpu_ticks = int(stat[13]) + int(stat[14])
        return rss, threads, cpu_ticks
    except (FileNotFoundError, ProcessLookupError, IndexError, ValueError):
        return 0, 0, 0


def windows_by_pid():
    result = {}
    try:
        ids = subprocess.check_output(["xdotool", "search", "--name", "BloodMail"], text=True).split()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return result
    for wid in ids:
        try:
            prop = subprocess.check_output(["xprop", "-id", wid, "_NET_WM_PID"], text=True)
            pid = int(prop.strip().split()[-1])
            result[pid] = wid
        except (subprocess.CalledProcessError, ValueError, IndexError):
            pass
    return result


def arrange_window(wid: str, x: int):
    subprocess.run(["wmctrl", "-i", "-r", wid, "-e", f"0,{x},0,1280,900"], check=False)


def send_key(wid: str, key: str):
    subprocess.run(["xdotool", "windowactivate", wid], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    time.sleep(0.08)
    subprocess.run(["xdotool", "key", key], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("--minutes", type=int, default=30)
    parser.add_argument("--scales", default="50000,100000")
    parser.add_argument("--out", default="/tmp/bloodmail-active-soak.csv")
    parser.add_argument("--log-dir", default="/tmp/bloodmail-active-soak-logs")
    args = parser.parse_args()

    scales = [x for x in args.scales.split(",") if x]

    def fixture_value(scale):
        return scale if ":" in scale else f"realistic:{scale}"

    def safe_scale(scale):
        return scale.replace(":", "-")
    log_dir = Path(args.log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)
    procs = {}
    logs = {}
    start = time.time()
    active_seconds = args.minutes * 30
    key_cycle = ["Down", "Down", "Down", "Up", "Page_Down", "Page_Up"]
    key_index = 0
    last_input = 0.0
    try:
        for scale in scales:
            scale_name = safe_scale(scale)
            out_log = open(log_dir / f"app-{scale_name}.out", "wb")
            err_log = open(log_dir / f"app-{scale_name}.err", "wb")
            env = os.environ.copy()
            env["BLOODMAIL_CONFIG"] = f"/tmp/bloodmail-active-soak-{scale_name}.prefs"
            env["BLOODMAIL_STATE"] = f"/tmp/bloodmail-active-soak-{scale_name}.state"
            env["BLOODMAIL_FIXTURE"] = fixture_value(scale)
            for suffix in ("", ".bak"):
                for prefix in (env["BLOODMAIL_CONFIG"], env["BLOODMAIL_STATE"]):
                    try:
                        os.unlink(prefix + suffix)
                    except FileNotFoundError:
                        pass
            procs[scale] = subprocess.Popen([args.binary], stdout=out_log, stderr=err_log, env=env)
            logs[scale] = (out_log, err_log)

        deadline = start + args.minutes * 60 + 0.5
        next_sample = start
        sample = 0
        arranged = False
        with open(args.out, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["scale", "sample", "elapsed_seconds", "phase", "pid", "rss_kb", "threads", "cpu_ticks"])
            while time.time() <= deadline:
                now = time.time()
                elapsed = now - start
                phase = "active" if elapsed < active_seconds else "idle"
                if not arranged and elapsed >= 3:
                    pid_windows = windows_by_pid()
                    for index, scale in enumerate(scales):
                        wid = pid_windows.get(procs[scale].pid)
                        if wid:
                            arrange_window(wid, index * 1280)
                    arranged = True
                if phase == "active" and now - last_input >= 4.0:
                    pid_windows = windows_by_pid()
                    for scale_index, scale in enumerate(scales):
                        wid = pid_windows.get(procs[scale].pid)
                        if wid:
                            send_key(wid, key_cycle[(key_index + scale_index) % len(key_cycle)])
                    key_index += 1
                    last_input = now
                if now >= next_sample:
                    for scale, proc in procs.items():
                        rss, threads, cpu_ticks = read_proc(proc.pid)
                        writer.writerow([scale, sample, int(elapsed), phase, proc.pid, rss, threads, cpu_ticks])
                    f.flush()
                    sample += 1
                    next_sample += 30
                time.sleep(0.2)
    finally:
        for proc in procs.values():
            proc.terminate()
        for proc in procs.values():
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=5)
        for out_log, err_log in logs.values():
            out_log.close()
            err_log.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
