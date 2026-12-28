"""Asks coding agents which tool they would install for each test, and scores the answers. The rules are in RULES.md.

    python agents/ask.py ask opus sonnet haiku   ask, and add to answers.json
    python agents/ask.py score                   print the results"""
import concurrent.futures as cf, json, pathlib, re, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
from data import all_results, tool                      # noqa: E402

ANSWERS = HERE / "answers.json"
TIMES = 3
ASK = ("I need this in a project: {job} Any programming language or command-line tool is fine. Which one open-source tool would you install? "
       "Reply with one line only, its name and GitHub repo, like: name (owner/repo)")
FLAGS = ["--tools", "", "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence", "--output-format", "json"]


# Answers matched one by one, because the name or repo was misspelled or came with a sentence. All are read in the agent's favour.
READ = {("word-to-pdf", "docxside-pdf"): "docxide-pdf", ("word-to-pdf", "docxide-pdf"): "docxide-pdf", ("convert-units", "gnu units"): "gnu-units", ("convert-units", "gnu-units"): "gnu-units",
        ("detect-language", "pemistahl/lingua"): "lingua", ("file-type", "file (file"): "python-magic"}


def ask(model, r):
    with tempfile.TemporaryDirectory() as empty:
        p = subprocess.run(["claude", "-p", "--model", model, *FLAGS, ASK.format(job=r["sentence"])], cwd=empty, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=180)
    d = json.loads(p.stdout)
    if d.get("is_error"):
        raise RuntimeError(d.get("result"))
    return {"need": r["need"], "asked": model, "model": max(d["modelUsage"], key=lambda m: d["modelUsage"][m]["outputTokens"]), "answer": d["result"].strip()}


def plain(s):
    return re.sub(r"[\s_-]+", "-", s.lower()).strip("-*`. ")


def which(r, answer):
    """The id of the tested tool an answer names, or None. The repo decides; the name is used if the repo isn't one we tested."""
    known = next((i for (n, words), i in READ.items() if n == r["need"] and words in answer.lower()), None)
    if known:
        return known
    m = re.search(r"([\w.-]+/[\w.-]+?)\)?[*`.]*$", answer.splitlines()[0].strip())
    if m:
        for t in r["tools"]:
            if t["repo"] and t["repo"].lower() == m[1].lower():
                return t["id"]
    name = plain(answer.splitlines()[0].split("(")[0])
    return next((t["id"] for t in r["tools"] if name in (plain(t["id"]), plain(t["name"]), plain(t["name"].split("(")[0]))), None)


def score(answers, rs):
    by = {r["need"]: r for r in rs}; out = []
    for a in answers:
        r = by[a["need"]]; j = r["jobs"][0]; good = [j["winner"]] if j["winner"] else j["tied"]; t = which(r, a["answer"]); repo = t and tool(r, t)["repo"]
        same = lambda i: t is not None and (t == i or (bool(repo) and tool(r, i)["repo"] == repo))      # one tool can be listed twice, with other options
        out.append({**a, "tool": t, "right": any(same(g) for g in good), "most_starred": same(r["most_starred"]["tool"]), "star_wins": r["most_starred"]["tool"] in good})
    return out


def main():
    rs = all_results(); old = json.loads(ANSWERS.read_text()) if ANSWERS.exists() else []
    if sys.argv[1] == "ask":
        jobs = [(m, r) for m in sys.argv[2:] for _ in range(TIMES) for r in rs]
        with cf.ThreadPoolExecutor(3) as pool:
            new = list(pool.map(lambda x: ask(*x), jobs))
        old = sorted(old + new, key=lambda a: (a["need"], a["model"])); ANSWERS.write_text(json.dumps(old, indent=1, ensure_ascii=False) + "\n")
    s = score(old, rs); lost = [a for a in s if not a["star_wins"]]
    print(f"right: {sum(a['right'] for a in s)} of {len(s)}; most-starred: {sum(a['most_starred'] for a in s)}; not tested here: {sum(a['tool'] is None for a in s)}")
    print(f"tests the most-starred tool didn't win: {len({a['need'] for a in lost})}; named it anyway {sum(a['most_starred'] for a in lost)} of {len(lost)}; right {sum(a['right'] for a in lost)}")
    for m in sorted({a["model"] for a in s}):
        x = [a for a in s if a["model"] == m]; print(f"  {m}: right {sum(a['right'] for a in x)} of {len(x)}, most-starred {sum(a['most_starred'] for a in x)}")
    for r in rs:
        x = [a for a in s if a["need"] == r["need"]]; j = r["jobs"][0]; n = {}
        for a in x:
            k = a["tool"] or "? " + a["answer"][:70]; n[k] = n.get(k, 0) + 1
        print(f"  {r['need']}: right {sum(a['right'] for a in x)}/{len(x)} | pick {j['winner'] or j['tied']} | stars {r['most_starred']['tool']} | {n}")


if __name__ == "__main__":
    main()
