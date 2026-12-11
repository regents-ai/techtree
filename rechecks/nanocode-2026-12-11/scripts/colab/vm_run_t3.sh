#!/usr/bin/env bash
# Runs on my second Colab machine as root, after vm_run_t2.sh. Both Pi versions stop on the heavier workload at turn
# 10 (its first 2.4 MB tool output), so this runs that workload for Nanocode and Pi 1.8.0 at 9 turns, the longest
# length both complete, to get one like-for-like figure on unique content, with my own strace byte count beside it.
set -uo pipefail
export PATH="$HOME/.cargo/bin:/opt/node/bin:$PATH" BOX_NAME=colab-cpu-highmem-2
export BENCH_SRC=/var/tmp/ndb/src
R=/content/recheck; B=$R/bench; OUT=$R/out-t3
stage(){ echo "=== $(date -u +%H:%M:%S) $*"; }
mkdir -p "$OUT"
cd "$B"

stage "E6: workload T, 9 turns, Nanocode and Pi 1.8.0"
python3 workload-t/run_workload_t.py --out "$OUT" --work-root /var/tmp/ndb-wt --timeout 3000 --skip-matched-spawn \
  --skip-crash --turns 9 \
  --arms nc-mem,nc-gatelog-sqlite-strict,nc-gatelog-sqlite-process,pi-mem,pi-sqlite-strict,pi-sqlite-process \
  > "$R/workload-t3.log" 2>&1
echo "rc=$? lines=$(wc -l < "$OUT/results.jsonl")"
# The author's runner counts saves only at 10 turns; count them at 9 with each driver's own fsync mode.
for pair in nanocode-driver:nc-gatelog-sqlite-strict pi-driver:pi-sqlite-strict; do
  d=${pair%%:*}; a=${pair##*:}; w=/var/tmp/ndb-wt/$a-fsync-n9
  mkdir -p "$w"
  BENCH_WORKLOAD=T "$d/run.sh" --arm "$a" --mode fsync --turns 9 --work "$w" --workload T 2>>"$R/workload-t3.log" \
    | grep '^{' | tail -1 >> "$OUT/fsync.jsonl"
done
echo "fsync lines=$(wc -l < "$OUT/fsync.jsonl")"

stage "E7: my own byte count, 9 turns"
python3 -I "$R/vm_bytes.py" "$B" "$OUT/bytes.jsonl" 9 T > "$R/bytes-t3.log" 2>&1
echo "rc=$? lines=$(wc -l < "$OUT/bytes.jsonl")"

stage "pack"
tar -czf "$R/out-t3.tar.gz" -C "$R" out-t3 workload-t3.log bytes-t3.log 2>&1 | tail -2
ls -la "$R/out-t3.tar.gz"
stage "DONE"
