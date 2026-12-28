"""Reads results.json files and says things about them. Every page, badge, image and the CLI go through here,
so a number can't be shown that a test didn't produce."""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "runner"))
import rank                                             # noqa: E402
from common import NEEDS, all_results, areas, load_need        # noqa: E402

REPO = "Divij-Bhoj/actuallyworks"
HOME = f"https://github.com/{REPO}"
SITE = "https://divij-bhoj.github.io/actuallyworks"
RAW = f"https://raw.githubusercontent.com/{REPO}/main"


def page(need):
    return f"{HOME}/tree/main/needs/{need}"


def stars(n):
    if n is None:
        return "–"
    return f"{n / 1000:.0f}k" if n >= 9950 else f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def tool(r, i):
    return next(t for t in r["tools"] if t["id"] == i)


def score(m, s):
    if s is None:
        return "–"
    return f"{s['value']:g}%" if m.get("unit") == "%" else f"{s['value']}/{s['of']}"


def seconds(t):
    return "–" if t["seconds"] is None else f"{t['seconds']:.2f}" if t["seconds"] < 1 else f"{t['seconds']:.1f}"


def ran(t):
    return bool(t["scores"])


def in_order(r):
    """Best first for the need's main job, then tools that don't do the whole job, then the ones that didn't run."""
    job = r["jobs"][0]
    def key(t):
        if not ran(t):
            return (3, [], 0)
        if t["id"] == job["winner"]:
            return (-1, [], 0)
        if not rank.eligible({**t, "tuned": False}, job):
            shares = [rank.share(s) for s in t["scores"].values() if s]
            return (1, [-sum(x is not None for x in t["scores"].values()), -sum(shares) / len(shares)], t["seconds"])
        k = rank.order_key(t, job)
        n = len(k) // 2
        return (0, [-x for x in k[:n]], t["seconds"])
    return sorted(r["tools"], key=key)


def brief(why):
    """The reason, cut to fit a table cell. The test page has it in full."""
    why = re.sub(r"[Nn]othing below ([\d.]+%) \(its weakest: ([^)]+)\)", r"At worst \1, on \2", why).replace("Full marks on every check", "Full marks").replace("full marks on every check", "Full marks")
    why = re.sub(r"The next best, (.+?), got ([\d.]+%)", r"Next best: \1, \2", why)
    worst = re.match(r"At worst ([\d.]+%)", why); known = worst[1] if worst else "100%"
    return cap(re.sub(rf", against {re.escape(known)}$| than its [\d.]+ s per file$", "", why))


def cap(s):
    return s[0].upper() + s[1:]


def falls_short(r, t):
    """What the test saw this tool get wrong, worst first. The 'tokens saved' kind of measure isn't a mistake."""
    if not ran(t):
        return [f"Didn't run: {t['status']}"]
    out = []
    for m in r["measures"]:
        s = t["scores"][m["id"]]
        if s and not m.get("amount") and s["value"] < s["of"]:
            out.append((s["value"] / s["of"], f"{m['label']}: {score(m, s)}" if m.get("unit") else f"{m['label']}: {s['value']} of {s['of']}"))
    return t["caveats"] + [x for _, x in sorted(out)]


def missing(r, t):
    return [m["label"] for m in r["measures"] if ran(t) and t["scores"][m["id"]] is None]


def drew(r, fmt=lambda t: t["name"]):
    """The tools that share first place in the main job: "A, B or C"."""
    xs = [fmt(tool(r, i)) for i in r["jobs"][0]["tied"]]
    return " or ".join([", ".join(xs[:-1]), xs[-1]] if len(xs) > 1 else xs)


def use(r, job=None):
    """The pick for a job in words, or an honest 'no clear winner'."""
    job = job or r["jobs"][0]
    if job["winner"]:
        return tool(r, job["winner"])["name"]
    return "No clear winner"


def headline(rs):
    m = [r["most_starred"] for r in rs if r["most_starred"]]
    n = {"won": sum(x["won"] for x in m), "tied": sum(x["tied"] for x in m), "slower": sum(x["slower"] for x in m), "of": len(rs)}
    n["text"] = f"The most-starred tool won {n['won']} of {n['of']} tests."
    more = []
    if n["tied"]:
        more.append(f"In {n['tied']} more it tied for first.")
    if n["slower"]:
        more.append(f"In {n['slower']} it matched the best scores but took at least ten times as long.")
    n["more"] = " ".join(more)
    return n


def broke(r):
    """Snippets for "what broke": need.yml says where to look, the words come from the raw output.
    If a newer version no longer does it, the text isn't found and the entry disappears."""
    out = []
    for b in load_need(r["need"]).get("broke", []):
        p = NEEDS / r["need"] / "outputs" / b["tool"] / b["file"]
        t = tool(r, b["tool"])
        if not (ran(t) and p.exists()):
            continue
        if "below" in b:   # pictures can't be quoted, so these show only while a score stays under a mark
            if all((s := t["scores"].get(m)) and s["value"] / s["of"] * 100 < x for m, x in b["below"].items()):
                out.append({"tool": t["name"], "id": t["id"], "file": b["file"], "say": b["say"], "text": ""})
            continue
        lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
        at = next((i for i, l in enumerate(lines) if re.search(b["find"], l)), None)
        if at is not None:
            cut = []
            for l in lines[max(0, at - b.get("before", 0)):at + b.get("lines", 4)]:
                if len(l) > 170:   # long lines are shortened around the words that matter
                    m = re.search(b["find"], l); a = max(0, m.start() - 60) if m else 0
                    l = ("..." if a else "") + l[a:a + 164] + ("..." if a + 164 < len(l) else "")
                if l.strip() or (cut and cut[-1].strip()):
                    cut.append(l)
            out.append({"tool": t["name"], "id": t["id"], "file": b["file"], "say": b["say"], "text": "\n".join(cut).rstrip()})
    return out


def public(r):
    """The published JSON for one need. Field names here are a promise: see DATA.md."""
    ts = []
    for t in in_order(r):
        ts.append({"id": t["id"], "name": t["name"], "repo": t["repo"], "version": t["version"], "stars": t["stars"], "install": t["install"], "tuned": t["tuned"],
                   "note": t["note"], "status": t["status"], "seconds": t["seconds"], "scores": t["scores"], "falls_short": falls_short(r, t), "does_not_offer": missing(r, t),
                   "tested": t["date"], "log": t["run_url"]})
    jobs = [{"id": j["id"], "job": j["label"], "winner": j["winner"], "tied": j["tied"], "because": j["because"]} for j in r["jobs"]]
    return {"need": r["need"], "title": r["title"], "sentence": r["sentence"], "tested": r["date"], "page": page(r["need"]), "jobs": jobs, "most_starred": r["most_starred"],
            "measures": [{k: m[k] for k in ("id", "label", "about")} for m in r["measures"]], "limits": r["limits"], "changes": r["changes"], "tools": ts,
            "not_tested": r["not_tested"]}


def index(rs):
    needs = []
    for r in rs:
        j = r["jobs"][0]; w = tool(r, j["winner"]) if j["winner"] else None
        needs.append({"need": r["need"], "title": r["title"], "short": r["short"], "search": load_need(r["need"])["search"], "area": load_need(r["need"])["area"], "tested": r["date"], "tools_run": sum(ran(t) and not t["tuned"] for t in r["tools"]),
                      "use": {"id": w["id"], "name": w["name"], "install": w["install"], "repo": w["repo"], "stars": w["stars"]} if w else None, "tied": j["tied"], "because": j["because"],
                      "most_starred": r["most_starred"], "page": page(r["need"])})
    return {"version": 1, "updated": max(r["date"] for r in rs), "headline": headline(rs), "areas": [{"id": a["id"], "title": a["title"], "wanted": len(a["wanted"])} for a in areas()], "needs": needs}


def dump(x):
    return json.dumps(x, ensure_ascii=False, indent=1) + "\n"
