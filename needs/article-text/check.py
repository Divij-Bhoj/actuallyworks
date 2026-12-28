"""Counts article sentences that came through and clutter sentences that were left behind."""
import html, json, pathlib, re, unicodedata


def norm(s):
    s = html.unescape(re.sub(r"</?[a-zA-Z][^>]*>", " ", s))
    return re.sub(r"[^\w]+", " ", unicodedata.normalize("NFKC", s).lower().replace("_", " ")).strip()


def score_docs(docs, T):
    kept = total = left = clutter = whole = 0
    for name, sents in T["article"].items():
        t = f" {norm(docs.get(name, ''))} "
        k = sum(f" {norm(s)} " in t for s in sents); kept += k; total += len(sents)
        c = T["clutter"][name]; l = sum(f" {norm(s)} " not in t for s in c)
        # An empty answer leaves out all the clutter too. That earns nothing.
        left += l if k else 0; clutter += len(c); whole += k == len(sents) and l == len(c)
    return {"kept": (kept, total), "clean": (left, clutter), "perfect": (whole, len(T["article"]))}


def load(d):
    return json.loads((d / "truth.json").read_text(encoding="utf-8"))


def score(out, inputs):
    T = load(inputs)
    return score_docs({n: (out / f"{n}.txt").read_text(encoding="utf-8", errors="replace") if (out / f"{n}.txt").exists() else "" for n in T["article"]}, T)


def self_test():
    T = load(pathlib.Path(__file__).parent / "inputs"); A, C = T["article"], T["clutter"]
    full = lambda r: all(a == b for a, b in r.values())
    assert full(score_docs({n: "\n".join(s) for n, s in A.items()}, T)), "checker rejects a perfect answer"
    everything = score_docs({n: "\n".join(A[n] + C[n]) for n in A}, T)
    assert everything["kept"][0] == everything["kept"][1] and everything["clean"][0] == 0, "a page with all its clutter must not look clean"
    assert all(v[0] == 0 for v in score_docs({}, T).values()), "an empty answer must score nothing"
    half = score_docs({n: "\n".join(x[: len(x) // 2] for x in s) for n, s in A.items()}, T)
    assert half["kept"][0] == 0, "cut-off sentences must not count"
    for n in A:   # the pages themselves must contain every sentence we ask for
        t = norm((pathlib.Path(__file__).parent / "inputs" / f"{n}.html").read_text(encoding="utf-8"))
        assert all(norm(s) in t for s in A[n] + C[n]), f"{n}: a sentence is missing from the page"


if __name__ == "__main__":
    self_test(); print("article-text: checker ok")
