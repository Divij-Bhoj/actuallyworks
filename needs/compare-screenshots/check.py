"""Counts the pairs a tool judged right: a real change has to be reported, and a page that was only drawn differently has to pass."""
import json, pathlib


def truth(inputs):
    return json.loads((inputs / "truth.txt").read_text(encoding="utf-8"))


def read(path):
    try:
        got = json.loads(path.read_text(encoding="utf-8", errors="replace"))
        return got if isinstance(got, dict) else {}
    except (OSError, ValueError):
        return {}


def right(got, want):
    count = lambda changed: (sum(got.get(p) is changed for p, w in want.items() if w["changed"] is changed), sum(w["changed"] is changed for w in want.values()))
    return {"found": count(True), "passed": count(False)}


def score(out, inputs):
    return right(read(out / "pairs.json"), truth(inputs))


def self_test():
    d = pathlib.Path(__file__).parent / "inputs"; T = truth(d); found, passed = (sum(w["changed"] is x for w in T.values()) for x in (True, False))
    perfect = {p: w["changed"] for p, w in T.items()}
    assert right(perfect, T) == {"found": (found, found), "passed": (passed, passed)}, "rejects a perfect answer"
    assert right({p: True for p in T}, T) == {"found": (found, found), "passed": (0, passed)}, "accepts a tool that always sees a change"
    assert right({p: False for p in T}, T) == {"found": (0, found), "passed": (passed, passed)}, "accepts a tool that never does"
    assert right({}, T) == {"found": (0, found), "passed": (0, passed)}, "accepts no answer"
    for p, w in T.items():
        a, b = ((d / "pairs" / f"{p}-{s}.png").read_bytes() for s in ("before", "after"))
        assert (a == b) == (w["what"] == "the same page saved twice"), f"pair {p} isn't what it should be"


if __name__ == "__main__":
    self_test(); print("checker ok")
