"""Reads each tool's Markdown back with a CommonMark + tables parser and compares the structure, not the spelling.
`*` or `-` bullets, `#` or underlined headings, fenced or indented code: all fine, as long as a reader sees the same page."""
import json, pathlib, re, unicodedata, urllib.parse
from markdown_it import MarkdownIt

QUOTES = str.maketrans("‘’“”", "''\"\"")
norm = lambda s: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", s).translate(QUOTES)).strip()
url = lambda u: urllib.parse.unquote(u)


def text(inline):
    return norm("".join(" " if t.type in ("softbreak", "hardbreak") else t.content for t in inline.children or [] if t.type != "html_inline" or t.content.lower().startswith("<br")).replace("<br>", " ").replace("<br/>", " ").replace("<br />", " "))


def read(md):
    P = {"headings": [], "lists": [], "tables": [], "code": [], "inline_code": [], "links": [], "paras": []}
    stack, row, item, inp = [], None, None, None
    for t in MarkdownIt("commonmark").enable("table").parse(md):
        if t.type in ("bullet_list_open", "ordered_list_open"):
            stack.append("ul" if t.type[0] == "b" else "ol")
        elif t.type in ("bullet_list_close", "ordered_list_close"):
            stack.pop()
        elif t.type == "list_item_open":
            item = (stack[-1], len(stack))
        elif t.type == "heading_open":
            inp = ("h", int(t.tag[1]))
        elif t.type == "paragraph_open":
            inp = ("p", 0)
        elif t.type == "tr_open":
            row = []
        elif t.type == "tr_close":
            P["tables"].append(row); row = None
        elif t.type in ("fence", "code_block"):
            P["code"].append([(t.info or "").strip(), t.content.rstrip("\n")])
        elif t.type == "inline":
            s = text(t)
            if row is not None:
                row.append(s)
            elif inp and inp[0] == "h":
                P["headings"].append([inp[1], s])
            elif item and stack:
                P["lists"].append([item[0], item[1], s]); item = None
            elif not stack:
                P["paras"].append(s)
            kids = t.children or []
            for i, c in enumerate(kids):
                if c.type == "code_inline":
                    P["inline_code"].append(norm(c.content))
                if c.type == "link_open":
                    j = next(j for j in range(i, len(kids)) if kids[j].type == "link_close")
                    P["links"].append([norm("".join(" " if k.type in ("softbreak", "hardbreak") else k.content for k in kids[i:j])), url(c.attrs["href"])])
    return P


def count(D, T, key, want):
    return sum(want(D[r[0]], r) for r in T[key]), len(T[key])


def score_docs(docs, T):
    D = {k: read(v) for k, v in docs.items()}
    c = count(D, T, "code", lambda d, r: any(x[1] == r[2] for x in d["code"])); i = count(D, T, "inline_code", lambda d, r: r[1] in d["inline_code"])
    return {"headings": count(D, T, "headings", lambda d, r: [r[1], norm(r[2])] in d["headings"]),
            "lists": count(D, T, "lists", lambda d, r: [r[1], r[2], norm(r[3])] in d["lists"]),
            "tables": count(D, T, "tables", lambda d, r: [norm(c) for c in r[1]] in d["tables"]),
            "code": (c[0] + i[0], c[1] + i[1]),
            "links": count(D, T, "links", lambda d, r: [norm(r[1]), url(r[2])] in d["links"]),
            "literal": count(D, T, "literal", lambda d, r: norm(r[1]) in d["paras"])}


def load(d):
    return json.loads((d / "truth.json").read_text(encoding="utf-8"))


def score(out, inputs):
    T = load(inputs)
    return score_docs({p.stem: (out / f"{p.stem}.md").read_text(encoding="utf-8", errors="replace") if (out / f"{p.stem}.md").exists() else "" for p in inputs.glob("*.html")}, T)


def self_test():
    T = load(pathlib.Path(__file__).parent / "inputs"); docs = sorted({r[0] for k in T for r in T[k]})
    esc = lambda s: re.sub(r"([\\`*_\[\]<>&|])", r"\\\1", s); good, bad = {}, {}
    for d in docs:
        g = lambda k: [r[1:] for r in T[k] if r[0] == d]; b = []
        b += ["#" * n + " " + esc(s) for n, s in g("headings")]
        L = "\n".join("   " * (n - 1) + ("- " if k == "ul" else "1. ") + (esc(s) if s != "New --quiet flag" else "New `--quiet` flag") for k, n, s in g("lists"))
        rows = ["| " + " | ".join(esc(c) for c in r[0]) + " |" for r in g("tables")]
        if rows: rows.insert(1, "|" + "---|" * len(g("tables")[0][0]))
        b += [L, "\n".join(rows)] + [f"```{l}\n{c}\n```" for l, c in g("code")] + [f"`{c[0]}`" for c in g("inline_code")] + [f"[{esc(t)}](<{u}>)" for t, u in g("links")]
        b += [re.sub(r"^([#+])", r"\\\1", re.sub(r"^(\d+)\.", r"\1\\.", esc(s[0]))) for s in g("literal")]
        good[d] = "\n\n".join(b)
        bad[d] = "\n\n".join([s for _, s in g("headings")] + [s for _, _, s in g("lists")] + [" ".join(r[0]) for r in g("tables")] + [c.replace("\n", " ") for _, c in g("code")]
                             + [t for t, _ in g("links")] + [s[0] for s in g("literal")])
    # A tool can't be blamed for a row whose first column is empty text only, so blank cells are kept in the perfect answer too.
    G, B = score_docs(good, T), score_docs(bad, T)
    wrapped = read("See the [board\nlist](https://example.com/b).\n\n## What's new\n")
    assert wrapped["links"] == [["board list", "https://example.com/b"]], "a link may wrap onto the next line"
    assert wrapped["headings"] == [[2, norm("What’s new")]], "straight and curly quotes are the same heading"
    for k in G:
        assert G[k][0] == G[k][1], f"checker rejects a perfect answer: {k} {G[k]}"
        assert B[k][0] <= B[k][1] / 2, f"checker accepts a broken answer: {k} {B[k]}"


if __name__ == "__main__":
    self_test(); print("html-to-markdown: checker ok")
