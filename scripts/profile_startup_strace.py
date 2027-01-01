#!/usr/bin/env python3
"""Summarize one native startup strace into approximate phase timestamps.

The X11 protocol does not expose create/map as separate syscalls, so window
and paint milestones are conservative textual markers: first window-title write,
first GPU/DRI3 extension traffic, and first non-black full-window-sized write. They are
useful for phase isolation but are not exact compositor frame-present times.
"""
import argparse
import csv
import os
import re
import signal
import subprocess
import time
from pathlib import Path

TS = re.compile(r"^(\d+\.\d+)")


def timestamp(line):
    match = TS.match(line)
    return float(match.group(1)) if match else None


def first_ts(lines, needle, start=0.0):
    for line in lines:
        if needle in line:
            ts = timestamp(line)
            if ts is not None and ts >= start:
                return ts
    return None


def first_large_x_write(lines, start=0.0):
    for line in lines:
        if "writev(5," not in line:
            continue
        ts = timestamp(line)
        if ts is None or ts < start:
            continue
        try:
            result = int(line.rsplit("=", 1)[1].strip())
        except Exception:
            continue
        # The first full-window write is commonly an all-zero black clear while
        # the following write carries the dark theme's nonzero background. Use
        # the escaped iov prefix as a conservative non-black content marker.
        if result >= 1_000_000 and 'iov_base="\\0\\0\\0' not in line:
            return ts, result
    return None, 0


def profile(binary, label, fixture, outdir):
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    prefix = outdir / f"{label}-strace"
    for old in outdir.glob(f"{label}-strace.*"):
        old.unlink()
    cfg = f"/tmp/bloodmail-strace-{label}.prefs"
    state = f"/tmp/bloodmail-strace-{label}.state"
    for base in (cfg, state):
        for suffix in ("", ".bak"):
            try:
                os.unlink(base + suffix)
            except FileNotFoundError:
                pass
    env = os.environ.copy()
    env.update({"BLOODMAIL_CONFIG": cfg, "BLOODMAIL_STATE": state, "BLOODMAIL_FIXTURE": str(fixture), "DISPLAY": os.environ.get("DISPLAY", ":0")})
    proc = subprocess.Popen(
        ["strace", "-ff", "-ttt", "-o", str(prefix), binary],
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    time.sleep(2.0)
    try:
        os.killpg(proc.pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    try:
        proc.wait(timeout=3)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        proc.wait(timeout=3)
    logs = sorted(outdir.glob(f"{label}-strace.*"), key=lambda p: p.stat().st_size, reverse=True)
    if not logs:
        raise SystemExit(f"no strace output for {label}")
    lines = logs[0].read_text(errors="replace").splitlines()
    exec_ts = next((timestamp(line) for line in lines if "execve(" in line and timestamp(line) is not None), None)
    if exec_ts is None:
        raise SystemExit(f"no execve timestamp for {label}")
    compose_open = first_ts(lines, "/Compose", exec_ts)
    xconnect = first_ts(lines, 'sun_path=@"/tmp/.X11-unix/', exec_ts)
    xkb_rules = first_ts(lines, "/xkb/rules/evdev", exec_ts)
    title_write = first_ts(lines, "BloodMai", exec_ts)
    dri3 = first_ts(lines, "DRI3", exec_ts)
    large_write, large_bytes = first_large_x_write(lines, exec_ts)

    def ms(ts):
        return round((ts - exec_ts) * 1000.0, 3) if ts is not None else ""

    return {
        "binary": label,
        "exec_to_compose_open_ms": ms(compose_open),
        "compose_open_to_x11_connect_ms": round((xconnect - compose_open) * 1000.0, 3) if compose_open and xconnect else "",
        "exec_to_x11_connect_ms": ms(xconnect),
        "exec_to_xkb_rules_ms": ms(xkb_rules),
        "exec_to_window_title_write_ms": ms(title_write),
        "exec_to_gpu_dri3_ms": ms(dri3),
        "exec_to_first_nonblack_large_x_write_ms": ms(large_write),
        "first_nonblack_large_x_write_bytes": large_bytes,
        "main_log": str(logs[0]),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("baseline")
    ap.add_argument("current")
    ap.add_argument("--fixture", default="realistic:100000")
    ap.add_argument("--out", required=True)
    ap.add_argument("--work", default="/tmp/bloodmail-startup-strace")
    args = ap.parse_args()
    rows = [
        profile(args.baseline, "baseline", args.fixture, args.work),
        profile(args.current, "current", args.fixture, args.work),
    ]
    fields = list(rows[0].keys())
    with open(args.out, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
