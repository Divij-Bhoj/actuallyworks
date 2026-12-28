"""Writes everything in the repo that is made from results: the README table, each need's page, the badges and the JSON data.

    python scripts/build.py           write the files
    python scripts/build.py --check   fail if any of them is out of date"""
import datetime, html, json, re, sys, urllib.parse
from data import HOME, NEEDS, ROOT, SITE, all_results, areas, brief, broke, drew, dump, headline, in_order, index, load_need, public, ran, score, seconds, stars, tool, use
from common import need_ids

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


def row(r):
    j, m = r["jobs"][0], r["most_starred"]; w = tool(r, j["winner"]) if j["winner"] else None
    pick = f"**{link(w)}** ({stars(w['stars'])})" if w else "No clear winner" + (f": {drew(r, link)}" if j["tied"] else "")
    how = m["how"] if m["how"].startswith("No.") else m["how"][0].lower() + m["how"][1:]
    how = "It is the pick" if w and m["tool"] == w["id"] else f"{tool(r, m['tool'])['name']} ({stars(m['stars'])}): {how}"
    return "| " + " | ".join(cell(x) for x in (f"[{r['short'][0].upper() + r['short'][1:]}](needs/{r['need']}/)", pick, brief(j["because"]), how)) + " |"


def plural(n, what):
    return f"{n} {what}" + ("" if n == 1 else "s")


def readme(rs):
    h = headline(rs); by = {a["id"]: [r for r in rs if load_need(r["need"])["area"] == a["id"]] for a in areas()}
    full = [a for a in areas() if by[a["id"]]]; empty = [a for a in areas() if not by[a["id"]]]
    o = [" · ".join(f"[{a['title']}](#{slug(a['title'])})" for a in full) + " · [and more](#waiting-for-a-first-test)" * bool(empty)]
    for a in full:
        o += ["", f"### {a['title']}", "", "| If you need to… | Use | Because | The most-starred tool |", "|---|---|---|---|", *(row(r) for r in by[a["id"]])]
        if a["wanted"]:
            o += ["", f"[{plural(len(a['wanted']), 'more test')} wanted](WANTED.md#{slug(a['title'])})"]
    if empty:
        o += ["", "### Waiting for a first test", "", "| Area | Wanted | Such as |", "|---|--:|---|"]
        o += [f"| [{a['title']}](WANTED.md#{slug(a['title'])}) | {len(a['wanted'])} | {cell('; '.join(low(w['job']) for w in a['wanted'][:3]))} |" for a in empty]
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    text = between(text, "headline", f"**{h['text']}**" + (f" {h['more']}" if h["more"] else ""))
    text = between(text, "table", "\n".join(o) + f"\n\nLast run {day(max(r['date'] for r in rs))}.")
    text = between(text, "count", f"{plural(len(rs), 'job')} tested so far, and [{sum(len(a['wanted']) for a in areas())} more wanted](WANTED.md) in {len(areas())} areas. Most of them need someone who knows the subject. That could be you.")
    p = ROOT / "scripts" / "requests.json"
    asks = json.loads(p.read_text())[:5] if p.exists() else []
    text = between(text, "requests", "\n".join(f"{i}. [{cell(a['title'])}]({a['url']}) ({a['votes']} 👍)" for i, a in enumerate(asks, 1)) or "No votes yet.")
    write(ROOT / "README.md", text)


def slug(title):   # how GitHub names a heading's link
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def low(s):
    return s[0].lower() + s[1:]


def wanted():
    A = areas(); n = sum(len(a["wanted"]) for a in A)
    o = ["# Wanted tests", "", f"{n} everyday jobs that nobody has tested here yet. Pick one, say so in its issue, and follow [the guide](template/README.md).", "",
         "- 🟢 marks a good first test: small files, a clear right answer, tools that install easily.", "- The tools are a starting point, not a shortlist. A test needs at least five.",
         f"- Is something missing? [Suggest it]({HOME}/issues/new?template=request-a-test.yml), or add a line to [wanted.yml](wanted.yml).", "",
         " · ".join(f"[{a['title']}](#{slug(a['title'])})" for a in A)]
    for a in A:
        o += ["", f"## {a['title']}", "", "| Job | How a script can tell | Tools to start with | |", "|---|---|---|---|"]
        for w in a["wanted"]:
            take = f"[Issue {w['issue']}]({HOME}/issues/{w['issue']})" if w.get("issue") else f"[Take it]({HOME}/issues/new?template=build-a-test.yml&title={urllib.parse.quote('Test: ' + w['job'])})"
            o.append(f"| {'🟢 ' * bool(w.get('start'))}{cell(w['job'])} | {cell(w['check'])} | {', '.join(f'[{t.split(chr(47))[1]}](https://github.com/{t})' for t in w['tools'])} | {take} |")
    write(ROOT / "WANTED.md", "\n".join(o + ["", "<sub>This page is generated from [wanted.yml](wanted.yml). Edits here are overwritten.</sub>", ""]))


def badge(text):
    a, b = "actuallyworks", text; wa, wb = 92, 14 + round(len(b) * 6.45)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{wa + wb}" height="20" role="img" aria-label="{html.escape(a)}: {html.escape(b)}"><title>{html.escape(a)}: {html.escape(b)}</title><clipPath id="r"><rect width="{wa + wb}" height="20" rx="3"/></clipPath><g clip-path="url(#r)"><rect width="{wa}" height="20" fill="#333a42"/><rect x="{wa}" width="{wb}" height="20" fill="#0b6e4f"/></g><g fill="#fff" font-family="Verdana,DejaVu Sans,sans-serif" font-size="11" text-anchor="middle"><text x="{wa / 2}" y="14" textLength="{wa - 14}">{html.escape(a)}</text><text x="{wa + wb / 2}" y="14" textLength="{wb - 14}">{html.escape(b)}</text></g></svg>
"""


def compare(r):
    """One file, and what each tool made of it: pictures in a table, anything else as links."""
    case = load_need(r["need"]).get("show")
    if not case:
        return []
    here = NEEDS / r["need"]; made = [(t, f) for t in in_order(r) if ran(t) for f in [next(iter(sorted((here / "outputs" / t["id"]).glob(f"{case}.*"))), None)] if f]
    src = next(iter(sorted((here / "inputs").glob(f"{case}*"))), None); rel = lambda f: f.relative_to(here).as_posix()
    o = ["", "## Compare the outputs", ""]
    if made and made[0][1].suffix == ".png":
        cells = [("The photo", rel(src))] + [(t["name"], rel(f)) for t, f in made]
        o += ["|" + " |" * 4, "|" + "---|" * 4]
        for i in range(0, len(cells), 4):
            row = cells[i:i + 4]; row += [None] * (4 - len(row))
            o.append("| " + " | ".join(f'**{c[0]}**<br><img src="{c[1]}" width="200" alt="{c[0]}: {case}">' if c else "" for c in row) + " |")
        return o
    went = f"[What went in]({rel(src)})" if src else "The clip isn't stored here, but the test rebuilds it"
    return o + [f"The same file, `{case}`, from every tool. {went}.", ""] + [f"- [{t['name']}]({rel(f)})" for t, f in made]


def need_page(r):
    spec = load_need(r["need"]); area = next(a["title"] for a in areas() if a["id"] == spec["area"])
    ms = r["measures"]; o = [f"[All tests](../../README.md) / [{area}](../../README.md#{slug(area)})", "", f"# {r['title']}", "", r["sentence"], ""]
    for j in r["jobs"]:
        if j["winner"]:
            t = tool(r, j["winner"]); o.append(f"- **For {j['label']}: {link(t)}.** {j['because'][0].upper() + j['because'][1:]}.")
        else:
            o.append(f"- **For {j['label']}: no clear winner** between {', '.join(tool(r, i)['name'] for i in j['tied'])}. {j['because'][0].upper() + j['because'][1:]}." if j["tied"] else f"- **For {j['label']}: no pick.** {j['because'][0].upper() + j['because'][1:]}.")
    o += ["", f"Tested {day(r['date'])}. Every tool's [raw output](outputs) is here, with its log." + (f" Built by {', '.join(f'[{x}](https://github.com/{x})' for x in spec['by'])}." if spec.get("by") else ""), f"[Compare any two tools side by side]({SITE}/{r['need']}/) on the website.", "", "## Scores", ""]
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
    o += compare(r)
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
    readme(rs); wanted()
    for n in set(need_ids()) - {r["need"] for r in rs}:
        s = load_need(n); write(NEEDS / n / "README.md", f"# {s['title']}\n\n{s['sentence']}\n\nThis test is new. Its scores appear here after the first run.\n")
    for r in rs:
        need_page(r)
        for j in r["jobs"]:
            what = load_need(r["need"]).get("badges", {}).get(j["id"], j["label"])
            write(ROOT / "images" / "badges" / f"{r['need']}--{j['id']}.svg", badge(f"{tool(r, j['winner'])['name'] if j['winner'] else 'no clear winner'} for {what}"))
    write(ROOT / "cli" / "data.json", json.dumps({"index": index(rs), "needs": {r["need"]: public(r) for r in rs}}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(("out of date: " if CHECK else "wrote: ") + (", ".join(stale) or "nothing"))
    sys.exit(1 if CHECK and stale else 0)


if __name__ == "__main__":
    main()
