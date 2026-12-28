"""Scores raw outputs and writes needs/<need>/results.json. CI runs this; nobody types a score.

    python runner/score.py <need> [<need> ...]

A tool with fresh output in work/out is scored from it. A tool without keeps its last result, as long as
the inputs and the way it runs haven't changed. If only check.py changed, everyone is re-scored from the
committed outputs, or has to be run again."""
import datetime, json, os, pathlib, shutil, sys, urllib.request
import rank
from common import NEEDS, WORK, check_hash, inputs_dir, inputs_hash, load_check, load_need, load_results, tool_hash

LIMIT = 200_000
HOLD = "--hold" in os.environ.get("AW_FLAGS", "")
held = []


def stars(repo, before=None):
    """The count today, or the last known one when GitHub won't answer."""
    if not repo:
        return None
    r = urllib.request.Request(f"https://api.github.com/repos/{repo}", headers={"Accept": "application/vnd.github+json", "User-Agent": "actuallyworks"})
    if os.environ.get("GITHUB_TOKEN"):
        r.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    try:
        with urllib.request.urlopen(r, timeout=30) as f:
            return json.load(f)["stargazers_count"]
    except OSError:
        return before


def publish(spec, check, src, dst):
    """Copies small raw outputs into the repo. Anything bigger stays attached to the CI run."""
    shutil.rmtree(dst, ignore_errors=True); dst.mkdir(parents=True)
    if hasattr(check, "publish"):
        check.publish(src, inputs_dir(spec))
    left = []
    for p in sorted(src.rglob("*")):
        if p.is_file():
            if p.stat().st_size > LIMIT:
                left.append(p.name)
            else:
                q = dst / p.relative_to(src); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy(p, q)
    return left


def score_need(need, run_url, today):
    spec, check = load_need(need), load_check(need)
    check.self_test()
    ih, ch = inputs_hash(spec), check_hash(need)
    old = load_results(need) or {"tools": []}
    prev = {t["id"]: t for t in old["tools"]}
    labels = {m["id"]: m["label"] for m in spec["measures"]}
    tools, todo = [], []
    for t in spec["tools"]:
        th = tool_hash(spec, t); fresh = WORK / "out" / need / t["id"]; kept = NEEDS / need / "outputs" / t["id"]; p = prev.get(t["id"])
        row = {"id": t["id"], "name": t.get("name", t["id"]), "repo": t.get("repo"), "version": str(t["version"]), "stars": stars(t.get("repo"), (prev.get(t["id"]) or {}).get("stars")),
               "about": t.get("about", ""), "install": t.get("install_hint") or hint(t), "command": t.get("run") or t.get("py") or t.get("js"),
               "tuned": bool(t.get("tuned")), "note": t.get("note", ""), "caveats": t.get("caveats", [])}
        same = p and p["inputs_hash"] == ih and p["tool_hash"] == th
        if (fresh / "_run.json").exists():
            src = fresh
        elif same and p["check_hash"] == ch:
            tools.append({**p, **row}); continue
        elif same and not p["too_big"] and (kept / "_run.json").exists():
            src = kept
        else:
            todo.append(t["id"]); continue
        run = json.loads((src / "_run.json").read_text())
        if HOLD and src is fresh and run["status"] != "ok" and p and p["status"] == "ok" and p["version"] != str(t["version"]):
            # A new version that doesn't run may be our fault, so the last good result stays until someone has looked.
            held.append({"need": need, "tool": t["id"], "old": p["version"], "new": str(t["version"]), "status": run["status"], "run_url": run_url})
            tools.append(p); continue
        if run["inputs_hash"] != ih or run["tool_hash"] != th:
            todo.append(t["id"]); continue
        ran = run.get("cases") and any(c["exit"] == 0 for c in run["cases"].values())
        row.update(status=run["status"], scores=None, seconds=None, date=today, run_url=run_url, inputs_hash=ih, tool_hash=th, check_hash=ch, too_big=[], details={})
        if src is kept:
            row.update(date=p["date"], run_url=p["run_url"])
        if ran:
            raw = check.score(src, inputs_dir(spec))
            row["details"] = raw.pop("details", {})
            skips = t.get("skips", [])
            row["scores"] = {m["id"]: None if m["id"] in skips else {"value": raw[m["id"]][0], "of": raw[m["id"]][1]} for m in spec["measures"]}
            good = [c["seconds"] for c in run["cases"].values() if c["exit"] == 0]
            row["seconds"] = round(sum(good) / len(good), 2)
        if src is fresh:
            row["too_big"] = publish(spec, check, fresh, kept)
        tools.append(row)
    jobs = spec["jobs"]
    verdicts = [rank.judge(j, tools, labels) for j in jobs]
    res = {"need": need, "title": spec["title"], "short": spec["short"], "sentence": spec["sentence"], "order": spec["order"], "date": today, "run_url": run_url,
           "inputs": spec["inputs_about"], "limits": spec["limits"], "changes": spec.get("changes", []), "measures": spec["measures"],
           "jobs": [{**j, **v} for j, v in zip(jobs, verdicts)], "most_starred": rank.most_starred(tools, jobs, verdicts, labels),
           "tools": tools, "not_tested": [{**n, "stars": stars(n.get("repo"))} for n in spec.get("not_tested", [])]}
    if old.get("tools") and not todo and {k: v for k, v in res.items() if k not in ("date", "run_url")} == {k: v for k, v in old.items() if k not in ("date", "run_url")}:
        res["date"], res["run_url"] = old["date"], old["run_url"]
    (NEEDS / need / "results.json").write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\n{need}")
    for t in tools:
        print(f"  {t['id']:24}{t['status'][:28]:30}", *(f"{k}={'-' if s is None else str(s['value']) + '/' + str(s['of'])}" for k, s in (t["scores"] or {}).items()), f"{t['seconds']}s", t["too_big"] or "")
    for v in verdicts:
        print(f"  * {v['label']}: {v['winner'] or 'no clear winner ' + str(v['tied'])} | {v['because']}")
    print("  most-starred:", res["most_starred"])
    if todo:
        print("  STILL TO RUN:", ", ".join(todo))
    return todo


def hint(t):
    kind, _, pkg = t["from"].partition(":")
    return {"pypi": f'pip install "{pkg}"' if "[" in pkg else f"pip install {pkg}", "npm": f"npm install {pkg}", "crates": f"cargo install {pkg}", "apt": f"apt install {pkg}"}.get(
        kind, f"https://github.com/{t.get('repo')}/releases")


if __name__ == "__main__":
    rank.self_test()
    url = f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}" if os.environ.get("GITHUB_RUN_ID") else ""
    missing = {n: score_need(n, url, datetime.date.today().isoformat()) for n in sys.argv[1:]}
    if held:
        (NEEDS / "held.json").write_text(json.dumps(held, indent=1) + "\n")
    sys.exit(0 if not any(missing.values()) or "--partial" in os.environ.get("AW_FLAGS", "") else 3)
