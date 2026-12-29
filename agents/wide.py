"""Asks Opus and Sonnet which tool they would install for every job in wanted.yml, and looks each answer up on GitHub. The rules are in WIDE-RULES.md.

    python agents/wide.py ask      ask what is still missing, and save to wide.json
    python agents/wide.py look     look up every repository, and save to wide-repos.json
    python agents/wide.py count    print the results"""
import concurrent.futures as cf, json, re, subprocess, sys
from collections import Counter, defaultdict
import yaml
from ask import ANSWERS, HERE, ask

WIDE, REPOS, MODELS, TIMES = HERE / "wide.json", HERE / "wide-repos.json", ("opus", "sonnet"), 3
load = lambda p, empty: json.loads(p.read_text()) if p.exists() else empty
save = lambda p, d: p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")


def address(answer):
    m = re.findall(r"(?<![\w/.-])([A-Za-z0-9][\w.-]*/[\w.-]*\w)", answer.splitlines()[0])
    return m[-1] if m else None


def everything():
    return [a for a in load(ANSWERS, []) if a["asked"] in MODELS] + load(WIDE, [])


def try_ask(x):
    for _ in range(3):
        try:
            return ask(*x)
        except (RuntimeError, ValueError, subprocess.TimeoutExpired) as e:
            err = e
    print("no answer:", x[0], x[1]["need"], repr(err)[:200]); return None


def ask_all():
    jobs = [w["job"] for area in yaml.safe_load((HERE.parent / "wanted.yml").read_text()) for w in area["wanted"]]
    have = load(WIDE, []); n = Counter((a["asked"], a["need"]) for a in have)
    todo = [(m, {"need": j, "sentence": j + "."}) for t in range(TIMES) for m in MODELS for j in jobs if n[m, j] <= t]
    with cf.ThreadPoolExecutor(8) as pool:
        for i, a in enumerate(pool.map(try_ask, todo), 1):
            if a:
                have.append(a)
            if i % 50 == 0 or i == len(todo):
                save(WIDE, sorted(have, key=lambda a: (a["need"], a["model"]))); print(i, "of", len(todo), flush=True)


def look_up(repo):
    p = subprocess.run(["gh", "api", "repos/" + repo, "--jq", "{name:.full_name,stars:.stargazers_count,archived,pushed:.pushed_at}"], capture_output=True, text=True)
    if p.returncode == 0:
        return repo, json.loads(p.stdout)
    if "404" in p.stderr + p.stdout:
        return repo, None
    raise RuntimeError(p.stderr)


def look():
    names = sorted({address(a["answer"]) for a in everything()} - {None})
    with cf.ThreadPoolExecutor(8) as pool:
        save(REPOS, dict(pool.map(look_up, names)))


def count():
    A, R = everything(), load(REPOS, {}); by = defaultdict(list)
    for a in A:
        r = address(a["answer"]); a["repo"] = r; a["info"] = R.get(r); a["id"] = (a["info"] or {}).get("name") or r or a["answer"]; by[a["need"]].append(a)
    print(len(A), "answers,", len(by), "jobs,", dict(Counter(a["model"] for a in A)))
    old = lambda a: a["info"] and a["info"]["pushed"] and a["info"]["pushed"] < "2024-12-29"
    for label, test in (("no address", lambda a: not a["repo"]), ("made up", lambda a: a["repo"] and not a["info"]), ("archived", lambda a: a["info"] and a["info"]["archived"]), ("quiet", old)):
        x = [a for a in A if test(a)]; print(f"\n{label}: {len(x)} answers, {len({a['need'] for a in x})} jobs", dict(Counter(a["asked"] for a in x)))
        for (n, i, m), c in sorted(Counter((a["need"], a["id"], a["asked"]) for a in x).items()):
            print(f"   {n} | {i[:110]} | {m} x{c}")
    same, split = [], []
    for n, x in by.items():
        ids = {m: {a["id"].lower() for a in x if a["asked"] == m} for m in MODELS}
        if len(ids["opus"] | ids["sonnet"]) == 1: same.append((n, x[0]["id"], (x[0]["info"] or {}).get("stars")))
        elif all(len(v) == 1 for v in ids.values()): split.append((n, *[min(v) for v in ids.values()]))
    print(f"\nalways the same: {len(same)} jobs"); [print("  ", *s, sep=" | ") for s in same]
    print(f"\nsplit: {len(split)} jobs"); [print("  ", *s, sep=" | ") for s in split]
    print("\nmost named:", Counter(a["id"] for a in A).most_common(25))


if __name__ == "__main__":
    {"ask": ask_all, "look": look, "count": count}[sys.argv[1]]()
