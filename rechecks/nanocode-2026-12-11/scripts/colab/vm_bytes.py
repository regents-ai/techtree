#!/usr/bin/env python3
"""My own count of the bytes each harness asks the system to write into its work folder.

Independent of the benchmark author's tracer: each driver's run.sh is run once under strace, and the byte counts the
kernel returned for write, pwrite64, writev, pwritev and pwritev2 calls are summed for files under the work folder.
Writes through memory-mapped files are not seen (the author's tracer leaves those out as well). One JSON line per arm
and turn count.

usage: vm_bytes.py BENCH_DIR OUT_JSONL TURNS[,TURNS...] [WORKLOAD]

WORKLOAD is passed to each driver as --workload; given "T" (the heavier workload) only the Nanocode and Pi SQLite
arms run, the ones that workload supports here.
"""
import collections
import json
import os
import re
import shutil
import subprocess
import sys

ARMS = [
    ("nanocode-driver", "nc-gatelog-sqlite-strict"),
    ("nanocode-driver", "nc-gatelog-sqlite-process"),
    ("allen-driver", "allen-sqlite-strict"),
    ("pi-driver", "pi-sqlite-strict"),
    ("pi-driver", "pi-sqlite-process"),
    ("pi-driver", "pi-jsonl-strict"),
    ("pi-driver", "pi-jsonl-process"),
]
CALLS = ("write", "pwrite64", "writev", "pwritev", "pwritev2")
WORK_ROOT = "/var/tmp/ndb/bytes"
START = re.compile(r"^(\d+)\s+(%s)\((\d+)<([^>]*)>" % "|".join(CALLS))
DONE = re.compile(r"\)\s+=\s+(-?\d+)")
RESUMED = re.compile(r"^(\d+)\s+<\.\.\. (%s) resumed>.*\)\s+=\s+(-?\d+)" % "|".join(CALLS))


def count(trace_path, work):
    """Bytes and calls per file under `work`, from one strace -f -y output file."""
    by_file = collections.Counter()
    calls = 0
    pending = {}
    for line in open(trace_path, errors="replace"):
        m = START.match(line)
        if m:
            pid, path = m.group(1), m.group(4)
            if "<unfinished" in line:
                pending[pid] = path
                continue
            d = DONE.search(line, m.end())
            if d and int(d.group(1)) > 0 and path.startswith(work + "/"):
                by_file[os.path.relpath(path, work)] += int(d.group(1))
                calls += 1
            continue
        r = RESUMED.match(line)
        if r:
            path = pending.pop(r.group(1), None)
            if path and int(r.group(3)) > 0 and path.startswith(work + "/"):
                by_file[os.path.relpath(path, work)] += int(r.group(3))
                calls += 1
    return by_file, calls


def main():
    bench, out_path, turns_arg = sys.argv[1], sys.argv[2], sys.argv[3]
    workload = sys.argv[4] if len(sys.argv) > 4 else None
    arms = [a for a in ARMS if a[1].startswith(("nc-", "pi-sqlite"))] if workload else ARMS
    env = dict(os.environ, BENCH_WORKLOAD=workload) if workload else None
    with open(out_path, "a") as out:
        for turns in [int(t) for t in turns_arg.split(",")]:
            for driver, arm in arms:
                work = os.path.realpath(os.path.join(WORK_ROOT, "%s-%d" % (arm, turns)))
                shutil.rmtree(work, ignore_errors=True)
                os.makedirs(work)
                trace = os.path.join(WORK_ROOT, "%s-%d.strace" % (arm, turns))
                cmd = ["strace", "-f", "-y", "-s", "0", "-e", "trace=" + ",".join(CALLS), "-o", trace,
                       os.path.join(bench, driver, "run.sh"), "--arm", arm, "--mode", "run", "--turns", str(turns),
                       "--work", work] + (["--workload", workload] if workload else [])
                p = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.join(bench, driver), env=env)
                lines = [l for l in p.stdout.splitlines() if l.strip().startswith("{")]
                rec = {"arm": arm, "turns": turns, "workload": workload or "W", "exit": p.returncode}
                if p.returncode == 0 and lines:
                    own = json.loads(lines[-1])
                    by_file, calls = count(trace, work)
                    total = sum(by_file.values())
                    rec.update(
                        strace_bytes=total, strace_bytes_per_turn=round(total / turns, 1), strace_write_calls=calls,
                        strace_top_files=dict(by_file.most_common(6)),
                        driver_reported={k: own.get(k) for k in (
                            "write_bytes", "wchar", "rows_written", "disk_bytes_after_close", "compactions",
                            "fsyncs", "version", "raw_payload_bytes")},
                    )
                else:
                    rec["stderr_tail"] = p.stderr[-400:]
                out.write(json.dumps(rec) + "\n")
                out.flush()
                print(json.dumps(rec)[:400], flush=True)
                os.remove(trace)
                shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
