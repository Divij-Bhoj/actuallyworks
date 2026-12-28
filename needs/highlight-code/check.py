"""Reads each tool's HTML and asks, for every marked piece of code, whether all of it was labelled as what it is.
Each tool has its own names for the labels, so they are first turned into the same four: comment, string, keyword, number."""
import html.parser, json, pathlib, re

# Pygments and Chroma share short names. The first match wins, so the longer names come first.
SHORT = [(r"si|n[a-z]?|nv.|[opgw]|gh|err|esc", "p"), (r"ow", "k"), (r"cp|cpf", "k"), (r"c|ch|cm|c1|cs|cd", "c"), (r"s[a-z0-9]?|dl|ld", "s"), (r"m[a-z]?|il", "n"), (r"k[a-z]?", "k")]
PRISM = {"comment": "c", "prolog": "c", "string": "s", "char": "s", "template-string": "s", "triple-quoted-string": "s", "string-interpolation": "s", "regex": "s", "attr-value": "s", "url": None, "raw-string": "s", "text-block": "s",
         "interpolation": "p", "number": "n", "keyword": "k", "operator": "k", "boolean": "k", "atrule": None, "rule": "k", "function": "p", "class-name": "p", "property": "p", "variable": "p", "lifetime-annotation": "p", "parameter": "p", "selector": "p"}
HLJS = {"comment": "c", "doctag": "c", "quote": "c", "string": "s", "regexp": "s", "char": "s", "subst": "p", "number": "n", "keyword": "k", "literal": "k", "title": "p", "attr": "p", "attribute": "p", "variable": "p", "property": "p", "params": "p",
        "built_in": "p", "symbol": "p", "selector-class": "p", "meta": None, "type": "p"}
STARRY = {"c": "c", "s": "s", "pds": "s", "sr": "s", "cce": "s", "sre": "s", "k": "k", "kos": "p", "c1": "n", "s1": "p", "en": "p", "v": "p", "smi": "p", "smw": "p", "e": "p", "ent": "p", "pse": None}
SCOPES = [("comment", "c"), ("punctuation.definition.comment", "c"), ("string", "s"), ("constant.character", "s"), ("constant.numeric", "n"), ("storage.type.number", "n"), ("keyword.other.unit", "n"), ("keyword", "k"), ("storage", "k"), ("constant.language", "k"),
          ("meta.template.expression", "p"), ("meta.interpolation", "p"), ("meta.embedded", "p"), ("meta.fstring", None), ("variable", "p"), ("entity", "p"), ("support", "p")]


def kind(cls):
    """The label a list of class names stands for, or None when it says nothing either way."""
    for c in cls:
        if c.startswith("tm:"):   # a TextMate scope, which Shiki uses
            k = next((k for s, k in SCOPES if c[3:].startswith(s)), None)
        elif c.startswith("hljs-"):
            k = HLJS.get(c[5:])
        elif c.startswith("pl-"):
            k = STARRY.get(c[3:])
        elif "token" in cls:
            k = PRISM.get(c)
        else:
            k = next((k for p, k in SHORT if re.fullmatch(p, c)), None)
        if k:
            return k


class Reader(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.text, self.kinds, self.open = [], [], []

    def handle_starttag(self, tag, attrs):
        if tag not in ("br", "meta", "link"):
            self.open.append((tag, kind((dict(attrs).get("class") or "").split())))

    def handle_endtag(self, tag):
        while self.open and self.open.pop()[0] != tag:
            pass

    def handle_data(self, d):
        k = next((k for _, k in reversed(self.open) if k), "p")
        self.text.append(d); self.kinds += [k] * len(d)


def right(page, code, marks):
    """{kind: (right, total)}. A piece counts when every visible character of it has the right label."""
    r = Reader(); r.feed(page); r.close(); text = "".join(r.text); at = text.find(code.strip("\n")); skip = len(code) - len(code.lstrip("\n"))
    got = {k: [0, 0] for k in "cskp"}
    for k, a, b in marks:
        at_ = [i for i in range(a, b) if not code[i].isspace() and (k != "n" or code[i].isalnum())]
        seen = [r.kinds[at + i - skip] for i in at_] if at >= 0 else ["?"]
        # Tools rightly colour the parts of a regular expression, so only its slashes have to be text. A plain name may be shown as a constant.
        ok = seen[0] == seen[-1] == "s" and "c" not in seen if k == "r" else set(seen) <= {"p", "n"} if k == "p" else set(seen) == {k}
        box = got[{"n": "k", "r": "s"}.get(k, k)]; box[1] += 1; box[0] += ok
    return got


def score(out, inputs):
    T = json.loads((inputs / "truth.json").read_text()); total = {k: [0, 0] for k in "cskp"}
    for lang, marks in T.items():
        p = out / f"{lang}.html"; got = right(p.read_text(encoding="utf-8", errors="replace") if p.exists() else "", (inputs / f"{lang}.txt").read_text(encoding="utf-8"), marks)
        for k in total:
            total[k] = [a + b for a, b in zip(total[k], got[k])]
    return {name: tuple(total[k]) for name, k in (("comments", "c"), ("strings", "s"), ("words", "k"), ("plain", "p"))}


def self_test():
    d = pathlib.Path(__file__).parent / "inputs"; T = json.loads((d / "truth.json").read_text()); esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    styles = {"hljs": {"c": "hljs-comment", "r": "hljs-regexp", "s": "hljs-string", "k": "hljs-keyword", "n": "hljs-number"}, "prism": {"c": "token comment", "r": "token regex", "s": "token string", "k": "token keyword", "n": "token number"},
              "pygments": {"c": "c1", "r": "sr", "s": "s2", "k": "kd", "n": "mi"}, "starry": {"c": "pl-c", "r": "pl-sr", "s": "pl-s", "k": "pl-k", "n": "pl-c1"}, "shiki": {"c": "tm:comment.line", "r": "tm:string.regexp", "s": "tm:string.quoted", "k": "tm:storage.type", "n": "tm:constant.numeric"}}
    for lang, marks in T.items():
        code = (d / f"{lang}.txt").read_text(encoding="utf-8")

        def paint(names):
            o, at = "", 0
            for k, a, b in marks:
                o += esc(code[at:a]) + (f'<span class="{names[k]}">{esc(code[a:b])}</span>' if k in names else esc(code[a:b])); at = b
            return f"<pre><code>{o}{esc(code[at:])}</code></pre>"
        for name, names in styles.items():
            assert all(a == b for a, b in right(paint(names), code, marks).values()), f"rejects a perfect answer: {lang}, {name}"
        none = right(f"<pre>{esc(code)}</pre>", code, marks); assert none["c"][0] == none["s"][0] == none["k"][0] == 0, "accepts plain text"
        allc = right(f'<pre class="c">{esc(code)}</pre>', code, marks); assert allc["s"][0] == allc["k"][0] == allc["p"][0] == 0, "accepts everything as a comment"
        assert sum(a for a, _ in right("", code, marks).values()) == 0
    x = 'a = f"x {b}"\n'; ok = 'a = <span class="sa">f</span><span class="s2">"x </span><span class="si">{</span><span class="n">b</span><span class="si">}</span><span class="s2">"</span>'
    assert right(ok, x, [["s", 6, 8], ["p", 9, 10]]) == {"c": [0, 0], "s": [1, 1], "k": [0, 0], "p": [1, 1]}
    nested = '<span class="hljs-string">`x ${<span class="hljs-subst">b</span>}`</span>'; assert right(nested, "`x ${b}`", [["p", 5, 6]])["p"] == [1, 1]


if __name__ == "__main__":
    self_test(); print("checker ok")
