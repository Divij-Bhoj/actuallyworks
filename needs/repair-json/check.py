"""An answer counts only when it holds exactly the data that went in: same keys, same values, same types."""
import json, pathlib


def truth(inputs):
    return json.loads((inputs / "truth.txt").read_text(encoding="utf-8"))


def read(path):
    try:
        got = json.loads(path.read_text(encoding="utf-8", errors="replace"))
        return got if isinstance(got, list) else []
    except (OSError, ValueError):
        return []


def same(a, b):
    if isinstance(a, bool) or isinstance(b, bool) or a is None or b is None:
        return a is b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return a == b
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(map(same, a, b))
    return a == b


def right(got, want):
    """Each answer is JSON text, or null when the tool gave up."""
    n = 0
    for i, fair in enumerate(want):
        try:
            x = json.loads(got[i])
        except (IndexError, TypeError, ValueError):
            continue
        n += any(same(x, w) for w in fair)
    return n, len(want)


def score(out, inputs):
    return {name: right(read(out / f"{name}.json"), want) for name, want in truth(inputs).items()}


def self_test():
    d = pathlib.Path(__file__).parent / "inputs"
    for name, want in truth(d).items():
        texts = json.loads((d / f"{name}.json").read_text(encoding="utf-8")); assert len(texts) == len(want)
        assert right([json.dumps(w[-1]) for w in want], want)[0] == len(want), "rejects a perfect answer"
        assert right([json.dumps([w[0], 1]) for w in want], want)[0] == 0, "accepts a wrong answer"
        assert right([None] * len(want), want)[0] == right([], want)[0] == 0, "accepts no answer"
        assert right(texts, want)[0] == (len(want) if name == "good" else 0), f"an input in {name} isn't what it should be"
    assert not same(1, True) and not same("1", 1) and same(1, 1.0) and not same({"a": 1}, {"a": 1, "b": None})


if __name__ == "__main__":
    self_test(); print("checker ok")
