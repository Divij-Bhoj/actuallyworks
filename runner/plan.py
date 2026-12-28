"""Decides which tools have to run: all of them, the named ones, or only those whose version, command or inputs changed.
GitHub allows 256 jobs in one run. When more are due, whole tests wait for the next run and keep their old results until then."""
import json, os, sys
from common import inputs_hash, load_need, load_results, need_ids, tool_hash

LIMIT = 250
want = os.environ.get("NEEDS", "all"); want = need_ids() if want.strip() == "all" else want.split()
pick = os.environ.get("TOOLS", "changed").split()
rows, now, later = [], [], []
for need in want:
    spec = load_need(need); prev = {t["id"]: t for t in (load_results(need) or {"tools": []})["tools"]}; ih = inputs_hash(spec); due = []
    for t in spec["tools"]:
        p = prev.get(t["id"])
        changed = not p or p["inputs_hash"] != ih or p["tool_hash"] != tool_hash(spec, t)
        if pick == ["all"] or t["id"] in pick or ("changed" in pick and changed):
            due.append({"need": need, "tool": t["id"]})
    if len(rows) + len(due) > LIMIT:
        later.append(need); continue
    rows += due; now.append(need)
if later:
    print(f"More than {LIMIT} jobs. Left for another run: {' '.join(later)}", file=sys.stderr)
    if pick == ["all"]:
        sys.exit("Name the tests to run, a few at a time.")
print("matrix=" + json.dumps(rows)); print("needs=" + " ".join(now)); print("any=" + str(bool(rows)).lower())
