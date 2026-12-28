"""Compares each answer with the names that count for that kind of file. Tools write the same type in several ways, so all of them count."""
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
    """A file missing from the answer is wrong. A file answered with null means the tool said it doesn't know."""
    tidy = lambda x: x.split(";")[0].strip().lower() if isinstance(x, str) else x
    return sum(f in got and tidy(got[f]) in w["ok"] for f, w in want.items()), len(want)


def score(out, inputs):
    return {g: right(read(out / f"{g}.json"), want) for g, want in truth(inputs).items()}


def self_test():
    d = pathlib.Path(__file__).parent / "inputs"
    for g, want in truth(d).items():
        assert {p.name for p in (d / g).iterdir()} == set(want), f"files and answers don't line up in {g}"
        assert right({f: w["ok"][-1] for f, w in want.items()}, want)[0] == len(want), "rejects a perfect answer"
        assert right({f: "application/octet-stream" for f in want}, want)[0] == right({}, want)[0] == 0, "accepts no answer"
    assert right({"01": "Text/HTML; charset=utf-8"}, {"01": {"ok": ["text/html"]}}) == (1, 1)


if __name__ == "__main__":
    self_test(); print("checker ok")
