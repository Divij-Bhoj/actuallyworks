"""Counts word errors: wrong, missing and extra words, by the usual edit distance. Capitals, punctuation, British or American spelling, and one word written as two are free."""
import json, pathlib, re, unicodedata
SAME = {"colour": "color", "favour": "favor", "centre": "center", "metre": "meter", "metres": "meters", "kilometres": "kilometers", "travelling": "traveling", "traveller": "traveler", "travellers": "travelers", "theatre": "theater", "ok": "okay", "grey": "gray", "programme": "program", "caesium": "cesium", "harbour": "harbor"}


def words(s):
    s = unicodedata.normalize("NFKC", s).lower().replace("’", "'"); s = re.sub(r"[\[(<].*?[\])>]", " ", s)
    s = re.sub(r"is(e|ed|es|ing|ation)\b", r"iz\1", s)
    return [SAME.get(w, w) for w in re.sub(r"[^\w' ]+", " ", s).replace("'", "").split()]


def errors(ref, hyp):
    d = [[i + j if not i or not j else 0 for j in range(len(hyp) + 1)] for i in range(len(ref) + 1)]
    for i, r in enumerate(ref, 1):
        for j, h in enumerate(hyp, 1):
            best = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (r != h))
            if i > 1 and ref[i - 2] + r == h: best = min(best, d[i - 2][j - 1])
            if j > 1 and hyp[j - 2] + h == r: best = min(best, d[i - 1][j - 2])
            d[i][j] = best
    return d[-1][-1]


def score_docs(docs, T):
    r, per = {}, {}
    for kind in ("quiet", "noisy"):
        n = bad = 0
        for c, t in T.items():
            ref = words(t); e = min(errors(ref, words(docs.get(f"{c}-{kind}", ""))), len(ref)); n += len(ref); bad += e; per[f"{c}-{kind}"] = e
        r[kind] = (round(100 * (1 - bad / n), 1), 100)
    return {**r, "details": {"word_errors": per, "words": sum(len(words(t)) for t in T.values())}}


def score(out, inputs):
    return score_docs({p.stem: p.read_text(encoding="utf-8", errors="replace") for p in out.glob("clip*.txt")}, json.loads((inputs / "truth.json").read_text())["text"])


def self_test():
    T = {"clip01": "The travellers organised a trip to the harbour", "clip02": "Its colour is grey"}
    q = lambda f: score_docs({f"{c}-{k}": f(t) for c, t in T.items() for k in ("quiet", "noisy")}, T)
    assert q(lambda t: t.upper() + ".")["quiet"][0] == 100, "capitals and punctuation must be free"
    assert q(lambda t: t.replace("travellers organised", "travelers, organized"))["quiet"][0] == 100, "American spelling must be free"
    assert errors(words("dragon flies cannot"), words("dragonflies can not")) == 0, "one word written as two must be free"
    assert errors(words("dragon flies cannot"), words("dragon flies can")) == 1 and errors(words("radioactive caesium"), words("radioactive cesium")) == 0
    assert errors("a b c d".split(), "a x c".split()) == 2 and errors([], ["a"]) == 1 and errors(["a"], []) == 1
    assert q(lambda t: "")["quiet"][0] == 0, "silence must score nothing"
    one = q(lambda t: t.replace("harbour", "arbour").replace("grey", "great")); assert one["quiet"][0] == round(100 * (1 - 2 / 12), 1), one
    assert q(lambda t: " ".join(reversed(t.split())))["quiet"][0] < 40, "shuffled words must fail"
    I = pathlib.Path(__file__).parent / "inputs-generated" / "truth.json"
    if I.exists():
        R = json.loads(I.read_text())["text"]; assert len(R) == 10 and score_docs({f"{c}-{k}": t for c, t in R.items() for k in ("quiet", "noisy")}, R)["noisy"][0] == 100


if __name__ == "__main__":
    self_test(); print("speech-to-text: checker ok")
