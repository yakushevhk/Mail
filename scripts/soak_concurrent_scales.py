#!/usr/bin/env python3
"""Run concurrent passive BloodMail fixture-scale soaks and sample RSS/threads/CPU ticks."""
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


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("--minutes", type=int, default=30)
    parser.add_argument("--scales", default="50000,100000")
    parser.add_argument("--out", default="/tmp/bloodmail-concurrent-soak.csv")
    parser.add_argument("--log-dir", default="/tmp/bloodmail-concurrent-soak-logs")
    args = parser.parse_args()

    scales = [int(x) for x in args.scales.split(",") if x]
    log_dir = Path(args.log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)
    procs = {}
    logs = {}
    start = time.time()
    try:
        for scale in scales:
            out_log = open(log_dir / f"app-{scale}.out", "wb")
            err_log = open(log_dir / f"app-{scale}.err", "wb")
            env = os.environ.copy()
            env["BLOODMAIL_CONFIG"] = f"/tmp/bloodmail-soak-{scale}.prefs"
            env["BLOODMAIL_STATE"] = f"/tmp/bloodmail-soak-{scale}.state"
            env["BLOODMAIL_FIXTURE"] = str(scale)
            for suffix in ("", ".bak"):
                for prefix in (env["BLOODMAIL_CONFIG"], env["BLOODMAIL_STATE"]):
                    try:
                        os.unlink(prefix + suffix)
                    except FileNotFoundError:
                        pass
            procs[scale] = subprocess.Popen([args.binary], stdout=out_log, stderr=err_log, env=env)
            logs[scale] = (out_log, err_log)

        samples = args.minutes * 2
        with open(args.out, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["scale", "sample", "elapsed_seconds", "pid", "rss_kb", "threads", "cpu_ticks"])
            for sample in range(samples + 1):
                for scale, proc in procs.items():
                    rss, threads, cpu_ticks = read_proc(proc.pid)
                    writer.writerow([scale, sample, int(time.time() - start), proc.pid, rss, threads, cpu_ticks])
                f.flush()
                if sample < samples:
                    time.sleep(30)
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
