"""Scores each tool on facts we know are in the PDFs. No opinions, no model calls.

    python check.py            runs the self-test"""
import html, itertools, json, pathlib, re, unicodedata

DOCS = ("paper", "invoice", "survey", "scan", "footnotes", "merged", "hindi")
nfkc = lambda s: unicodedata.normalize("NFKC", s)
H = [("paper", "Field Report on the Marlow Gauge"), ("paper", "Next steps"), ("invoice", "Invoice 2047"), ("survey", "Annual Visitor Survey"),
     ("survey", "Summary"), ("survey", "Visits by region"), ("survey", "Method")]


def flat(t):
    t = html.unescape(re.sub(r"</?[a-zA-Z][^>]*>", " ", t))
    t = re.sub(r"(\w)-\n(\w)", r"\1\2", nfkc(t).replace("\u00ad", ""))
    return re.sub(r"\s+", " ", re.sub(r":?-{3,}:?", " ", re.sub(r"[|*_`\\]", " ", t)))


def bare(t):       # letters and digits only, for OCR, where spacing and punctuation aren't the point
    return re.sub(r"[^\w]", "", nfkc(t).lower())


def table_rows(t):  # Markdown pipe tables and HTML tables both count: Markdown allows either
    clean = lambda c: re.sub(r"\s+", " ", nfkc(re.sub(r"<[^>]+>|[*_\\]", " ", html.unescape(c)))).strip()
    rows = [[clean(c) for c in l.strip().strip("|").split("|")] for l in t.splitlines() if l.strip().startswith("|")]
    return rows + [[clean(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S | re.I)] for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S | re.I)]


def order(o, T):   # every pair of sentences, not just neighbours, or shuffled columns pass
    pos = [flat(o["paper"]).find(s) for s in T["sentences"]]
    pairs = list(itertools.combinations(range(len(pos)), 2))
    return sum(pos[a] >= 0 and pos[b] >= 0 and pos[a] < pos[b] for a, b in pairs), len(pairs)


def rows(o, T):    # the row's values appear together and in order
    hit = lambda n, r: re.search(r"(?<!\S)" + r"\s+".join(re.escape(nfkc(c)) for c in r) + r"(?!\S)", n) is not None
    got = [hit(flat(o[d]), r) for d in ("invoice", "survey") for r in T[d]]
    return sum(got), len(got)


def cells(o, T):   # a real table row with every value in its own cell
    n = sum([nfkc(c) for c in r] in table_rows(o[d]) for d in ("invoice", "survey") for r in T[d])
    return n, len(T["invoice"]) + len(T["survey"])


def merged(o, T):  # month, opened and closed in three neighbouring cells. The merged team name may be repeated, blank or missing
    seen = [r[i:i + 3] for r in table_rows(o["merged"]) for i in range(len(r))]
    pool, n = list(seen), 0
    for r in T["merged"]:
        if r in pool:
            pool.remove(r); n += 1
    return n, len(T["merged"])


def headings(o, T):
    return sum(re.search(r"(?m)^#{1,6}\s+[*_]*" + re.escape(t), o[d]) is not None for d, t in H), len(H)


def footnotes(o, T):  # sentences whole, including two that cross a page break, and each note still there
    t = flat(o["footnotes"]); want = T["body"] + T["notes"] + T["span"]
    return sum(s.rstrip(".") in t for s in want), len(want)


def scan(o, T):
    t = bare(o["scan"])
    return sum(bare(s) in t for s in T["scan"]), len(T["scan"])


def hindi(o, T):
    sq = lambda s: re.sub(r"[\s\u200b-\u200d]", "", unicodedata.normalize("NFC", s))
    return sum(sq(s) in sq(o["hindi"]) for s in T["hindi"]), len(T["hindi"])


ALL = {"order": order, "rows": rows, "cells": cells, "headings": headings, "merged": merged, "footnotes": footnotes, "scan": scan, "hindi": hindi}


def score(out, inputs):
    T = json.loads((inputs / "truth.json").read_text(encoding="utf-8"))
    o = {d: (out / f"{d}.md").read_text(encoding="utf-8", errors="replace") if (out / f"{d}.md").exists() else "" for d in DOCS}
    return {k: f(o, T) for k, f in ALL.items()}


def self_test():   # the checker must pass a perfect answer and fail a broken one before it may judge anyone
    T = json.loads((pathlib.Path(__file__).parent / "inputs" / "truth.json").read_text(encoding="utf-8"))
    md = lambda R: "\n".join("|" + "|".join(r) + "|" for r in R); s = T["sentences"]; h = lambda d: "".join(f"# {t}\n" for k, t in H if k == d)
    good = {"paper": h("paper") + " ".join(s), "invoice": h("invoice") + md(T["invoice"]), "survey": h("survey") + md(T["survey"]), "scan": "\n".join(T["scan"]),
            "footnotes": " ".join(T["body"] + T["span"] + T["notes"]), "merged": md([["Team"] + r for r in T["merged"]]), "hindi": "\n".join(T["hindi"])}
    asHtml = "<table>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in T["merged"]) + "</table>"
    cut = lambda x: x[: len(x) // 2] + " Harbour Authority Quarterly Bulletin " + x[len(x) // 2:]
    bad = {"paper": " ".join(x for p in zip(s[:6], s[6:]) for x in p), "invoice": md([[r[0] + " " + r[1]] + r[2:] for r in T["invoice"]]), "survey": "", "scan": "",
           "footnotes": " ".join(cut(x) for x in T["body"] + T["span"] + T["notes"]), "merged": md([[" ".join(r)] for r in T["merged"]]), "hindi": "\n".join(x[::-1] for x in T["hindi"])}
    for k, f in ALL.items():
        a, n = f(good, T); assert a == n, f"checker rejects a perfect answer: {k} {a}/{n}"
        b, n = f(bad, T); assert b < 0.95 * n and (k in ("order", "rows") or b == 0), f"checker accepts a broken answer: {k} {b}/{n}"
    assert merged({**good, "merged": asHtml}, T)[0] == len(T["merged"]), "HTML tables are allowed in Markdown"


if __name__ == "__main__":
    self_test(); print("pdf-to-markdown: checker ok")
