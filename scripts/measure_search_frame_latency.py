#!/usr/bin/env python3
"""Measure search-key input against wgpu present-call completion on Linux.

This is an honest upper-bound proxy, not exact scanout/frame-present timing:
`wgpuSurfacePresent` completion is the last observable application-visible point
before compositor and display delivery. The final query byte is injected with a
real XTest key press/release; earlier prefix bytes are typed outside the timed
region. CSV timestamps are milliseconds after process exec using CLOCK_MONOTONIC.
"""
import argparse
import csv
import ctypes
import os
import subprocess
import time
from pathlib import Path


def run(cmd):
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)


def compile_tracer():
    source = Path(__file__).with_name("startup_stage_trace.c")
    target = Path("/tmp/bloodmail-stage-trace.so")
    if target.exists() and target.stat().st_mtime >= source.stat().st_mtime:
        return str(target)
    cflags = subprocess.check_output(
        ["pkg-config", "--cflags", "freetype2", "fontconfig", "harfbuzz", "xkbcommon", "xcb"], text=True
    ).split()
    cmd = [
        "cc", "-O2", "-shared", "-fPIC", *cflags, str(source), "-o", str(target),
        "-lxcb", "-lwgpu_native", "-lfontconfig", "-lfreetype", "-lharfbuzz", "-lxkbcommon", "-ldl", "-lpthread",
    ]
    subprocess.check_call(cmd)
    return str(target)


def proc_start_mono(pid):
    stat = Path(f"/proc/{pid}/stat").read_text()
    fields = stat[stat.rfind(")") + 2 :].split()
    return int(fields[19]) / os.sysconf(os.sysconf_names["SC_CLK_TCK"])


class XTest:
    def __init__(self):
        self.x11 = ctypes.CDLL("libX11.so.6")
        self.xtst = ctypes.CDLL("libXtst.so.6")
        self.x11.XOpenDisplay.argtypes = [ctypes.c_char_p]
        self.x11.XOpenDisplay.restype = ctypes.c_void_p
        self.x11.XStringToKeysym.argtypes = [ctypes.c_char_p]
        self.x11.XStringToKeysym.restype = ctypes.c_ulong
        self.x11.XKeysymToKeycode.argtypes = [ctypes.c_void_p, ctypes.c_ulong]
        self.x11.XKeysymToKeycode.restype = ctypes.c_uint
        self.x11.XFlush.argtypes = [ctypes.c_void_p]
        self.xtst.XTestFakeKeyEvent.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_int, ctypes.c_ulong]
        self.display = self.x11.XOpenDisplay(None)
        if not self.display:
            raise RuntimeError("XOpenDisplay failed")

    def key(self, ch):
        keysym = self.x11.XStringToKeysym(ch.encode("ascii"))
        keycode = self.x11.XKeysymToKeycode(self.display, keysym)
        if not keycode:
            raise RuntimeError(f"no keycode for {ch!r}")
        self.xtst.XTestFakeKeyEvent(self.display, keycode, 1, 0)
        self.xtst.XTestFakeKeyEvent(self.display, keycode, 0, 0)
        self.x11.XFlush(self.display)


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


def parse_presents(path):
    rows = []
    for line in open(path, errors="ignore"):
        if "wgpuSurfacePresent exit" in line:
            parts = line.split()
            rows.append((float(parts[1]), float(parts[2]), float(parts[3])))
    return rows


def percentile(values, q):
    if not values:
        return ""
    ordered = sorted(values)
    return round(ordered[int((len(ordered) - 1) * q)], 3)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("--fixture", default="realistic:100000")
    parser.add_argument("--query", default="owner-99998")
    parser.add_argument("--runs", type=int, default=20)
    parser.add_argument("--settle-ms", type=int, default=900)
    parser.add_argument("--out", required=True)
    parser.add_argument("--trace-out", default="/tmp/bloodmail-frame-trace.err")
    args = parser.parse_args()
    if len(args.query) < 2 or not args.query[-1].isascii() or not args.query[-1].isprintable():
        raise SystemExit("query final byte must be printable ASCII")
    tracer = compile_tracer()
    cfg = "/tmp/bloodmail-frame-latency.prefs"
    state = "/tmp/bloodmail-frame-latency.state"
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
        "BLOODMAIL_FIXTURE": args.fixture,
        "DISPLAY": os.environ.get("DISPLAY", ":0"),
        "LD_PRELOAD": tracer,
    })
    with open(args.trace_out, "w") as trace:
        proc = subprocess.Popen([args.binary], env=env, stdout=subprocess.DEVNULL, stderr=trace)
        inputs = []
        try:
            start = proc_start_mono(proc.pid)
            deadline = time.time() + 5
            wid = ""
            while time.time() < deadline and not wid:
                wid = pid_owned_window(proc.pid)
                time.sleep(0.05)
            if not wid:
                raise SystemExit("pid-owned BloodMail window not found")
            run(["wmctrl", "-i", "-r", wid, "-e", "0,0,0,1280,800"])
            time.sleep(1.0)
            run(["xdotool", "windowactivate", wid])
            time.sleep(0.3)
            run(["xdotool", "mousemove", "--window", wid, "760", "25", "click", "1"])
            time.sleep(0.8)
            xt = XTest()
            for run_ix in range(1, args.runs + 1):
                run(["xdotool", "key", "--window", wid, "ctrl+a"])
                time.sleep(0.1)
                run(["xdotool", "type", "--window", wid, "--delay", "1", args.query[:-1]])
                time.sleep(args.settle_ms / 1000.0)
                rel_ms = (time.monotonic() - start) * 1000.0
                xt.key(args.query[-1])
                inputs.append((run_ix, rel_ms))
                # Let the final keyed frame reach wgpuSurfacePresent before the
                # next reset (and before process teardown on the last run).
                time.sleep(0.65)
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=4)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
    presents = parse_presents(args.trace_out)
    # Discard startup/window arrangement frames; interaction frames are the ones
    # after the first input minus a generous settle prefix.
    first_input = inputs[0][1] if inputs else 0.0
    interaction_presents = [p for p in presents if p[0] >= first_input - 1000.0]
    durations = [p[2] for p in interaction_presents]
    with open(args.out, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["run", "input_ms", "present_start_ms", "present_end_ms", "present_duration_ms", "input_to_present_start_ms", "input_to_present_end_ms"])
        matched = []
        for run_ix, input_ms in inputs:
            after = [p for p in presents if p[0] >= input_ms]
            if not after:
                writer.writerow([run_ix, round(input_ms, 3), "", "", "", "", ""])
                continue
            start_ms, end_ms, duration = after[0]
            row = [run_ix, round(input_ms, 3), round(start_ms, 3), round(end_ms, 3), round(duration, 3), round(start_ms - input_ms, 3), round(end_ms - input_ms, 3)]
            writer.writerow(row)
            matched.append((start_ms - input_ms, end_ms - input_ms, duration))
        writer.writerow([])
        writer.writerow(["summary", "present_duration_median", percentile(durations, 0.5), "present_duration_p95", percentile(durations, 0.95), "present_count", len(durations)])
        if matched:
            writer.writerow(["summary", "input_to_present_start_median", percentile([x[0] for x in matched], 0.5), "input_to_present_start_p95", percentile([x[0] for x in matched], 0.95), "matched", len(matched)])
            writer.writerow(["summary", "input_to_present_end_median", percentile([x[1] for x in matched], 0.5), "input_to_present_end_p95", percentile([x[1] for x in matched], 0.95), "matched", len(matched)])


if __name__ == "__main__":
    main()
