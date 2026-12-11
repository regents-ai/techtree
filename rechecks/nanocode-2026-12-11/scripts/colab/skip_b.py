# Sent on stdin by `colab exec` to my first machine while the benchmark script is not running (phases C and D).
# Replaces the tracer-off copy of bench.sh, which I made, with a stub, so the 6,400-turn pass is skipped there; that
# pass runs on my second machine instead.
import subprocess

p = "/content/recheck/bench/bench_notrace.sh"
busy = subprocess.run("pgrep -f '[b]ench_notrace.sh' | wc -l", shell=True, capture_output=True, text=True).stdout.strip()
if busy != "0":
    print("bench script still running; not touched")
else:
    open(p, "w").write("#!/usr/bin/env bash\necho 'skipped here: the 6,400-turn pass runs on the second machine'\nexit 0\n")
    print("stub written:", open(p).read().splitlines()[1])
