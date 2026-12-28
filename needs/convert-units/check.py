"""An answer is right when it agrees with the exact one to five significant digits, so tools that round for display aren't marked down."""
import json, pathlib


def truth(inputs):
    return json.loads((inputs / "truth.txt").read_text(encoding="utf-8"))


def read(path):
    try:
        got = json.loads(path.read_text(encoding="utf-8", errors="replace"))
        return got if isinstance(got, list) else []
    except (OSError, ValueError):
        return []


def right(got, want):
    got = got if len(got) == len(want) else [None] * len(want)
    return sum(isinstance(g, (int, float)) and not isinstance(g, bool) and abs(g - w) <= 1e-5 * max(abs(w), 1e-9) for g, w in zip(got, want)), len(want)


def score(out, inputs):
    return {name: right(read(out / f"{name}.json"), want) for name, want in truth(inputs).items()}


def self_test():
    d = pathlib.Path(__file__).parent / "inputs"; T = truth(d)
    for name, want in T.items():
        assert len(json.loads((d / f"{name}.json").read_text())) == len(want)
        assert right(want, want)[0] == right([float(f"{w:.6g}") for w in want], want)[0] == len(want), "rejects a perfect answer"
        assert right([w * 1.001 + 0.001 for w in want], want)[0] == right([None] * len(want), want)[0] == right([], want)[0] == 0, "accepts a wrong answer"
    # answers anyone can look up, so the sums above can't be wrong unnoticed
    known = {("everyday", 0): 8.04672, ("everyday", 5): 7.570823568, ("everyday", 8): 4.0468564224, ("everyday", 12): 2.206322, ("temperature", 0): 37, ("temperature", 2): -40, ("temperature", 7): 505.928, ("combined", 0): 177.8, ("combined", 4): 104.60736,
             ("combined", 9): 9, ("combined", 10): 12.5, ("combined", 11): 4.97097, ("lookalikes", 0): 4.54609, ("lookalikes", 3): 31.1034768, ("lookalikes", 7): 37.04, ("lookalikes", 8): 953.67432, ("lookalikes", 11): 3.78429e13}
    assert all(abs(T[a][i] - v) <= 1e-5 * abs(v) for (a, i), v in known.items()), "the sums are wrong"


if __name__ == "__main__":
    self_test(); print("checker ok")
