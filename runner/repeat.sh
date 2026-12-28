#!/bin/bash
# Runs inside the runner container. See run.py.
set -e
need=$1; shift
git config --global --add safe.directory "*"
trap 'chown -R "$OWNER" "needs/$need" work 2>/dev/null' EXIT
packages=$(python -c "import sys; sys.path.insert(0, 'runner'); from common import *; s = load_need('$need'); print(*(s.get('make_apt', []) if s.get('inputs') == 'generated' else []), *s.get('check_apt', []))")
[ -z "$packages" ] || { apt-get update -qq; apt-get install -y -qq --no-install-recommends $packages >/dev/null; }
NEEDS=$need python runner/make_inputs.py
tools=${*:-$(python -c "import sys; sys.path.insert(0, 'runner'); from common import *; print(*(t['id'] for t in load_need('$need')['tools']))")}
mkdir -p work; rm -rf "work/out/$need"
for t in $tools; do echo; echo "== $t"; python runner/run_tool.py "$need" "$t" > "work/$t.log" || { tail -20 "work/$t.log"; exit 1; }; tail -3 "work/$t.log"; done
AW_FLAGS=--partial python runner/score.py "$need"
