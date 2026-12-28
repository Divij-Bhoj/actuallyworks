"""Compares the picks with the ones in the commit $BEFORE. A changed pick becomes a feed entry, and with --release a GitHub Release.

    python scripts/news.py --test   checks itself"""
import json, os, subprocess, sys
from data import ROOT, SITE, all_results

NEWS = ROOT / "site" / "news.json"


def changes(old, new):
    out = []
    names = {t["id"]: t["name"] for r in (old, new) for t in r["tools"]}; was = {j["id"]: j["winner"] for j in old["jobs"]}
    for j in new["jobs"]:
        a, b = was.get(j["id"], j["winner"]), j["winner"]
        if a == b:
            continue
        if a and b:
            title = f"{names[b]} replaces {names[a]} for {new['title']}"
        elif b:
            title = f"{names[b]} is now the pick for {new['title']}"
        else:
            title = f"No clear winner any more for {new['title']}"
        why = j["because"][0].upper() + j["because"][1:]
        out.append({"date": new["date"], "need": new["need"], "job": j["id"], "title": title, "text": f"For {j['label']}: {why}. {SITE}/{new['need']}/", "log": new["run_url"]})
    return out


def before(need, ref):
    r = subprocess.run(["git", "show", f"{ref}:needs/{need}/results.json"], capture_output=True, text=True, cwd=ROOT)
    return json.loads(r.stdout) if r.returncode == 0 else None


def test():
    R = lambda w: {"need": "n", "title": "N", "date": "2026-01-01", "run_url": "u", "tools": [{"id": "a", "name": "A"}, {"id": "b", "name": "B"}], "jobs": [{"id": "j", "label": "it", "winner": w, "because": "it did"}]}
    assert changes(R("a"), R("a")) == [] and changes(R("a"), R("b"))[0]["title"] == "B replaces A for N"
    assert changes(R("a"), R(None))[0]["title"].startswith("No clear") and changes(R(None), R("b"))[0]["title"].startswith("B is now")
    print("news.py: ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        test(); sys.exit()
    found = [c for r in all_results() if (o := before(r["need"], os.environ["BEFORE"])) for c in changes(o, r)]
    kept = json.loads(NEWS.read_text(encoding="utf-8")) if NEWS.exists() else []
    seen = {(k["date"], k["need"], k["job"]) for k in kept}
    fresh = [c for c in found if (c["date"], c["need"], c["job"]) not in seen]
    if fresh:
        NEWS.write_text(json.dumps((fresh + kept)[:100], indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for c in found:
        print(c["title"])
        if "--release" in sys.argv:
            subprocess.run(["gh", "release", "create", f"pick-{c['date']}-{c['need']}-{c['job']}", "--title", c["title"], "--notes", f"{c['text']}\n\nRun log: {c['log']}"], check=False)
