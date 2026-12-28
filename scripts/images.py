"""Draws the README picture and one 1200x630 share image per test, from results and raw outputs. Uses Chromium or Chrome to turn HTML into PNG.
An image is only redrawn when what it says has changed, so runs don't fill the repo with near-identical pictures."""
import base64, hashlib, html, os, pathlib, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, PngImagePlugin
from data import NEEDS, ROOT, all_results, headline, in_order, rank, stars, tool, use

SHARE = ROOT / "images" / "share"
CHROME = next((c for c in ("chromium", "google-chrome", "chromium-browser", "chrome") if shutil.which(c)), None)
e = lambda s: html.escape(str(s))
cap = lambda s: s[0].upper() + s[1:]
CSS = """*{box-sizing:border-box;margin:0}body{font-family:"Liberation Sans",Arial,sans-serif;color:#16191d;background:#fff;overflow:hidden}
.s{color:#59616b}.g{color:#0b6e4f}pre,code{font-family:"Liberation Mono",monospace}"""


def shoot(path, body, w, h, css="", scale=1):
    doc = f"<!doctype html><meta charset=utf-8><style>{CSS}{css}</style>{body}"
    mark = hashlib.sha256(f"{w}x{h}x{scale}{doc}".encode()).hexdigest()[:16]
    if path.exists() and Image.open(path).info.get("made-from") == mark:
        return None
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        d = pathlib.Path(d); (d / "p.html").write_text(doc, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={d}/u", f"--force-device-scale-factor={scale}", f"--window-size={w},{h}", f"--screenshot={d}/p.png", f"file://{d}/p.html"],
                       check=True, capture_output=True, timeout=60)
        im = Image.open(d / "p.png").convert("RGB").crop((0, 0, w * scale, h * scale))
    info = PngImagePlugin.PngInfo(); info.add_text("made-from", mark)
    path.parent.mkdir(parents=True, exist_ok=True); im.quantize(128, dither=Image.Dither.NONE).save(path, optimize=True, pnginfo=info)
    return f"{path.relative_to(ROOT)} ({path.stat().st_size // 1024} KB)"


def picture(rs):
    """The invoice on the left, the most-starred tool's Markdown in the middle, the pick's on the right. The circled cell is found, not drawn by hand."""
    r = next(x for x in rs if x["need"] == "pdf-to-markdown"); a = tool(r, r["most_starred"]["tool"]); b = tool(r, r["jobs"][0]["winner"] or r["jobs"][0]["tied"][0])
    if a is b:
        return "picture: the most-starred tool is the pick, so there is nothing to compare"
    text = lambda t: "\n".join(l for l in (NEEDS / r["need"] / "outputs" / t["id"] / "invoice.md").read_text(encoding="utf-8").strip().splitlines() if l.strip())
    left = text(a); m = re.search(r"\|\s*(4 +\\?\$1,250\.00)", left)
    if not m:
        return "picture: the squeezed cell is no longer there, so the old picture is out of date. Pick a new example."
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-r", "110", "-png", "-singlefile", str(NEEDS / r["need"] / "inputs" / "invoice.pdf"), f"{d}/p"], check=True)
        im = Image.open(f"{d}/p.png").convert("RGB"); box = Image.eval(im.convert("L"), lambda v: 255 * (v < 250)).getbbox()
        im.crop((max(0, box[0] - 24), max(0, box[1] - 24), min(im.width, box[2] + 24), box[3] + 24)).save(f"{d}/c.png"); page = base64.b64encode(pathlib.Path(f"{d}/c.png").read_bytes()).decode()
    # Short rows are easier to read side by side: runs of spaces that only pad a column are closed up.
    tidy = lambda s: re.sub(r"-{4,}", "---", re.sub(r" {2,}", " ", s))
    left = tidy(left); m = re.search(r"\|\s*(4 +\\?\$1,250\.00)", left)
    ringed = e(left[:m.start(1)]) + f"<span class=ring>{e(m[1])}</span>" + e(left[m.end(1):])
    head = lambda t: f"<h2>{e(t['name'])}</h2><p class=s>{stars(t['stars'])} stars</p>"
    body = f"""<main><section><h2>The PDF</h2><p class=s>An invoice with five columns</p><img src="data:image/png;base64,{page}"></section>
<section>{head(a)}<pre>{ringed}</pre><p class=note>Quantity and unit price share one cell, so a five-column table comes out with three.</p></section>
<section>{head(b)}<pre>{e(tidy(text(b)))}</pre><p class=note>Five columns in, five columns out.</p></section></main>"""
    css = """main{display:grid;grid-template-columns:1fr 1fr 1fr;gap:26px;padding:26px}h2{font-size:21px}p{font-size:15px;margin:2px 0 12px}img{height:404px;max-width:100%;border:1px solid #dfe3e8}
pre{font-size:11.5px;line-height:1.75;background:#f5f7f9;padding:14px 10px;white-space:pre-wrap;border-radius:6px}.note{margin-top:12px;font-size:15px}.ring{outline:3px solid #c92a2a;outline-offset:4px;border-radius:14px}"""
    return shoot(ROOT / "images" / "picture.png", body, 1280, 500, css, 2)


def card(r):
    j, m = r["jobs"][0], r["most_starred"]; w = tool(r, j["winner"]) if j["winner"] else None; top = tool(r, m["tool"])
    ok = [t for t in in_order(r) if rank.eligible(t, {**j, "require": {}})]; labels = {x["id"]: x["label"] for x in r["measures"]}
    show = ok[:5] + ([top] if top in ok[5:] else []); bars = ""
    for t in show:
        x, k = rank.vector(t, j)[0] if not j.get("fastest") else (0, None)
        bars += f"<div class=r><b class={'g' if t is w else ''}>{e(t['name'])}</b><span class=t><i style='width:{x * 100:.1f}%;background:{'#0b6e4f' if t is w else '#8a949e'}'></i></span><span class=v>{rank.pct(x)} <em>{e(labels[k].lower())}</em></span></div>"
    what = "Each tool's weakest score" if j.get("weakest") else cap(labels[j["most"]])
    says = "The most-starred tool won." if m["won"] else f"The most-starred, {e(top['name'])} ({stars(m['stars'])}): {e(m['how'][0].lower() + m['how'][1:] if not m['how'].startswith('No.') else m['how'])}"
    body = f"""<main><p class=s>To {e(r['short'])}</p><h1>{'Use <span class=g>' + e(w['name']) + '</span>' if w else 'No clear winner'}</h1><p class=q>{says}</p><p class=c>{e(what)}{', best five' + (' and the most-starred' if top in ok[5:] else '') if len(ok) > 5 else ''}</p>{bars}<footer><b>actuallyworks</b><span>Same files, same rules, every output published</span></footer></main>"""
    css = """main{padding:44px 60px;height:630px;position:relative}p{font-size:27px}h1{font-size:62px;letter-spacing:-1.5px;margin:4px 0 8px;white-space:nowrap}.q{font-size:25px;min-height:32px}.c{font-size:19px;color:#59616b;margin:26px 0 8px}
.r{display:grid;grid-template-columns:270px 1fr 400px;gap:18px;align-items:center;font-size:21px;height:37px}.r b{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.t{background:#e4e9ee;height:14px;border-radius:4px}.t i{display:block;height:14px;border-radius:4px}.v{white-space:nowrap}.v em{font-style:normal;color:#59616b;font-size:18px}
footer{position:absolute;left:60px;right:60px;bottom:32px;display:flex;justify-content:space-between;font-size:20px;color:#59616b;border-top:1px solid #dfe3e8;padding-top:14px}footer b{color:#16191d}"""
    return shoot(SHARE / f"{r['need']}.png", body, 1200, 630, css)


def front(rs):
    h = headline(rs)
    rows = "".join(f"<div><span class=s>{e(r['title'])}</span><b class={'g' if r['jobs'][0]['winner'] else ''}>{e(use(r))}</b></div>" for r in rs)
    body = f"<main><h1>{e(h['text'])}</h1><div class=l>{rows}</div><footer><b>actuallyworks</b><span>Awesome lists tell you what exists. This tells you what works.</span></footer></main>"
    css = """main{padding:48px 60px;height:630px;position:relative}h1{font-size:54px;line-height:1.12;letter-spacing:-1.5px;max-width:900px;margin-bottom:30px}.l{display:grid;grid-template-columns:1fr 1fr;gap:0 50px}.l div{display:flex;justify-content:space-between;gap:14px;font-size:20px;padding:12px 0;border-bottom:1px solid #dfe3e8;white-space:nowrap}
footer{position:absolute;left:60px;right:60px;bottom:32px;display:flex;justify-content:space-between;font-size:20px;color:#59616b}footer b{color:#16191d}"""
    return shoot(SHARE / "index.png", body, 1200, 630, css)


if __name__ == "__main__":
    if not CHROME:
        sys.exit("Needs Chromium or Chrome.")
    rs = all_results()
    with ThreadPoolExecutor(4) as pool:   # a browser each, so not all at once
        for line in pool.map(lambda f: f(), [lambda: picture(rs), lambda: front(rs), *[lambda r=r: card(r) for r in rs]]):
            if line:
                print(line)
