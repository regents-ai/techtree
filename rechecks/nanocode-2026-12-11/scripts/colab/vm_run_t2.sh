#!/usr/bin/env bash
# Runs on my second Colab machine as root, after vm_run_t.sh. Pi 1.7.0 (the scoreboard's version) stops on the heavier
# workload at its first 2.4 MB tool output, so this repeats the Pi half of phase E at Pi 1.8.0, the version the
# author's own heavier-workload results and the public head use. Nanocode stays as built.
set -uo pipefail
export PATH="$HOME/.cargo/bin:/opt/node/bin:$PATH" BOX_NAME=colab-cpu-highmem-2
export BENCH_SRC=/var/tmp/ndb/src
R=/content/recheck; B=$R/bench; OUT=$R/out-t2
stage(){ echo "=== $(date -u +%H:%M:%S) $*"; }
mkdir -p "$OUT" "$R/pins-t2"
cd "$B"

stage "E3: build Pi 1.8.0"
(cd pi-driver && PI_VERSION=1.8.0 BENCH_OUT=$R/pins-t2 bash build.sh) > "$R/build-pi-1.8.0.log" 2>&1
echo "rc=$?"; cat "$R/pins-t2/pins-pi-driver.json" | tr -d '\n' | cut -c1-200; echo

stage "E4: workload T, Pi 1.8.0, turns 1,10,50,100,250"
python3 workload-t/run_workload_t.py --out "$OUT" --work-root /var/tmp/ndb-wt --timeout 3000 --skip-matched-spawn \
  --arms pi-mem,pi-sqlite-strict,pi-sqlite-process > "$R/workload-t2.log" 2>&1
echo "rc=$? lines=$(wc -l < "$OUT/results.jsonl")"

stage "E5: my own byte count on workload T"
python3 -I "$R/vm_bytes.py" "$B" "$OUT/bytes.jsonl" 10,50 T > "$R/bytes-t2.log" 2>&1
echo "rc=$? lines=$(wc -l < "$OUT/bytes.jsonl")"

stage "pack"
cp "$R/pins-t2/pins-pi-driver.json" "$OUT/pins-pi-driver-1.8.0.json"
tar -czf "$R/out-t2.tar.gz" -C "$R" out-t2 workload-t2.log bytes-t2.log build-pi-1.8.0.log 2>&1 | tail -2
ls -la "$R/out-t2.tar.gz"
stage "DONE"
