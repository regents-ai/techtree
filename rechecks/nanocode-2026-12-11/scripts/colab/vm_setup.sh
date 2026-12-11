#!/usr/bin/env bash
# Runs on the Colab machine as root. Installs what the benchmark author's setup.sh installs, minus Postgres, Bun and the
# step that formats a spare disk; fetches the benchmark at the public commit I reviewed; builds the Nanocode, Allen and
# Pi drivers at the versions the published scoreboard names. Each stage is logged with a UTC time and its exit code.
set -uo pipefail
export DEBIAN_FRONTEND=noninteractive
# The public head (92bc5dd, 10 Dec) does not compile the Nanocode driver: its commit 1f3ed5e removed `too_long` from
# nanocode-driver/src/main.rs while workload_f.rs still imports it. 1965720 is the last public commit before that one;
# between the two only nanocode-driver/src/main.rs and the Pi version pin differ in the files this run uses.
BENCH_COMMIT=196572055bed005751447fcd5440f45858dc6357
export NC_SHA=8e5adef2cafedfd017dac3ebbb9945f55580f0a4
export ALLEN_SHA=8d9ac00d70864c68a8bc191ddd51cb43073e338c
export PI_VERSION=1.7.0
NODE_VERSION=v24.23.0
R=/content/recheck
stage(){ echo "=== $(date -u +%H:%M:%S) $*"; }

stage "apt"
apt-get update -qq
apt-get install -y -qq build-essential clang lld cmake pkg-config git curl jq python3 strace bpftrace sqlite3 \
  util-linux time unzip rsync libssl-dev xz-utils sudo >/dev/null
echo "rc=$?"

stage "node $NODE_VERSION"
curl -fsSL "https://nodejs.org/dist/$NODE_VERSION/node-$NODE_VERSION-linux-x64.tar.xz" -o /tmp/node.tar.xz \
  && rm -rf /opt/node && mkdir -p /opt/node && tar -xJf /tmp/node.tar.xz -C /opt/node --strip-components 1
echo "rc=$?"
for b in node npm npx; do ln -sf /opt/node/bin/$b /usr/local/bin/$b; done

stage "rust"
[ -x "$HOME/.cargo/bin/rustup" ] || curl -fsSL https://sh.rustup.rs | sh -s -- -y -q --default-toolchain stable --profile minimal
echo "rc=$?"
export PATH="$HOME/.cargo/bin:/opt/node/bin:$PATH"

stage "clone benchmark"
mkdir -p /var/tmp/ndb/out "$R"
[ -d "$R/bench/.git" ] || git clone -q https://github.com/nanocodexyz/nanocode-durability-bench "$R/bench"
git -C "$R/bench" checkout -q -f "$BENCH_COMMIT"
echo "rc=$? head=$(git -C "$R/bench" rev-parse HEAD)"

export BENCH_SRC=/var/tmp/ndb/src BENCH_OUT=/var/tmp/ndb/out
cd "$R/bench"
for d in nanocode-driver allen-driver pi-driver; do
  stage "build $d"
  t0=$(date +%s)
  bash "$d/build.sh" > "$R/build-$d.log" 2>&1
  echo "rc=$? seconds=$(( $(date +%s) - t0 ))"
  tail -3 "$R/build-$d.log"
done

stage "versions built"
cat /var/tmp/ndb/out/pins-*.json 2>&1
echo
node --version; rustc --version; strace -V | head -1; bpftrace --version 2>&1 | head -1

stage "tracer check"
timeout 20 bpftrace -e 'BEGIN { printf("bpftrace-ok\n"); exit(); }' 2>&1 | tail -3
echo "rc=$?"
strace -f -c -e trace=fsync,fdatasync -o /tmp/strace-check.txt python3 -c "import os; f=open('/tmp/x','w'); f.write('x'); f.flush(); os.fsync(f.fileno())" 2>&1 | tail -2
echo "strace rc=$?"; tail -4 /tmp/strace-check.txt

stage "DONE"
