# Runs on the Colab machine (sent on stdin by `colab exec`). Reports what the machine can do for the durability bench.
import os
import subprocess


def sh(c):
    p = subprocess.run(c, shell=True, capture_output=True, text=True, timeout=90)
    return (p.stdout + p.stderr).strip()


def drop_caches():
    try:
        os.sync()
        with open("/proc/sys/vm/drop_caches", "w") as f:
            f.write("3\n")
        return "drop-ok"
    except OSError as e:
        return "drop-refused: %s" % e


for label, c in [
    ("os", "grep PRETTY_NAME /etc/os-release; uname -r"),
    ("cpu", "lscpu | grep -E 'Model name|^CPU\\(s\\)|Thread|Hypervisor'; free -g | sed -n 2p"),
    ("user", "id -un; sudo -n true && echo sudo-ok"),
    ("disk", "df -hT / /tmp /var/tmp /dev/shm | cat; lsblk -d -o NAME,SIZE,ROTA,MODEL 2>&1 | head -5"),
    ("tools", "for t in strace bpftrace cargo rustc node psql git curl gcc clang cmake; do printf '%s=' $t; command -v $t || echo MISSING; done"),
    ("caps", "grep Cap /proc/self/status; cat /proc/sys/kernel/yama/ptrace_scope 2>&1; cat /proc/sys/kernel/unprivileged_bpf_disabled 2>&1"),
    ("kernel", "cat /proc/version"),
]:
    print("##", label)
    print(sh(c))
print("## drop_caches")
print(sh("ls -l /proc/sys/vm/drop_caches"), drop_caches())
