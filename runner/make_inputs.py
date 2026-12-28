"""Makes the input files for the needs in $NEEDS. Committed ones are only rebuilt when $REBUILD is true or they are missing."""
import os, shutil, subprocess, sys
from common import NEEDS, ROOT, inputs_dir, load_check, load_need, need_ids

want = os.environ.get("NEEDS", "all"); want = need_ids() if want.strip() == "all" else want.split()


def apt(names):
    if names and os.environ.get("CI"):
        subprocess.run(["sudo", "apt-get", "update", "-qq"], check=True)
        subprocess.run(["sudo", "apt-get", "install", "-y", "-qq", "--no-install-recommends", *names], check=True, stdout=subprocess.DEVNULL)


for need in want:
    spec = load_need(need); d = inputs_dir(spec)
    if spec.get("big_download") and os.environ.get("QUICK"):   # its checker can test itself without the inputs
        continue
    if spec.get("inputs", "committed") == "committed" and d.exists() and os.environ.get("REBUILD") != "true":
        apt(spec.get("check_apt"))
        continue
    apt(spec.get("make_apt", []) + spec.get("check_apt", []))
    shutil.rmtree(d, ignore_errors=True)
    subprocess.run([sys.executable, str(NEEDS / need / "make_inputs.py")], check=True, cwd=ROOT)
    print(need, "inputs:", sum(p.is_file() for p in d.rglob("*")), "files")

# No tool runs until every checker has passed a perfect answer and failed a broken one on these exact inputs.
for need in want:
    load_check(need).self_test(); print(need, "checker ok")
