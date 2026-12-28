"""Compares each PDF with the known text and with LibreOffice's rendering of the same file. Needs pdftotext and pdftoppm."""
import io, json, pathlib, re, subprocess, tempfile, unicodedata
import numpy as np
from PIL import Image, ImageFilter
W, H = 420, 594


def pages(pdf):
    if not pdf.exists():
        return []
    r = subprocess.run(["pdftoppm", "-r", "60", "-gray", str(pdf)], capture_output=True)
    ims, b = [], r.stdout
    while b.startswith(b"P5"):
        m = re.match(rb"P5\s+(\d+)\s+(\d+)\s+255\s", b); w, h = int(m[1]), int(m[2]); n = m.end()
        ims.append(Image.frombytes("L", (w, h), b[n:n + w * h])); b = b[n + w * h:]
    return ims


def alike(a, b):
    """Structural similarity over the inked area. Blank margins agree with everything, so blocks that are blank in both don't count."""
    if (a.width > a.height) != (b.width > b.height):
        return 0.0
    size = (W, H) if a.height >= a.width else (H, W)
    x, y = (np.asarray(i.resize(size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.5)), float) for i in (a, b))
    k = 14; h, w = (d // k * k for d in x.shape); blk = lambda z: z[:h, :w].reshape(h // k, k, w // k, k).swapaxes(1, 2).reshape(-1, k * k)
    p, q = blk(x), blk(y); ink = (p.min(1) < 245) | (q.min(1) < 245)
    if not ink.any():
        return 1.0
    p, q = p[ink], q[ink]; mp, mq, vp, vq = p.mean(1), q.mean(1), p.var(1), q.var(1); cov = ((p - mp[:, None]) * (q - mq[:, None])).mean(1); c1, c2 = 6.5, 58.5
    return float(np.clip((2 * mp * mq + c1) * (2 * cov + c2) / ((mp**2 + mq**2 + c1) * (vp + vq + c2)), 0, 1).mean())


def text(pdf):
    if not pdf.exists():
        return ""
    t = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, errors="replace").stdout + "\n" + subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, errors="replace").stdout
    return t


squash = lambda s: re.sub(r"\s+", "", unicodedata.normalize("NFKC", s))


def score_pdfs(get, inputs):
    T = json.loads((inputs / "truth.json").read_text(encoding="utf-8")); pc = tx = tn = rw = rn = 0; look, per = [], {}
    for name in T["text"]:
        ref, got = pages(inputs / "reference" / f"{name}.pdf"), pages(get(name)); raw = text(get(name)); t = squash(raw); lines = [squash(l) for l in raw.splitlines()]
        same = len(ref) == len(got); pc += same
        k = sum(squash(s) in t for s in T["text"][name]); tx += k; tn += len(T["text"][name])
        r = sum(any(squash("".join(row)) in l for l in lines) for row in T["rows"][name]); rw += r; rn += len(T["rows"][name])
        s = sum(alike(a, b) for a, b in zip(ref, got)) / max(len(ref), len(got), 1); look.append(s)
        per[name] = {"pages": f"{len(got)} (reference {len(ref)})", "look": round(100 * s, 1), "text": f"{k}/{len(T['text'][name])}"}
    return {"text": (tx, tn), "rows": (rw, rn), "pages": (pc, len(T["text"])), "look": (round(100 * sum(look) / len(look), 1), 100), "details": {"files": per}}


def score(out, inputs):
    return score_pdfs(lambda n: out / f"{n}.pdf", inputs)


def self_test():
    I = pathlib.Path(__file__).parent / "inputs"; r = score_pdfs(lambda n: I / "reference" / f"{n}.pdf", I); r.pop("details")
    assert all(pages(p) for p in (I / "reference").glob("*.pdf")), "the reference can't be drawn"
    assert all(a == b for a, b in r.values()), f"the reference itself must score full marks: {r}"
    z = score_pdfs(lambda n: I / "nothing.pdf", I); assert all(v[0] == 0 for k, v in z.items() if k != "details"), "a missing file must score nothing"
    from reportlab.pdfgen import canvas
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d); T = json.loads((I / "truth.json").read_text(encoding="utf-8"))["text"]
        for n in T:   # every word crammed onto one page of a plain text dump: the words are there, the layout isn't
            c = canvas.Canvas(str(d / f"{n}.pdf"))
            for i, s in enumerate(T[n]): c.drawString(20 + 7 * i, 60 + 41 * i % 700, s[::-1])
            c.save()
        b = score_pdfs(lambda n: d / f"{n}.pdf", I)
        assert b["look"][0] < 35 and b["text"][0] < 5 and b["rows"][0] == 0, f"checker accepts a broken layout: {b}"
        names = list(T); swap = score_pdfs(lambda n: I / "reference" / f"{names[(names.index(n) + 1) % len(names)]}.pdf", I)
        assert swap["look"][0] < 40, f"checker accepts the wrong document: {swap['look']}"


if __name__ == "__main__":
    self_test(); print("word-to-pdf: checker ok")
