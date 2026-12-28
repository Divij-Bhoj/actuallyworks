"""Counts how often the first match a tool gives is the right name."""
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
    return sum(g == w for g, w in zip(got, want)), len(want)


def score(out, inputs):
    return {name: right(read(out / f"{name}.json"), want) for name, want in truth(inputs).items()}


def self_test():
    d = pathlib.Path(__file__).parent / "inputs"
    for name, want in truth(d).items():
        x = json.loads((d / f"{name}.json").read_text(encoding="utf-8")); assert len(x["queries"]) == len(want) and set(want) <= set(x["names"])
        assert right(want, want)[0] == len(want), "rejects a perfect answer"
        assert right([None] * len(want), want)[0] == right([], want)[0] == 0, "accepts no answer"
        wrong = [x["names"][(x["names"].index(w) + 1) % len(x["names"])] for w in want]
        assert right(wrong, want)[0] == 0, "accepts the neighbour of the right name"
        assert right(x["queries"], want)[0] == 0, "accepts the query itself"


if __name__ == "__main__":
    self_test(); print("checker ok")
