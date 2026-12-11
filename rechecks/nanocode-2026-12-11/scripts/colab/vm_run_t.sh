#!/usr/bin/env bash
# Runs on the Colab machine as root, after vm_run.sh has finished. Phase E: the author's heavier workload (Workload T,
# 24 tool calls a turn, every output unique) for Nanocode and Pi at the same versions as the scoreboard, with the
# author's own runner, plus my own strace count of bytes written for the same workload at 10 and 50 turns.
set -uo pipefail
export PATH="$HOME/.cargo/bin:/opt/node/bin:$PATH" BOX_NAME=colab-cpu-highmem
export BENCH_SRC=/var/tmp/ndb/src
R=/content/recheck; B=$R/bench; OUT=$R/out-t
stage(){ echo "=== $(date -u +%H:%M:%S) $*"; }
mkdir -p "$OUT"
cd "$B"

stage "E: workload T, turns 1,10,50,100,250"
python3 workload-t/run_workload_t.py --out "$OUT" --work-root /var/tmp/ndb-wt --timeout 3000 --skip-matched-spawn \
  --arms nc-mem,nc-gatelog-sqlite-strict,nc-gatelog-sqlite-process,pi-mem,pi-sqlite-strict,pi-sqlite-process \
  > "$R/workload-t.log" 2>&1
echo "rc=$? lines=$(wc -l < "$OUT/results.jsonl")"
python3 workload-t/summarize_workload_t.py "$OUT/results.jsonl" > "$R/workload-t-summary.log" 2>&1
echo "summary rc=$?"

stage "E2: my own byte count on workload T"
python3 -I "$R/vm_bytes.py" "$B" "$OUT/bytes.jsonl" 10,50 T > "$R/bytes-t.log" 2>&1
echo "rc=$? lines=$(wc -l < "$OUT/bytes.jsonl")"

stage "pack"
tar -czf "$R/out-t.tar.gz" -C "$R" out-t workload-t.log workload-t-summary.log bytes-t.log 2>&1 | tail -2
ls -la "$R/out-t.tar.gz"
stage "DONE"
