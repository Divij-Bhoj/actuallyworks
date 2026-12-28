"""Scores each tool on facts we know are in the files. No opinions, no AI.

    python check.py            runs the self-test"""
import json, pathlib


def truth(inputs):
    return json.loads((inputs / "truth.json").read_text(encoding="utf-8"))


def read(path):
    """The tool's answer, or nothing when there isn't a usable one. A bad file scores zero, it doesn't stop the run."""
    try:
        got = json.loads(path.read_text(encoding="utf-8", errors="replace"))
        return got if isinstance(got, dict) else {}
    except (OSError, ValueError):
        return {}


def right(got, want):
    """How many values are right, out of how many. In Python 1 == True, so the type has to match too."""
    return sum(k in got and type(got[k]) is type(v) and got[k] == v for k, v in want.items()), len(want)


def score(out, inputs):
    """out holds one tool's answers. Returns (right, total) for each measure in need.yml."""
    return {name: right(read(out / f"{name}.json"), want) for name, want in truth(inputs).items()}


def self_test():
    """Runs before any tool. A perfect answer must get full marks and a broken one must not, or the whole run stops."""
    for name, want in truth(pathlib.Path(__file__).parent / "inputs").items():
        assert right(want, want) == (len(want), len(want)), f"rejects a perfect answer: {name}"
        assert right({k: str(v) + "?" for k, v in want.items()}, want)[0] == 0, f"accepts a broken answer: {name}"
        assert right({}, want)[0] == 0, f"accepts an empty answer: {name}"


if __name__ == "__main__":
    self_test(); print("checker ok")
