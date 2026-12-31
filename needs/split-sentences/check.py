"""Scores sentence breaks on facts: did each sentence end up in the right place?

    python check.py            runs the self-test"""
import json, pathlib, re


def clean(s):
    """Normalize whitespace for comparison. Keeps the words; drops stray spacing."""
    return re.sub(r"\s+", " ", str(s)).strip()


def truth(inputs):
    return json.loads((inputs / "truth.json").read_text(encoding="utf-8"))


def read(path):
    """The tool's answer, or nothing when there isn't a usable one."""
    try:
        got = json.loads(path.read_text(encoding="utf-8", errors="replace"))
        return got if isinstance(got, list) else []
    except (OSError, ValueError):
        return []


def right(got, want):
    """How many sentences are right, out of how many."""
    got = [clean(s) for s in got if clean(s)]
    want = [clean(s) for s in want]
    got = got if len(got) == len(want) else got + [None] * max(0, len(want) - len(got))
    return sum(g == w for g, w in zip(got, want)), len(want)


def score(out, inputs):
    """out holds one tool's answers. Returns (right, total) for each measure in need.yml."""
    return {name: right(read(out / f"{name}.json"), want) for name, want in truth(inputs).items()}


def self_test():
    """A perfect answer must get full marks and a broken one must not."""
    T = truth(pathlib.Path(__file__).parent / "inputs")
    for name, want in T.items():
        assert right(want, want) == (len(want), len(want)), f"rejects a perfect answer: {name}"
        # one wrong split at the start shifts everything
        bad = want[:]
        if len(bad) > 1:
            bad = [bad[0] + " " + bad[1]] + bad[2:]
        assert right(bad, want)[0] < len(want), f"accepts a merged answer: {name}"
        assert right([], want)[0] == 0, f"accepts an empty answer: {name}"
        # a split in the wrong place
        if len(want) > 1:
            mid = want[0].split()
            if len(mid) > 2:
                broken = [" ".join(mid[:2]), " ".join(mid[2:])] + want[1:]
                assert right(broken, want)[0] < len(want), f"accepts a wrong break: {name}"


if __name__ == "__main__":
    self_test(); print("checker ok")
