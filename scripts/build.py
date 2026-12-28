"""Writes everything in the repo that is made from results: the README table, each need's page and the CLI's offline copy.

    python scripts/build.py           write the files
    python scripts/build.py --check   fail if any of them is out of date"""
import datetime, json, re, sys
from data import HOME, NEEDS, REPO, ROOT, SITE, all_results, brief, broke, drew, dump, headline, in_order, index, missing, public, ran, score, seconds, stars, tool, use

CHECK = "--check" in sys.argv
stale = []


def write(path, text):
    old = path.read_text(encoding="utf-8") if path.exists() else None
    if old != text:
        stale.append(str(path.relative_to(ROOT)))
        if not CHECK:
            path.parent.mkdir(parents=True, exist_ok=True); path.write_text(text, encoding="utf-8")


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def day(d):
    x = datetime.date.fromisoformat(d); return f"{x.day} {x:%B %Y}"


def link(t):
    return f"[{t['name']}](https://github.com/{t['repo']})" if t["repo"] else t["name"]


def between(text, name, new):
    a, b = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    assert a in text and b in text, f"README.md has lost its {name} markers"
    return text[:text.index(a) + len(a)] + "\n" + new + "\n" + text[text.index(b):]


def readme(rs):
    h = headline(rs)
    rows = ["| If you need to… | Use | Because | Tools run | Its stars | How the most-starred one did |", "|---|---|---|--:|--:|---|"]
    for r in rs:
        j, m = r["jobs"][0], r["most_starred"]
        w = tool(r, j["winner"]) if j["winner"] else None
        page = f"needs/{r['need']}/"
        n = sum(ran(t) and not t["tuned"] for t in r["tools"])
        how = m["how"] if w and m["tool"] == w["id"] else f"{tool(r, m['tool'])['name']} ({stars(m['stars'])}): {m['how'][0].lower() + m['how'][1:] if not m['how'].startswith('No.') else m['how']}"
        rows.append("| " + " | ".join(cell(x) for x in (f"[{r['short'][0].upper() + r['short'][1:]}]({page})", f"**{link(w)}**" if w else "No clear winner" + (f": {drew(r, link)}" if j["tied"] else ""), brief(j["because"]), n, stars(w["stars"]) if w else "–", how)) + " |")
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    text = between(text, "headline", f"**{h['text']}**" + (f" {h['more']}" if h["more"] else ""))
    text = between(text, "table", "\n".join(rows) + f"\n\nLast run {day(max(r['date'] for r in rs))}.")
    p = ROOT / "site" / "requests.json"
    asks = json.loads(p.read_text())[:5] if p.exists() else []
    text = between(text, "requests", "\n".join(f"{i}. [{cell(a['title'])}]({a['url']}) ({a['votes']} 👍)" for i, a in enumerate(asks, 1)) or "No requests yet.")
    write(ROOT / "README.md", text)


def need_page(r):
    ms = r["measures"]; o = [f"# {r['title']}", "", r["sentence"], ""]
    for j in r["jobs"]:
        if j["winner"]:
            t = tool(r, j["winner"]); o.append(f"- **For {j['label']}: {link(t)}.** {j['because'][0].upper() + j['because'][1:]}.")
        else:
            o.append(f"- **For {j['label']}: no clear winner** between {', '.join(tool(r, i)['name'] for i in j['tied'])}. {j['because'][0].upper() + j['because'][1:]}." if j["tied"] else f"- **For {j['label']}: no pick.** {j['because'][0].upper() + j['because'][1:]}.")
    o += ["", f"Tested {day(r['date'])}. [Compare the outputs side by side]({SITE}/{r['need']}/), or read the [raw files](outputs) and the [full log]({r['run_url']}).", "", "## Scores", ""]
    o += ["| Tool | Version (log) | Stars | " + " | ".join(m["label"] for m in ms) + " | Seconds |", "|---|---|--:|" + "--:|" * (len(ms) + 1)]
    for t in in_order(r):
        name = f"[{t['name']}](https://github.com/{t['repo']})" if t["repo"] else t["name"]
        if t["tuned"]:
            name += " *(tuned)*"
        if ran(t):
            o.append(f"| {name} | [{t['version']}](outputs/{t['id']}/_log.txt) | {stars(t['stars'])} | " + " | ".join(score(m, t["scores"][m["id"]]) for m in ms) + f" | {seconds(t)} |")
        else:
            o.append(f"| {name} | [{t['version']}](outputs/{t['id']}/_log.txt) | {stars(t['stars'])} | " + " | ".join("" for m in ms) + f" | {t['status']} |")
    o += ["", "– means the tool doesn't offer this. It is not a failure.", ""]
    o += [f"- **{m['label']}:** {m['about']}." for m in ms]
    bs = broke(r)
    if bs:
        o += ["", "## What broke", ""]
        for b in bs:
            fence = "~~~~" if "```" in b["text"] else "```"
            o += [f"**{b['tool']}**: {b['say']} ([{'whole file' if b['text'] else 'the file'}](outputs/{b['id']}/{b['file']}))", ""] + ([fence + "text", b["text"], fence, ""] if b["text"] else [])
    notes = [t for t in in_order(r) if t["note"]]
    if notes:
        o += ["", "## How some tools were run", ""] + [f"- **{t['name']}:** {t['note']}" for t in notes]
    o += ["", "## What went in", "", r["inputs"], "", "## Limits", ""] + [f"- {x}" for x in r["limits"]]
    if r["changes"]:
        o += ["", "## Changes made after seeing results", ""] + [f"- {x}" for x in r["changes"]]
    if r["not_tested"]:
        o += ["", "## Not tested", ""] + [f"- **{'[' + n['name'] + '](https://github.com/' + n['repo'] + ')' if n.get('repo') else n['name']}:** {n['why']}" for n in r["not_tested"]]
    o += ["", "## Repeat it", "", "With Docker and Python 3 installed:", "", "```bash", f"python3 run.py {r['need']}", "```", "",
          f"Add a tool's name to run only that one, such as `python3 run.py {r['need']} {in_order(r)[0]['id']}`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).", "",
          "<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>", ""]
    write(NEEDS / r["need"] / "README.md", "\n".join(o))


def main():
    rs = all_results()
    readme(rs)
    for r in rs:
        need_page(r)
    write(ROOT / "cli" / "data.json", json.dumps({"index": index(rs), "needs": {r["need"]: public(r) for r in rs}}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(("out of date: " if CHECK else "wrote: ") + (", ".join(stale) or "nothing"))
    sys.exit(1 if CHECK and stale else 0)


if __name__ == "__main__":
    main()
