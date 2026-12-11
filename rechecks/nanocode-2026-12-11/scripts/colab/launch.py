# Sent on stdin by `colab exec`. Starts an uploaded script detached on the Colab machine, logging to a file, and returns.
import os
import subprocess

SCRIPT = "/content/vm_job.sh"
LOG = "/content/vm_job.log"
os.makedirs("/content/recheck", exist_ok=True)
log = open(LOG, "ab")
p = subprocess.Popen(["bash", SCRIPT], stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                     start_new_session=True)
print("started pid", p.pid, "log", LOG)
