#!/usr/bin/env python3
"""Repeats a test on your computer. Needs Docker and Python 3, nothing else.

    python3 run.py html-to-markdown              every tool in that test
    python3 run.py html-to-markdown pandoc       only the tools you name
    python3 run.py                               lists the tests

Your scores replace the ones in needs/<test>/results.json, so `git diff` shows any difference."""
import os, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent
tests = sorted(p.parent.name for p in ROOT.glob("needs/*/need.yml"))
args = sys.argv[1:]
if not args or args[0] not in tests:
    sys.exit(__doc__ + "\n\nTests:\n  " + "\n  ".join(tests))
if subprocess.run(["docker", "info"], capture_output=True).returncode:
    sys.exit("Docker isn't running. Start it and try again.")
image = "actuallyworks-runner"
subprocess.run(["docker", "build", "-q", "-t", image, str(ROOT / "runner")], check=True, stdout=subprocess.DEVNULL)
# The runner sits in a container of its own and starts one more per tool, so the folder has to have the same path inside and out.
sys.exit(subprocess.run(["docker", "run", "--rm", "-v", f"{ROOT}:{ROOT}", "-w", str(ROOT), "-v", "/var/run/docker.sock:/var/run/docker.sock",
                         "-e", "GITHUB_TOKEN", "-e", f"OWNER={os.getuid()}:{os.getgid()}", image, "bash", "runner/repeat.sh", *args]).returncode)
