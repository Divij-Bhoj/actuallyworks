"""Builds the static site into site/public from results.json files, raw outputs and inputs.

    python site/build.py            build
    python site/build.py --check    build, then fail on any dead link"""
import datetime, html, html.parser, json, os, pathlib, re, shutil, subprocess, sys, urllib.parse
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from markdown_it import MarkdownIt                          # noqa: E402
from PIL import Image                                       # noqa: E402
from data import HOME, NEEDS, REPO, SITE, all_results, brief, broke, drew, dump, headline, in_order, index, load_need, public, ran, rank, score, seconds, stars, tool, use   # noqa: E402

OUT = ROOT / "site" / "public"
e = lambda s: html.escape(str(s), quote=True)
cap = lambda s: s[0].upper() + s[1:]


def day(d):
    x = datetime.date.fromisoformat(d); return f"{x.day} {x:%B %Y}"


def page(path, title, about, body, up, image=None):
    img = f"{SITE}/share/{image}.png" if image else f"{SITE}/share/index.png"
    url = f"{SITE}/{path}".removesuffix("index.html")
    p = OUT / path; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f"""<!doctype html>
<html lang="en">
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(about)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(about)}"><meta property="og:image" content="{img}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}icon.svg"><link rel="stylesheet" href="{up}style.css"><link rel="alternate" type="application/atom+xml" title="Changed picks" href="{up}feed.xml">
<header><a class="name" href="{up}index.html">actuallyworks</a><a href="{up}method/index.html">How it's tested</a><a href="{up}api/index.html">Data</a><a href="{HOME}">GitHub</a></header>
<main>
{body}
</main>
<footer>No sponsors, affiliate links or paid places. Every number here comes from a test run you can repeat. <a href="{HOME}/issues/new?template=request-a-test.yml">Ask for a test</a>.</footer>
<script src="{up}app.js" defer></script>
</html>
""", encoding="utf-8")


def front(rs):
    h = headline(rs); rows = []
    for r in rs:
        j, m = r["jobs"][0], r["most_starred"]; w = tool(r, j["winner"]) if j["winner"] else None
        find = " ".join([r["title"], r["short"], *load_need(r["need"])["search"], *(t["name"] for t in r["tools"])]).lower()
        top = tool(r, m["tool"])["name"]
        how = "Won" if m["won"] else f"{e(top)} ({stars(m['stars'])}). {e(cap(m['how']))}"
        rows.append(f"""<tr data-find="{e(find)}"><td><a href="{r['need']}/index.html">{e(cap(r['short']))}</a></td><td data-l="Use" class="{'pick' if w else ''}">{e(use(r))}{e(': ' + drew(r)) if j['tied'] else ''}</td><td data-l="Because">{e(brief(j['because']))}</td>
<td data-l="Tools run" class="n">{sum(ran(t) and not t['tuned'] for t in r['tools'])}</td><td data-l="Its stars" class="n">{stars(w['stars']) if w else '–'}</td><td data-l="Most-starred">{how}</td></tr>""")
    body = f"""<h1>{e(h['text'])}</h1>
<p class="lead">{e(h['more'])} Awesome lists tell you what exists. This runs the tools on the same files and tells you what works.</p>
<label for="q">What do you need to do?</label><input type="search" id="q" placeholder="pdf, receipt, secrets…" autocomplete="off">
<table class="cards"><thead><tr><th>If you need to…</th><th>Use</th><th>Because</th><th class="n">Tools run</th><th class="n">Its stars</th><th>How the most-starred one did</th></tr></thead><tbody>
{chr(10).join(rows)}
</tbody></table>
<p id="none" hidden>Nothing tested for that yet. <a href="{HOME}/issues/new?template=request-a-test.yml">Ask for it</a>, and the request with the most votes goes next.</p>
<p class="small">Last run {day(max(r['date'] for r in rs))}.</p>
<h2>Why look past the stars</h2>
<img class="hero" src="picture.png" alt="A PDF invoice, and what two tools made of it" loading="lazy">
<h2>From the command line</h2><pre>npx actuallyworks pdf to markdown</pre>"""
    page("index.html", "actuallyworks: which open-source tool actually works", h["text"] + " Ten everyday jobs, tested on the same files.", body, "")


def pdf_pages(src, dst, stem, most=3):
    dst.mkdir(parents=True, exist_ok=True)
    subprocess.run(["pdftoppm", "-r", "80", "-l", str(most), "-png", str(src), str(dst / stem)], check=True, capture_output=True)
    names = []
    for p in sorted(dst.glob(f"{stem}-*.png")):
        Image.open(p).convert("P", palette=Image.ADAPTIVE, colors=64).save(p, optimize=True); names.append(p.name)
    return names


def viewer(r):
    """What the side-by-side viewer shows for each input and each tool's answer to it."""
    need = r["need"]; spec = load_need(need); src = NEEDS / need / "inputs"; made = OUT / need; ext = spec["output"]; cases = []
    here = lambda p: p.relative_to(made).as_posix()
    raw = made / "raw"
    kept = [t for t in in_order(r) if ran(t)]
    names = sorted({p.stem for t in kept for p in (NEEDS / need / "outputs" / t["id"]).glob(f"*.{ext}") if p.name[0] != "_"})
    said = {}
    if (NEEDS / need / "transcripts.json").exists():
        said = json.loads((NEEDS / need / "transcripts.json").read_text())
    for n in names:
        p = next((src / f"{n}{x}" for x in (".pdf", ".html", ".docx", ".jpg", "") if (src / f"{n}{x}").exists()), None)
        if n in said:
            raw.mkdir(parents=True, exist_ok=True); (raw / f"{n}.said.txt").write_text(said[n] + "\n"); inp = {"kind": "text", "src": f"raw/{n}.said.txt"}
        elif p is None:
            inp = {"note": "This input is made afresh for every run, because it can't be stored in a public repo. make_inputs.py shows exactly what goes in." if need == "leaked-secrets" else "This input is made afresh for every run by make_inputs.py."}
        elif p.is_dir():
            raw.mkdir(parents=True, exist_ok=True); (raw / f"{n}.in.txt").write_text((p / "stderr.txt").read_text() + (p / "stdout.txt").read_text()); inp = {"kind": "text", "src": f"raw/{n}.in.txt"}
        else:
            (made / "in").mkdir(parents=True, exist_ok=True); shutil.copy(p, made / "in" / p.name); inp = {"raw": f"in/{p.name}"}
            if p.suffix == ".pdf":
                inp |= {"kind": "images", "src": ["in/" + x for x in pdf_pages(p, made / "in", n)]}
            elif p.suffix == ".docx":
                inp |= {"kind": "images", "src": ["in/" + x for x in pdf_pages(src / "reference" / f"{n}.pdf", made / "in", n)]}
            elif p.suffix == ".jpg":
                inp |= {"kind": "images", "src": [f"in/{p.name}"]}
            else:
                inp |= {"kind": "page", "src": f"in/{p.name}"}
        cases.append({"id": n, "input": inp})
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
        tools.append({"id": t["id"], "name": t["name"], "files": files})
    j = r["jobs"][0]; a = j["winner"] or (j["tied"] or [tools[0]["id"]])[0]; star = r["most_starred"]["tool"]; ids = [t["id"] for t in tools]
    plain = [t["id"] for t in kept if not t["tuned"] and t["id"] != a]
    b = star if star != a and star in ids else plain[-1]
    return {"cases": cases, "tools": tools, "start": {"file": spec.get("show", cases[0]["id"]), "a": a, "b": b}}


def test_page(r):
    ms, need = r["measures"], r["need"]; v = viewer(r); o = [f"<h1>{e(r['title'])}</h1><p class=lead>{e(r['sentence'])}</p><ul class=verdicts>"]
    for j in r["jobs"]:
        if j["winner"]:
            t = tool(r, j["winner"]); o.append(f"<li>For {e(j['label'])}<br><b class=pick>{e(t['name'])}</b><br>{e(cap(j['because']))}.<br><code>{e(t['install'])}</code></li>")
        else:
            tied = ", ".join(tool(r, i)["name"] for i in j["tied"]); o.append(f"<li class=none>For {e(j['label'])}<br><b>No clear winner</b><br>{e(tied + ': ' if tied else '')}{e(j['because'])}.</li>")
    o.append("</ul>")
    opts = lambda xs: "".join(f"<option value={i}>{e(x)}</option>" for i, x in enumerate(xs))
    label = {"word-to-pdf": "The reference pages (LibreOffice)", "speech-to-text": "What was said"}.get(need, "What went in")
    o.append(f"""<h2>Compare the outputs</h2><div class="view"><div><label for="file">{label}</label><select id="file">{opts([c['id'] for c in v['cases']])}</select><div class="pane" id="in"></div><a class="small" id="raw-in" hidden>Raw file</a></div>
<div><label for="a">One tool</label><select id="a">{opts([t['name'] for t in v['tools']])}</select><div class="pane" id="out-a"></div><a class="small" id="raw-a">Raw output</a></div>
<div><label for="b">Another</label><select id="b">{opts([t['name'] for t in v['tools']])}</select><div class="pane" id="out-b"></div><a class="small" id="raw-b">Raw output</a></div></div>
<noscript><p>Without JavaScript, <a href="{HOME}/tree/main/needs/{need}/outputs">read the raw outputs on GitHub</a>.</p></noscript>
<script type="application/json" id="data">{json.dumps(v, ensure_ascii=False).replace('</', '<\\/')}</script>""")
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
    o.append(f"<h2>Repeat it</h2><p>With Docker and Python 3 installed, in a copy of <a href=\"{HOME}\">the repo</a>:</p><pre>python3 run.py {need}</pre><p><a href=\"{HOME}/tree/main/needs/{need}\">Commands, inputs and scoring script</a></p>")
    w = use(r)
    page(f"{need}/index.html", f"{r['title']}: {w if r['jobs'][0]['winner'] else 'no clear winner'} | actuallyworks", f"{r['sentence']} {len(r['tools'])} tools tested on the same files. {w}: {r['jobs'][0]['because']}.", "\n".join(o), "../", need)


def badge(text):
    a, b = "actuallyworks", text; wa, wb = 92, 14 + round(len(b) * 6.45)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{wa + wb}" height="20" role="img" aria-label="{e(a)}: {e(b)}"><title>{e(a)}: {e(b)}</title><clipPath id="r"><rect width="{wa + wb}" height="20" rx="3"/></clipPath><g clip-path="url(#r)"><rect width="{wa}" height="20" fill="#333a42"/><rect x="{wa}" width="{wb}" height="20" fill="#0b6e4f"/></g><g fill="#fff" font-family="Verdana,DejaVu Sans,sans-serif" font-size="11" text-anchor="middle"><text x="{wa / 2}" y="14" textLength="{wa - 14}">{e(a)}</text><text x="{wa + wb / 2}" y="14" textLength="{wb - 14}">{e(b)}</text></g></svg>
"""


def feed(rs):
    news = json.loads((ROOT / "site" / "news.json").read_text()) if (ROOT / "site" / "news.json").exists() else []
    up = max([r["date"] for r in rs] + [n["date"] for n in news])
    items = "".join(f"""<entry><id>{SITE}/{n['need']}/#{n['date']}-{n['job']}</id><title>{e(n['title'])}</title><link href="{SITE}/{n['need']}/"/><updated>{n['date']}T00:00:00Z</updated><summary>{e(n['text'])}</summary></entry>\n""" for n in news)
    return f"""<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom"><id>{SITE}/</id><title>actuallyworks: changed picks</title><link href="{SITE}/"/><link rel="self" href="{SITE}/feed.xml"/><updated>{up}T00:00:00Z</updated><author><name>actuallyworks</name></author>\n{items}</feed>\n"""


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
        m = re.search(r'id="data">(.*?)</script>', text, re.S)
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
    for f in ("style.css", "app.js", "icon.svg", "picture.png"):
        shutil.copy(ROOT / "site" / f, OUT / f)
    shutil.copytree(ROOT / "site" / "share", OUT / "share")
    front(rs)
    for r in rs:
        test_page(r)
    (OUT / "api").mkdir(); (OUT / "badges").mkdir()
    (OUT / "api" / "index.json").write_text(dump(index(rs)), encoding="utf-8")
    for r in rs:
        (OUT / "api" / f"{r['need']}.json").write_text(dump(public(r)), encoding="utf-8")
        for j in r["jobs"]:
            if j["winner"]:
                (OUT / "badges" / f"{r['need']}--{j['id']}.svg").write_text(badge(f"best for {load_need(r['need']).get('badges', {}).get(j['id'], j['label'])}"), encoding="utf-8")
    (OUT / "feed.xml").write_text(feed(rs), encoding="utf-8")
    md = MarkdownIt("commonmark", {"html": True}).enable("table")
    for src, name, title in (("METHODOLOGY.md", "method", "How it's tested"), ("site/api.md", "api", "The data")):
        text = md.render((ROOT / src).read_text(encoding="utf-8"))
        def fix(m):   # links written for GitHub point at files in the repo
            u = m[1]; return m[0] if re.match(r"[a-z]+:|#", u) else f'href="{HOME}/blob/main/{u}"'
        page(f"{name}/index.html", f"{title} | actuallyworks", title, re.sub(r'href="([^"]+)"', fix, text).replace("<table>", "<div class=scroll><table>").replace("</table>", "</table></div>"), "../")
    page("404.html", "Not here | actuallyworks", "Page not found", f'<h1>Nothing at this address.</h1><p><a href="{SITE}/">See every test</a></p>', f"{SITE}/")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}/{x}</loc></url>" for x in ["", "method/", "api/", *(r["need"] + "/" for r in rs)]) + "</urlset>\n")
    size = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())
    print(f"site: {len(rs)} tests, {size / 1e6:.1f} MB")
    if "--check" in sys.argv:
        bad, outside = dead_links()
        print("\n".join(["dead links:"] + bad) if bad else f"no dead links inside the site ({len(outside)} lead elsewhere)")
        (ROOT / "work").mkdir(exist_ok=True); (ROOT / "work" / "outside-links.txt").write_text("\n".join(outside) + "\n")
        sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
