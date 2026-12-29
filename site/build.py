"""Builds the static site into site/public from results.json files, raw outputs and inputs.

    python site/build.py            build
    python site/build.py --check    build, then fail on any dead link"""
import datetime, html, html.parser, json, os, pathlib, re, shutil, subprocess, sys, urllib.parse
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "runner")]
from markdown_it import MarkdownIt                          # noqa: E402
from PIL import Image                                       # noqa: E402
from common import load_check                             # noqa: E402
from data import HOME, NEEDS, SITE, all_results, areas, brief, broke, headline, in_order, load_need, ran, rank, score, seconds, stars, tool, use   # noqa: E402

OUT = ROOT / "site" / "public"
e = lambda s: html.escape(str(s), quote=True)
cap = lambda s: s[0].upper() + s[1:]


def day(d):
    x = datetime.date.fromisoformat(d); return f"{x.day} {x:%B %Y}"


def page(path, title, about, body, up, image=None, hero=""):
    img = f"{SITE}/share/{image or 'index'}.png"; url = f"{SITE}/{path}".removesuffix("index.html")
    p = OUT / path; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f"""<!doctype html>
<html lang="en">
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(about)}"><link rel="canonical" href="{url}"><meta name="theme-color" content="#0a4d39">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(about)}"><meta property="og:image" content="{img}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}icon.svg"><link rel="stylesheet" href="{up}style.css"><link rel="alternate" type="application/atom+xml" title="Changed picks" href="{HOME}/releases.atom">
<a class="skip" href="#main">Skip to the content</a>
<header class="band"><a class="name" href="{up}index.html"><img src="{up}icon.svg" alt="" width="26" height="26">actuallyworks</a><nav><a href="{up}wanted/index.html">Wanted tests</a><a href="{up}method/index.html">How it's tested</a><a href="{up}data/index.html">Data</a><a href="{HOME}">GitHub</a></nav></header>
{hero}<main id="main" class="band">
{body}
</main>
<footer class="band"><p>Every number here comes from a test run you can repeat. No sponsors, affiliate links or paid places.</p><p><a href="{HOME}/issues/new?template=something-is-wrong.yml">Report a wrong result</a> <a href="{HOME}/issues/new?template=request-a-test.yml">Suggest a test</a> <a href="{HOME}/blob/main/CONTRIBUTING.md">Help out</a></p></footer>
<script src="{up}app.js" defer></script>
</html>
""", encoding="utf-8")


def find_words(*xs):
    return e(" ".join(" ".join(x) if isinstance(x, list) else str(x) for x in xs).lower())


def take(w):
    """Where to go for a test nobody has built: its issue, or a form that opens one."""
    return f"{HOME}/issues/{w['issue']}" if w.get("issue") else f"{HOME}/issues/new?template=build-a-test.yml&title={urllib.parse.quote('Test: ' + w['job'])}"


def how_stars_did(rs):
    """The headline as a bar: one part for each way the most-starred tool came out, as wide as its share of the tests."""
    groups = [("won", "won", []), ("tied", "tied for first", []), ("slower", "as good, but ten times slower", []), ("beaten", "beaten", [])]
    for r in rs:
        m = r["most_starred"]; k = 0 if m["won"] else 1 if m["tied"] else 2 if m["slower"] else 3; groups[k][2].append(r)
    names = lambda xs: "".join(f'<li><a href="{r["need"]}/index.html">{e(tool(r, r["most_starred"]["tool"])["name"])}</a> <span>{stars(r["most_starred"]["stars"])}</span></li>' for r in xs) if len(rs) <= 24 else ""
    return '<div class="stars">' + "".join(f'<section class="{c}" style="flex-grow:{len(xs)}"><p><b>{len(xs)}</b> {t}</p><ul>{names(xs)}</ul></section>' for c, t, xs in groups if xs) + "</div>"


def front(rs):
    h = headline(rs); A = areas(); by = {a["id"]: [r for r in rs if load_need(r["need"])["area"] == a["id"]] for a in A}; n = sum(len(a["wanted"]) for a in A)
    hero = f"""<div class="hero band"><h1>{e(h['text'])}</h1><p class="lead">Awesome lists tell you what exists. This runs the tools on the same files, scores the answers with a script, and tells you what works.</p>
<div class="ask"><label for="q">What do you need to do?</label><input type="search" id="q" placeholder="Try pdf, receipt or barcode" autocomplete="off"></div>
<h2>How the most-starred tool did in each test</h2>{how_stars_did(rs)}</div>
"""
    o = []
    for a in A:
        if not by[a["id"]]:
            continue
        o.append(f'<section class="area" id="{a["id"]}"><div><h2>{e(a["title"])}</h2><a href="wanted/index.html#{a["id"]}">{len(a["wanted"])} more wanted</a></div><ul>')
        for r in by[a["id"]]:
            j, m = r["jobs"][0], r["most_starred"]; w = tool(r, j["winner"]) if j["winner"] else None
            words = find_words(r["title"], r["short"], load_need(r["need"])["search"], a["title"], [t["name"] for t in r["tools"]])
            pick = f'<b class="pick">{e(w["name"])}</b>' if w else f'<b>No clear winner</b>'
            why = e(brief(j["because"])) + "." if w else e(", ".join(tool(r, i)["name"] for i in j["tied"])) + "."
            o.append(f'<li data-find="{words}"><a href="{r["need"]}/index.html"><span class="job">{e(cap(r["short"]))}</span><span class="use">{pick}</span><span class="why">{why}</span><span class="n">{sum(ran(t) and not t["tuned"] for t in r["tools"])} tools</span></a></li>')
        o.append("</ul></section>")
    empty = [a for a in A if not by[a["id"]]]
    waiting = f'<p>Still waiting for a first test: {", ".join(f"<a href=wanted/index.html#{a[chr(105) + chr(100)]}>{e(a[chr(116) + chr(105) + chr(116) + chr(108) + chr(101)])}</a>" for a in empty)}.</p>' if empty else ""
    todo = "".join(f'<li data-find="{find_words(w["job"], a["title"], [t.split("/")[1] for t in w["tools"]])}" hidden><a href="{take(w)}">{e(w["job"])}</a></li>' for a in A for w in a["wanted"])
    body = f"""<p id="none" hidden>Nothing here matches that yet. <a href="{HOME}/issues/new?template=request-a-test.yml">Suggest it as a test</a>.</p>
<div id="picks">{chr(10).join(o)}</div>
<section id="todo" hidden><h2>Not tested yet</h2><p>Open one to vote for it or build it.</p><ul class="todo">{todo}</ul></section>
<div id="rest"><p class="small">Last run {day(max(r['date'] for r in rs))}. New versions are tested every Monday.</p>
<section><h2>Look at the answers, not the stars</h2><p>The same invoice, read by the most-starred tool and by the pick. Every test has the raw answers side by side, so you can judge for yourself.</p><a href="pdf-to-markdown/index.html"><img class="shot" src="picture.png" alt="A PDF invoice, what MarkItDown made of it and what Docling made of it" loading="lazy" width="2560" height="1000"></a></section>
<section class="help"><h2>Help it cover everything</h2><p>{len(rs)} jobs are tested and {n} are waiting, in {len(A)} areas. Most need someone who knows the subject.</p>{waiting}
<ul><li><b>1 minute</b><a href="{HOME}/issues?q=is%3Aopen+label%3A%22test+request%22">Vote for the tests you want</a></li><li><b>15 minutes</b><a href="{HOME}/blob/main/CONTRIBUTING.md#add-a-tool">Add a tool to a test, in five lines</a></li><li><b>An afternoon</b><a href="{HOME}/tree/main/template">Build a new test from a working template</a></li></ul></section>
<section><h2>Use it from the command line</h2><p>Needs Node 18 or newer. The first line checks your own project for archived dependencies. There is also <a href="{HOME}#check-your-own-project">a plugin for Claude Code</a>.</p><pre tabindex="0">npx github:Divij-Bhoj/actuallyworks check
npx github:Divij-Bhoj/actuallyworks pdf to markdown</pre></section></div>"""
    page("index.html", "actuallyworks: which open-source tool actually works", f"{h['text']} {len(rs)} everyday jobs, each tested on the same files.", body, "", hero=hero)


def wanted_page(rs):
    A = areas(); n = sum(len(a["wanted"]) for a in A)
    o = [f'<h1>{n} jobs nobody has tested yet</h1><p class="lead">Take one and build it from <a href="{HOME}/tree/main/template">a template that already works</a>, or vote for the ones you want. GitHub runs the tools for you.</p>',
         '<div class="ask"><label for="q">Search the list</label><input type="search" id="q" placeholder="photo, sql, backup…" autocomplete="off"></div>', '<p id="none" hidden>That isn\'t on the list. ' + f'<a href="{HOME}/issues/new?template=request-a-test.yml">Suggest it</a>.</p>']
    for a in A:
        o.append(f'<section class="area" id="{a["id"]}"><div><h2>{e(a["title"])}</h2><span class="small">{len(a["wanted"])} wanted</span></div><ul>')
        for w in a["wanted"]:
            tag = '<span class="tag">Good first test</span>' if w.get("start") else ""
            o.append(f'<li data-find="{find_words(w["job"], w["check"], a["title"], [t.split("/")[1] for t in w["tools"]])}"><a href="{take(w)}"><span class="job">{e(w["job"])} {tag}</span><span class="why">{e(w["check"])}.</span><span class="why">{e(", ".join(t.split("/")[1] for t in w["tools"]))}</span></a></li>')
        o.append("</ul></section>")
    page("wanted/index.html", "Wanted tests | actuallyworks", f"{n} everyday jobs waiting for someone to test the tools.", "\n".join(o), "../")


def pdf_pages(src, dst, stem, most=3):
    dst.mkdir(parents=True, exist_ok=True)
    subprocess.run(["pdftoppm", "-r", "80", "-l", str(most), "-png", str(src), str(dst / stem)], check=True, capture_output=True)
    names = []
    for p in sorted(dst.glob(f"{stem}-*.png")):
        Image.open(p).convert("P", palette=Image.ADAPTIVE, colors=64).save(p, optimize=True); names.append(p.name)
    return names


def is_text(p):
    try:
        return "\0" not in p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return False


KINDS = {"xlsx": "Excel file", "docx": "Word file", "gif-words": "text that starts with GIF89a", "bm-words": "text that starts with BM", "late-pdf": "PDF with other text first", "old-tar": "old-style tar archive", "cut-png": "PNG cut short"}


def asked(need, n):
    """For tests that ask questions: each question, its right answer, and a way to read a tool's answer. The marks come from the test's own check.py.
    Returns None for tests whose output is a document or a picture."""
    src = NEEDS / need / "inputs"
    if not (src / "truth.txt").exists() or not (src / f"{n}.json").exists() and not (src / n).is_dir():
        return None
    truth = json.loads((src / "truth.txt").read_text(encoding="utf-8")); right = load_check(need).right
    say = lambda x: "no answer" if x is None else x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
    if (src / n).is_dir():
        pairs = "changed" in next(iter(truth.values())); want = truth if pairs else truth.get(n)
        if not want:
            return None
        words = {True: "changed", False: "same page"}
        rows = [[w["what"] if pairs else KINDS.get(w["what"], w["what"].replace("-", " ")), words[w["changed"]] if pairs else w["ok"][0]] + ([[f"in/{n}/{k}-{x}.png" for x in ("before", "after")]] if pairs else []) for k, w in want.items()]
        good = (lambda k, g: any(v[0] for v in right({k: g}, {k: want[k]}).values())) if pairs else (lambda k, g: right({k: g}, {k: want[k]})[0] > 0)
        return rows, lambda got: [[words.get(got.get(k), "no answer") if pairs else say(got.get(k)), good(k, got.get(k))] for k in want]
    want = truth[n]; qs = json.loads((src / f"{n}.json").read_text(encoding="utf-8")); qs = qs["queries"] if isinstance(qs, dict) else qs
    unit = lambda u: u.replace("_", " ")
    if need == "convert-units":
        ask, best = lambda i: " + ".join(f"{a:g} {unit(u)}" for a, u in qs[i]["from"]) + " in " + unit(qs[i]["to"]), lambda i: f"{want[i]:.8g}"
        say = lambda x: "no answer" if x is None else f"{x:.8g}" if isinstance(x, (int, float)) else str(x)
    elif need == "time-zone":
        ask, best = lambda i: want[i][0], lambda i: want[i][1]
    elif need == "repair-json":
        ask, best = lambda i: qs[i], lambda i: say(want[i][0])
    else:
        ask, best = lambda i: qs[i], lambda i: say(want[i])
    key = lambda i: want[i][1] if need == "time-zone" else want[i]
    return [[ask(i), best(i)] for i in range(len(want))], lambda got: [[say(g), right([g], [key(i)])[0] > 0] for i, g in enumerate(got if len(got) == len(want) else [None] * len(want))]


def viewer(r):
    """What the side-by-side viewer shows for each input and each tool's answer to it."""
    need = r["need"]; spec = load_need(need); src = NEEDS / need / "inputs"; made = OUT / need; ext = spec["output"]; cases = []
    here = lambda p: p.relative_to(made).as_posix()
    raw = made / "raw"
    kept = [t for t in in_order(r) if ran(t)]
    names = sorted({p.stem for t in kept for p in (NEEDS / need / "outputs" / t["id"]).glob(f"*.{ext}") if p.name[0] != "_"})
    said, marks = {}, {}
    if (NEEDS / need / "transcripts.json").exists():
        said = json.loads((NEEDS / need / "transcripts.json").read_text())
    for n in names:
        p = next((src / f"{n}{x}" for x in (".pdf", ".html", ".docx", ".jpg", ".png", "") if (src / f"{n}{x}").exists()), None) or next((x for x in sorted(src.glob(f"{n}.*"))), None)
        if n in said:
            raw.mkdir(parents=True, exist_ok=True); (raw / f"{n}.said.txt").write_text(said[n] + "\n"); inp = {"kind": "text", "src": f"raw/{n}.said.txt"}
        elif p is None:
            inp = {"note": "This input is made afresh for every run, because it can't be stored in a public repo. make_inputs.py shows exactly what goes in." if need == "leaked-secrets" else "This input is made afresh for every run by make_inputs.py."}
        elif p.is_dir() and list(p.glob("*.png")):   # a folder of pictures is shown as pictures
            shutil.copytree(p, made / "in" / n, dirs_exist_ok=True); inp = {"kind": "images", "src": [f"in/{n}/{x.name}" for x in sorted(p.glob("*.png"))]}
        elif p.is_dir() and not any(is_text(x) for x in p.rglob("*") if x.is_file()):
            inp = {"note": f"{len(list(p.iterdir()))} small files that aren't text. They are in the repo, in this test's inputs folder, and truth.txt there says what each one is."}
        elif p.is_dir():
            raw.mkdir(parents=True, exist_ok=True); (raw / f"{n}.in.txt").write_text("".join(f"{'' if x.name in ('stderr.txt', 'stdout.txt') else '=== ' + x.relative_to(p).as_posix() + chr(10)}{x.read_text(encoding='utf-8')}{'' if x.name in ('stderr.txt', 'stdout.txt') else chr(10)}" for x in sorted(p.rglob("*")) if x.is_file() and is_text(x)), encoding="utf-8"); inp = {"kind": "text", "src": f"raw/{n}.in.txt"}
        else:
            (made / "in").mkdir(parents=True, exist_ok=True); asText = p.suffix not in (".pdf", ".docx", ".jpg", ".png")
            q = made / "in" / (p.name + (".txt" if asText else "")); inp = {"raw": f"in/{q.name}"}
            if p.suffix == ".pdf":
                shutil.copy(p, q); inp |= {"kind": "images", "src": ["in/" + x for x in pdf_pages(p, made / "in", n)]}
            elif p.suffix == ".docx":
                shutil.copy(p, q); inp |= {"kind": "images", "src": ["in/" + x for x in pdf_pages(src / "reference" / f"{n}.pdf", made / "in", n)]}
            elif not asText:
                shutil.copy(p, q); inp |= {"kind": "images", "src": [f"in/{p.name}"]}
            elif is_text(p):
                shutil.copy(p, q); inp |= {"kind": "page" if p.suffix == ".html" else "text", "src": f"in/{q.name}"}
            else:
                inp = {"note": "This file isn't text or a picture. It is in the repo, in this test's inputs folder."}
        cases.append({"id": n, "input": inp})
        if q_and_a := asked(need, n):
            cases[-1]["rows"], marks[n] = q_and_a
    tools = []
    for t in kept:
        files = {}
        for n in names:
            f = NEEDS / need / "outputs" / t["id"] / f"{n}.{ext}"
            if not f.exists():
                continue
            q = raw / t["id"] / (f.name if ext in ("pdf", "png") else f"{f.name}.txt"); q.parent.mkdir(parents=True, exist_ok=True)
            if ext == "pdf":
                shutil.copy(f, q); files[n] = {"kind": "images", "src": [here(q.parent / x) for x in pdf_pages(f, q.parent, n)], "raw": here(q)}
            elif ext == "png":   # the repo keeps the mask, so the cut-out is put together here
                m = Image.open(f).convert("L"); pic = Image.open(src / f"{n}.jpg").convert("RGB"); pic.putalpha(m.resize(pic.size)); pic.thumbnail((640, 640))
                q = q.with_suffix(".webp"); pic.save(q, quality=80); files[n] = {"kind": "images", "cut": True, "src": [here(q)], "raw": here(q)}
            else:
                shutil.copy(f, q); files[n] = {"kind": "text", "src": here(q), "raw": here(q)}
                if n in marks:
                    files[n]["answers"] = marks[n](json.loads(f.read_text(encoding="utf-8")))
        tools.append({"id": t["id"], "name": t["name"], "files": files})
    j = r["jobs"][0]; a = j["winner"] or (j["tied"] or [tools[0]["id"]])[0]; star = r["most_starred"]["tool"]; ids = [t["id"] for t in tools]
    plain = [t["id"] for t in kept if not t["tuned"] and t["id"] != a]
    b = star if star != a and star in ids else plain[-1]
    return {"cases": cases, "tools": tools, "start": {"file": spec.get("show", cases[0]["id"]), "a": a, "b": b}}


def test_page(r):
    ms, need = r["measures"], r["need"]; v = viewer(r); spec = load_need(need); area = next(a for a in areas() if a["id"] == spec["area"])
    o = [f"<p class=crumb><a href='../index.html#{area['id']}'>{e(area['title'])}</a></p><h1>{e(r['title'])}</h1><p class=lead>{e(r['sentence'])}</p><ul class=verdicts>"]
    for j in r["jobs"]:
        if j["winner"]:
            t = tool(r, j["winner"]); o.append(f"<li>For {e(j['label'])}<br><b class=pick>{e(t['name'])}</b><br>{e(cap(j['because']))}.<br>{f"<a href='{e(t['install'])}'>Get it</a>" if t['install'].startswith('https://') else f"<code>{e(t['install'])}</code>"}</li>")
        else:
            tied = ", ".join(tool(r, i)["name"] for i in j["tied"]); o.append(f"<li class=none>For {e(j['label'])}<br><b>No clear winner</b><br>{e(tied + ': ' if tied else '')}{e(j['because'])}.</li>")
    o.append("</ul>")
    opts = lambda xs: "".join(f"<option value={i}>{e(x)}</option>" for i, x in enumerate(xs))
    label = {"word-to-pdf": "The reference pages (LibreOffice)", "speech-to-text": "What was said"}.get(need, "What went in")
    o.append(f"""<h2>Compare the outputs</h2><div class="view"><div><label for="file">{label}</label><select id="file">{opts([c['id'] for c in v['cases']])}</select><div class="pane" id="in"></div><a class="small" id="raw-in" hidden>Raw file</a></div>
<div><label for="a">One tool</label><select id="a">{opts([t['name'] for t in v['tools']])}</select><div class="pane" id="out-a"></div><a class="small" id="raw-a">Raw output</a></div>
<div><label for="b">Another</label><select id="b">{opts([t['name'] for t in v['tools']])}</select><div class="pane" id="out-b"></div><a class="small" id="raw-b">Raw output</a></div></div>
<div class="scroll" id="asked" tabindex="0" role="region" aria-label="Questions and answers" hidden></div>
<noscript><p>Without JavaScript, <a href="{HOME}/tree/main/needs/{need}/outputs">read the raw outputs on GitHub</a>.</p></noscript>
<script type="application/json" id="viewer">{json.dumps(v, ensure_ascii=False).replace('</', '<\\/')}</script>""")
    o.append("<h2>Scores</h2><div class=scroll tabindex=0 role=region aria-label=Scores><table class=scores><thead><tr><th>Tool</th><th>Version (log)</th><th class=n>Stars</th>" + "".join(f'<th class=n title="{e(m["about"])}">{e(m["label"])}</th>' for m in ms) + "<th class=n>Seconds</th></tr></thead><tbody>")
    for t in in_order(r):
        name = f'<a href="https://github.com/{t["repo"]}">{e(t["name"])}</a>' if t["repo"] else e(t["name"])
        o.append(f"<tr class={'won' if t['id'] == r['jobs'][0]['winner'] else 'x'}><td>{name}{' <span class=small>tuned</span>' if t['tuned'] else ''}</td><td><a href=\"{HOME}/blob/main/needs/{need}/outputs/{t['id']}/_log.txt\">{e(t['version'])}</a></td><td class=n>{stars(t['stars'])}</td>")
        if ran(t):
            for m in ms:
                s = t["scores"][m["id"]]
                o.append(f"<td class=n>{score(m, s)}" + (f'<span class=meter><i style="width:{100 * rank.share(s):.0f}%"></i></span>' if s else "") + "</td>")
            o.append(f"<td class=n>{seconds(t)}</td></tr>")
        else:
            o.append(f"<td colspan={len(ms) + 1}>{e(cap(t['status']))}.</td></tr>")
    o.append(f"</tbody></table></div><p class=small>– means the tool doesn't offer this. It is not a failure. Tested {day(r['date'])}. <a href=\"{r['run_url']}\">Full log</a>.</p><ul class=small>" + "".join(f"<li><b>{e(m['label'])}:</b> {e(m['about'])}.</li>" for m in ms) + "</ul>")
    bs = broke(r)
    if bs:
        o.append("<h2>What broke</h2>" + "".join(f"<h3>{e(b['tool'])}</h3><p>{e(b['say'])}" + (f"</p><pre tabindex=0>{e(b['text'])}</pre>" if b['text'] else f" <a href='#file={b['file'].rsplit('.', 1)[0]}&amp;a={b['id']}'>See it above</a></p>") for b in bs))
    notes = [t for t in in_order(r) if t["note"]]
    if notes:
        o.append("<h2>How some tools were run</h2><ul>" + "".join(f"<li><b>{e(t['name'])}:</b> {e(t['note'])}</li>" for t in notes) + "</ul>")
    lis = lambda xs: "<ul>" + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul>"
    o.append(f"<h2>What went in</h2><p>{e(r['inputs'])}</p><h2>Limits</h2>{lis(r['limits'])}")
    if r["changes"]:
        o.append("<h2>Changes made after seeing results</h2>" + lis(r["changes"]))
    if r["not_tested"]:
        o.append("<h2>Not tested</h2><ul>" + "".join(f"<li><b>{e(n['name'])}:</b> {e(n['why'])}</li>" for n in r["not_tested"]) + "</ul>")
    o.append(f"<h2>Repeat it</h2><p>With Docker and Python 3 installed, in a copy of <a href=\"{HOME}\">the repo</a>:</p><pre>python3 run.py {need}</pre><p><a href=\"{HOME}/tree/main/needs/{need}\">Commands, inputs and scoring script</a></p>" + (f"<p class=small>Built by {', '.join(f'<a href=https://github.com/{x}>{x}</a>' for x in spec['by'])}.</p>" if spec.get("by") else ""))
    w = use(r)
    page(f"{need}/index.html", f"{r['title']}: {w if r['jobs'][0]['winner'] else 'no clear winner'} | actuallyworks", f"{r['sentence']} {len(r['tools'])} tools tested on the same files. {w}: {r['jobs'][0]['because']}.", "\n".join(o), "../", need)


class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.links, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs); self.ids.add(a.get("id"))
        self.links += [a[k] for k in ("href", "src") if a.get(k)]


def dead_links():
    """Every link inside the site must lead to a file that was built, and links into the repo must match a file in it."""
    bad, outside = [], set()
    for p in OUT.rglob("*.html"):
        if "in" in p.relative_to(OUT).parts:   # test inputs, whose links are part of the test
            continue
        l = Links(); text = p.read_text(encoding="utf-8"); l.feed(text); found = l.links
        m = re.search(r'id="viewer">(.*?)</script>', text, re.S)
        if m:
            v = json.loads(m[1].replace("<\\/", "</"))
            for i in [c["input"] for c in v["cases"]] + [f for t in v["tools"] for f in t["files"].values()]:
                found = found + (i["src"] if isinstance(i.get("src"), list) else [i["src"]] if i.get("src") else []) + ([i["raw"]] if i.get("raw") else [])
        for u in found:
            u, _, frag = u.partition("#")
            if u.startswith(SITE):
                u = u[len(SITE):].lstrip("/"); q = OUT / u
            elif u.startswith(f"{HOME}/tree/main/") or u.startswith(f"{HOME}/blob/main/"):
                q = ROOT / u.split("/main/", 1)[1]
            elif re.match(r"[a-z]+:", u):
                outside.add(u); continue
            else:
                q = p.parent / urllib.parse.unquote(u) if u else p
            if q.is_dir() and q.is_relative_to(OUT):
                q = q / "index.html"
            if not q.exists():
                bad.append(f"{p.relative_to(OUT)} -> {u}")
    return bad, sorted(outside)


def main():
    rs = all_results(); shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
    for f in ("site/style.css", "site/app.js", "site/icon.svg", "images/picture.png"):
        shutil.copy(ROOT / f, OUT / pathlib.Path(f).name)
    shutil.copytree(ROOT / "images" / "share", OUT / "share"); shutil.copytree(ROOT / "images" / "badges", OUT / "badges")
    front(rs); wanted_page(rs)
    for r in rs:
        test_page(r)
    md = MarkdownIt("commonmark", {"html": True}).enable("table")
    for src, name, title in (("METHODOLOGY.md", "method", "How it's tested"), ("DATA.md", "data", "The data")):
        text = md.render((ROOT / src).read_text(encoding="utf-8"))
        def fix(m):   # links written for GitHub point at files in the repo
            u = m[1]; return m[0] if re.match(r"[a-z]+:|#", u) else f'href="{HOME}/blob/main/{u}"'
        page(f"{name}/index.html", f"{title} | actuallyworks", title, "<div class=text>" + re.sub(r'href="([^"]+)"', fix, text).replace("<table>", "<div class=scroll><table>").replace("</table>", "</table></div>") + "</div>", "../")
    page("404.html", "Not here | actuallyworks", "Page not found", f'<h1>Nothing at this address.</h1><p><a href="{SITE}/">See every test</a></p>', f"{SITE}/")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}/{x}</loc></url>" for x in ["", "wanted/", "method/", "data/", *(r["need"] + "/" for r in rs)]) + "</urlset>\n")
    size = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())
    print(f"site: {len(rs)} tests, {size / 1e6:.1f} MB")
    if "--check" in sys.argv:
        bad, outside = dead_links()
        print("\n".join(["dead links:"] + bad) if bad else f"no dead links inside the site ({len(outside)} lead elsewhere)")
        sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
