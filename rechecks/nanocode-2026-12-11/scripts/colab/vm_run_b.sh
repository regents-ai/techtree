#!/usr/bin/env bash
# Runs on my second Colab machine as root, after vm_setup.sh. Phase B: the benchmark's main workload (W) at 6,400
# turns for the same eleven arms, one repeat, run and restart only (the save-count pass under strace is left out at
# this length; save counts are measured at 1, 100 and 1,000 turns on the first machine).
set -uo pipefail
export PATH="$HOME/.cargo/bin:/opt/node/bin:$PATH" BOX_NAME=colab-cpu-highmem-2
export BENCH_SRC=/var/tmp/ndb/src
R=/content/recheck; B=$R/bench; OUT=$R/out-b
ARMS=nc-mem,nc-gatelog-sqlite-strict,nc-gatelog-sqlite-process,allen-mem,allen-sqlite-tmpfs,allen-sqlite-strict,pi-mem,pi-sqlite-process,pi-sqlite-strict,pi-jsonl-process,pi-jsonl-strict
DRIVERS=nanocode-driver,allen-driver,pi-driver
stage(){ echo "=== $(date -u +%H:%M:%S) $*"; }

mkdir -p /var/tmp/ndb/pins "$OUT"
cp /var/tmp/ndb/out/pins-nanocode.json /var/tmp/ndb/pins/pins-nanocode-driver.json
cp /var/tmp/ndb/out/pins-allen-driver.json /var/tmp/ndb/pins/pins-allen-driver.json
cp /var/tmp/ndb/out/pins-pi-driver.json /var/tmp/ndb/pins/pins-pi-driver.json
cd "$B"
chmod -x nanocode-driver/extra.sh allen-driver/extra.sh
# Same one-line change as on the first machine: the author's write tracer cannot attach on Colab.
sed 's/tracer = trace_start(wdir) if mode == "run" else None/tracer = None/' bench.sh > bench_notrace.sh
chmod +x bench_notrace.sh
echo "lines changed: $(diff bench.sh bench_notrace.sh | grep -c '^>')"

stage "B: workload W, turns 6400, 1 repeat"
./bench_notrace.sh --no-setup --no-build --drivers $DRIVERS --arms $ARMS --turns 6400 --repeats 1 --modes run,resume \
  --timeout 3600 --out "$OUT" > "$R/bench-b.log" 2>&1
echo "rc=$? lines=$(wc -l < "$OUT/results.jsonl")"

stage "pack"
tar -czf "$R/out-b.tar.gz" -C "$R" out-b bench-b.log build-nanocode-driver.log build-allen-driver.log \
  build-pi-driver.log 2>&1 | tail -2
ls -la "$R/out-b.tar.gz"
stage "DONE"
