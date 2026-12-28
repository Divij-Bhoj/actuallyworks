"""Counts how many texts got the right language. Codes are compared after folding the ways tools write the same language."""
import json, pathlib

SAME = {"ara": "ar", "arb": "ar", "bul": "bg", "ben": "bn", "ces": "cs", "cze": "cs", "dan": "da", "deu": "de", "ger": "de", "ell": "el", "gre": "el", "eng": "en", "spa": "es", "est": "et", "ekk": "et",
        "fas": "fa", "pes": "fa", "prs": "fa", "per": "fa", "fin": "fi", "fra": "fr", "fre": "fr", "heb": "he", "iw": "he", "hin": "hi", "hun": "hu", "ita": "it", "jpn": "ja", "kor": "ko", "lit": "lt", "lav": "lv", "lvs": "lv",
        "nld": "nl", "dut": "nl", "nob": "no", "nno": "no", "nor": "no", "nb": "no", "nn": "no", "pol": "pl", "por": "pt", "ron": "ro", "rum": "ro", "rus": "ru", "slk": "sk", "slo": "sk", "swe": "sv", "tam": "ta", "tha": "th",
        "tur": "tr", "ukr": "uk", "urd": "ur", "vie": "vi", "cmn": "zh", "zho": "zh", "chi": "zh", "yue": "zh", "wuu": "zh"}


def code(x):
    x = str(x or "").lower().replace("_", "-").split("-")[0]
    return SAME.get(x, x)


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
    return sum(code(g) == w for g, w in zip(got, want)), len(want)


def score(out, inputs):
    return {name: right(read(out / f"{name}.json"), want) for name, want in truth(inputs).items()}


def self_test():
    d = pathlib.Path(__file__).parent / "inputs"; T = truth(d)
    for name, want in T.items():
        texts = json.loads((d / f"{name}.json").read_text(encoding="utf-8"))
        assert len(texts) == len(want) and len(set(texts)) == len(texts), f"texts and answers don't line up: {name}"
        assert right(want, want)[0] == len(want), "rejects a perfect answer"
        assert right(want[1:] + want[:1], want)[0] == 0, "accepts every answer moved by one"
        assert right([], want)[0] == right(["und"] * len(want), want)[0] == 0, "accepts no answer"
    assert code("zh-cn") == code("zh_TW") == code("cmn") == "zh" and code("nb") == "no" and code("pt-BR") == "pt"


if __name__ == "__main__":
    self_test(); print("checker ok")
