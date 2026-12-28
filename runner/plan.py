"""Decides which tools have to run: all of them, the named ones, or only those whose version, command or inputs changed."""
import json, os
from common import inputs_hash, load_need, load_results, need_ids, tool_hash

want = os.environ.get("NEEDS", "all"); want = need_ids() if want.strip() == "all" else want.split()
pick = os.environ.get("TOOLS", "changed").split()
rows = []
for need in want:
    spec = load_need(need); prev = {t["id"]: t for t in (load_results(need) or {"tools": []})["tools"]}; ih = inputs_hash(spec)
    for t in spec["tools"]:
        p = prev.get(t["id"])
        changed = not p or p["inputs_hash"] != ih or p["tool_hash"] != tool_hash(spec, t)
        if pick == ["all"] or t["id"] in pick or ("changed" in pick and changed):
            rows.append({"need": need, "tool": t["id"]})
print("matrix=" + json.dumps(rows)); print("needs=" + " ".join(want)); print("any=" + str(bool(rows)).lower())
