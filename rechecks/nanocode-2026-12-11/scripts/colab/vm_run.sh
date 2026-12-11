#!/usr/bin/env bash
# Runs on the Colab machine as root, after vm_setup.sh. Four phases, most useful first:
#   A  the benchmark's main workload (W) for the Nanocode, Allen and Pi drivers, 1 / 100 / 1,000 turns, 3 repeats,
#      with the author's own bench.sh;
#   C  my own strace count of bytes written (vm_bytes.py), independent of the author's tracer;
#   D  the author's kill-and-recover tests (Workload F) for Nanocode and Pi;
#   B  workload W again at 6,400 turns, 2 repeats.
# Not run here: the Postgres, Cloudflare and Vercel arms, Claude Code, Codex, fx and omp.
set -uo pipefail
export PATH="$HOME/.cargo/bin:/opt/node/bin:$PATH" BOX_NAME=colab-cpu-highmem
export BENCH_SRC=/var/tmp/ndb/src
R=/content/recheck; B=$R/bench; OUT=$R/out
ARMS=nc-mem,nc-gatelog-sqlite-strict,nc-gatelog-sqlite-process,allen-mem,allen-sqlite-tmpfs,allen-sqlite-strict,pi-mem,pi-sqlite-process,pi-sqlite-strict,pi-jsonl-process,pi-jsonl-strict
DRIVERS=nanocode-driver,allen-driver,pi-driver
stage(){ echo "=== $(date -u +%H:%M:%S) $*"; }

mkdir -p /var/tmp/ndb/pins "$OUT"
cp /var/tmp/ndb/out/pins-nanocode.json /var/tmp/ndb/pins/pins-nanocode-driver.json
cp /var/tmp/ndb/out/pins-allen-driver.json /var/tmp/ndb/pins/pins-allen-driver.json
cp /var/tmp/ndb/out/pins-pi-driver.json /var/tmp/ndb/pins/pins-pi-driver.json
cd "$B"

# The two post-run helpers are skipped: one drops Postgres databases (no Postgres here), the other runs Allen's own
# separate benchmark. bench.sh only runs them when they are executable.
chmod -x nanocode-driver/extra.sh allen-driver/extra.sh

# The author's write tracer needs bpftrace. Where this machine refuses it, run a copy of bench.sh whose only change is
# that the tracer is off; bytes written then come from phase C alone.
stage "tracer"
BENCH=./bench.sh
TRACER_OUT=$(timeout 20 sudo -n bpftrace -B none -f json lib/logbytes.bt 1 1 1 1 2>&1 | head -5 || true)
echo "tracer said: $(echo "$TRACER_OUT" | head -2 | cut -c1-200)"
if grep -q ready <<<"$TRACER_OUT"; then
  echo "tracer=author (bpftrace works)"
else
  sed 's/tracer = trace_start(wdir) if mode == "run" else None/tracer = None/' bench.sh > bench_notrace.sh
  chmod +x bench_notrace.sh
  echo "tracer=off (bpftrace refused); lines changed: $(diff bench.sh bench_notrace.sh | grep -c '^>')"
  BENCH=./bench_notrace.sh
fi

stage "A: workload W, turns 1,100,1000, 3 repeats"
$BENCH --no-setup --no-build --drivers $DRIVERS --arms $ARMS --turns 1,100,1000 --repeats 3 --timeout 3600 \
  --out "$OUT" > "$R/bench-a.log" 2>&1
echo "rc=$? lines=$(wc -l < "$OUT/results.jsonl")"
cp "$OUT/SCOREBOARD.md" "$OUT/SCOREBOARD-a.md" 2>/dev/null

stage "C: my own byte count"
python3 -I "$R/vm_bytes.py" "$B" "$OUT/bytes.jsonl" 100,1000 > "$R/bytes.log" 2>&1
echo "rc=$? lines=$(wc -l < "$OUT/bytes.jsonl")"

stage "D: kill-and-recover tests (Workload F), Nanocode and Pi 1.8.0"
(cd pi-driver && PI_VERSION=1.8.0 BENCH_OUT=$R/pins-f bash build.sh) > "$R/build-pi-1.8.0.log" 2>&1
echo "pi 1.8.0 build rc=$?"
python3 workload-f/run_workload_f.py --out "$OUT/workload-f" --work-root /var/tmp/ndb-wf \
  --arms nc-gatelog-sqlite-strict,nc-gatelog-sqlite-process,pi-sqlite-strict,pi-sqlite-process > "$R/workload-f.log" 2>&1
echo "rc=$?"
python3 workload-f/summarize_workload_f.py "$OUT/workload-f/results.jsonl" > "$R/workload-f-summary.log" 2>&1
echo "summary rc=$?"
(cd pi-driver && PI_VERSION=1.7.0 BENCH_OUT=$R/pins-f bash build.sh) >> "$R/build-pi-1.8.0.log" 2>&1
echo "pi back to 1.7.0 rc=$?"

stage "B: workload W, turns 6400, 2 repeats"
$BENCH --no-setup --no-build --drivers $DRIVERS --arms $ARMS --turns 6400 --repeats 2 --modes run,resume,fsync \
  --timeout 3600 --out "$OUT" > "$R/bench-b.log" 2>&1
echo "rc=$? lines=$(wc -l < "$OUT/results.jsonl")"

stage "pack"
tar -czf "$R/out.tar.gz" -C "$R" out bench-a.log bench-b.log bytes.log workload-f.log workload-f-summary.log \
  build-nanocode-driver.log build-allen-driver.log build-pi-driver.log build-pi-1.8.0.log 2>&1 | tail -2
ls -la "$R/out.tar.gz"
stage "DONE"
