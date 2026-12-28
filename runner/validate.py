"""Checks need.yml, wanted.yml and the files beside them, and says what to fix in plain words.

    python runner/validate.py             every test
    python runner/validate.py <test>      one test"""
import re, sys
from common import NEEDS, areas, load_need, need_ids

FIELDS = {"title": "a short name, such as PDF to Markdown", "short": "the job, to follow 'If you need to…'", "sentence": "what the job is, in one sentence", "area": "an id from wanted.yml",
          "search": "words people would type", "inputs_about": "what the files are", "limits": "what this test can't tell you", "cases": 'which files to run, such as ["*.pdf"]',
          "output": "the ending of the answer files, such as md", "measures": "what is scored", "jobs": "what a pick is made for", "tools": "the tools"}
SOURCES = ("pypi", "npm", "crates", "apt", "github", "maven", "source")
PIPED = re.compile(r"(curl|wget)[^\n]*\|\s*(sudo\s+)?(ba|z|da)?sh\b")
BIG = 200_000


def check(need):
    d = NEEDS / need; out = []; say = out.append
    try:
        s = load_need(need)
    except Exception as e:
        return [f"need.yml can't be read: {e}"]
    missing = [f"`{k}` is missing: {why}" for k, why in FIELDS.items() if not s.get(k)]
    if missing:
        return missing
    known = [a["id"] for a in areas()]
    if s["area"] not in known:
        say(f"area `{s['area']}` isn't in wanted.yml. Use one of: {', '.join(known)}")
    for f in ("make_inputs.py", "check.py"):
        if not (d / f).is_file():
            say(f"{f} is missing. Copy it from template/ and change it")
    ms = {m.get("id") for m in s["measures"]}
    for m in s["measures"]:
        if not all(m.get(k) for k in ("id", "label", "about")):
            say(f"measure {m.get('id')}: needs an id, a label and an about")
    for j in s["jobs"]:
        used = [*(j.get("weakest") or []), *([j["most"]] if j.get("most") else []), *(j.get("require") or {})]
        if not (j.get("id") and j.get("label")) or not (used or j.get("fastest")):
            say(f"job {j.get('id')}: needs an id, a label, and one of weakest, most or fastest")
        for m in used:
            if m not in ms:
                say(f"job {j.get('id')}: `{m}` isn't one of the measures")
    projects = {t.get("repo") or t["id"] for t in s["tools"] if not t.get("tuned")}
    if len(projects) < 5:
        say(f"only {len(projects)} projects are compared. A test needs at least five")
    for t in s["tools"]:
        n = f"tool {t['id']}"; kind = str(t.get("from", "")).split(":")[0]
        if kind not in SOURCES:
            say(f"{n}: `from` has to start with one of {', '.join(SOURCES)}, such as pypi:{t['id']}")
        if not re.search(r"\d", str(t.get("version", ""))):
            say(f"{n}: `version` has to be an exact number, so the run can be repeated")
        if sum(k in t for k in ("run", "py", "js")) != 1:
            say(f"{n}: needs one of run, py or js")
        if t.get("tuned") and not t.get("note"):
            say(f"{n}: a tuned run needs a `note` that says what's different")
        if "network" in t:
            say(f"{n}: tools run with the network off. Fetch what it needs with `warm` or `setup`")
        if PIPED.search("\n".join((t.get("setup", ""), t.get("run", "")))):
            say(f"{n}: pipes a download into a shell. Install it from a package registry or the project's releases")
    for p in (d / "inputs").rglob("*"):
        if p.is_file() and p.stat().st_size > BIG:
            say(f"inputs/{p.relative_to(d / 'inputs')} is {p.stat().st_size // 1000} KB. Keep files under 200 KB, or set `inputs: generated`")
    for who in s.get("by") or []:
        if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", str(who)):
            say(f"by: `{who}` isn't a GitHub name")
    return out


def check_wanted():
    out, ids, jobs = [], set(), set()
    for a in areas():
        if not all(a.get(k) for k in ("id", "title")) or a["id"] in ids:
            out.append(f"area {a.get('id')}: needs its own id and a title")
        ids.add(a.get("id"))
        for w in a.get("wanted") or []:
            name = w.get("job", "?")
            if not all(w.get(k) for k in ("job", "check", "tools")):
                out.append(f"{name}: needs a job, a check and tools")
            if name in jobs:
                out.append(f"{name}: is listed twice")
            jobs.add(name)
            out += [f"{name}: `{t}` should look like owner/project" for t in w.get("tools", []) if not re.fullmatch(r"[\w.-]+/[\w.-]+", str(t))]
    return out


if __name__ == "__main__":
    bad = 0
    for name, problems in [("wanted.yml", check_wanted()), *((f"needs/{n}", check(n)) for n in sys.argv[1:] or need_ids())]:
        for p in problems:
            bad += 1; print(f"{name}: {p}")
    print(f"{bad} to fix" if bad else "validate.py: ok")
    sys.exit(1 if bad else 0)
