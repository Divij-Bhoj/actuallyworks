"""A time zone counts when its clocks agree with the right one all through 2027. Some tools merge zones that keep the same time
under one name, such as Europe/Berlin for Stockholm, and that is not a mistake."""
import datetime, functools, json, pathlib, zoneinfo

HOURS = [datetime.datetime(2027, 1, 1, tzinfo=datetime.timezone.utc) + datetime.timedelta(hours=6 * i) for i in range(4 * 365)]


@functools.cache
def clock(zone):
    try:
        z = zoneinfo.ZoneInfo(zone)
    except (zoneinfo.ZoneInfoNotFoundError, ValueError, OSError):
        return None
    return tuple(h.astimezone(z).utcoffset() for h in HOURS)


def truth(inputs):
    return {n: [z for _, z in rows] for n, rows in json.loads((inputs / "truth.txt").read_text(encoding="utf-8")).items()}


def read(path):
    try:
        got = json.loads(path.read_text(encoding="utf-8", errors="replace"))
        return got if isinstance(got, list) else []
    except (OSError, ValueError):
        return []


def right(got, want):
    got = got if len(got) == len(want) else [None] * len(want)
    return sum(isinstance(g, str) and clock(g) is not None and clock(g) == clock(w) for g, w in zip(got, want)), len(want)


def score(out, inputs):
    return {name: right(read(out / f"{name}.json"), want) for name, want in truth(inputs).items()}


def self_test():
    d = pathlib.Path(__file__).parent / "inputs"
    for name, want in truth(d).items():
        assert all(clock(w) for w in want), "this computer doesn't know one of the time zones"
        assert len(json.loads((d / f"{name}.json").read_text())) == len(want)
        assert right(want, want)[0] == len(want), "rejects a perfect answer"
        assert right(["Asia/Pyongyang"] * len(want), want)[0] <= 1 and right([None] * len(want), want)[0] == right([], want)[0] == 0, "accepts a wrong answer"
    assert clock("Europe/Berlin") == clock("Europe/Stockholm") and clock("America/Denver") != clock("America/Phoenix") and clock("nowhere") is None


if __name__ == "__main__":
    self_test(); print("checker ok")
