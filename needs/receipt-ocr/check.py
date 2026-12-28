"""A line item counts when both its name and its price were read exactly. Spaces and capitals don't matter.
Tools return text in different orders, so the check doesn't ask for the name and price to be on one line."""
import json, pathlib, re, unicodedata
sq = lambda s: re.sub(r"\s+", "", unicodedata.normalize("NFKC", s).lower())


def price(t, p):   # 12.50 must not be found inside 112.50 or 12.507, and a decimal comma is fine
    return len(re.findall(r"(?<![\d.,])" + re.escape(p).replace(r"\.", r"\s?[.,]\s?") + r"(?!\d)", t))


def score_docs(docs, T):
    r = {"clean": [0, 0], "photo": [0, 0], "totals": [0, 0]}
    for n, t in T.items():
        for kind, key in (("print", "clean"), ("photo", "photo")):
            raw = docs.get(f"{n}-{kind}", ""); s = sq(raw)
            r[key][0] += sum(sq(a) in s and price(raw, p) > 0 for a, p in t["items"]); r[key][1] += len(t["items"])
            # The total is printed twice, as the total and as the card payment. Both must be right.
            r["totals"][0] += price(raw, t["total"]) >= 2; r["totals"][1] += 1
    return {k: tuple(v) for k, v in r.items()}


def score(out, inputs):
    return score_docs({p.stem: p.read_text(encoding="utf-8", errors="replace") for p in out.glob("receipt*.txt")}, json.loads((inputs / "truth.json").read_text()))


def self_test():
    T = json.loads((pathlib.Path(__file__).parent / "inputs" / "truth.json").read_text())
    good = {f"{n}-{k}": "\n".join(f"{a}   {p}" for a, p in t["items"]) + f"\nTOTAL {t['total']}\nCard {t['total']}" for n, t in T.items() for k in ("print", "photo")}
    assert all(a == b for a, b in score_docs(good, T).values()), "checker rejects a perfect answer"
    boxes = {k: "\n".join(reversed(re.split(r"\s{3,}|\n", v))) for k, v in good.items()}
    assert score_docs(boxes, T)["clean"] == score_docs(good, T)["clean"], "the order of the text must not matter"
    off = {k: re.sub(r"(\d)\b", lambda m: str((int(m[1]) + 1) % 10), v) for k, v in good.items()}
    assert all(a == 0 for a, _ in score_docs(off, T).values()), "one wrong digit must fail the line"
    assert all(a == 0 for a, _ in score_docs({}, T).values()), "an empty answer must score nothing"


if __name__ == "__main__":
    self_test(); print("receipt-ocr: checker ok")
