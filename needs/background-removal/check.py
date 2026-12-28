"""Compares each cut-out with the object's true outline. Overlap is shared area divided by combined area, so both missing
pieces and left-over background cost points. Half-transparent edges count for what they are."""
import json, pathlib
import numpy as np
from PIL import Image
SIZE = (640, 480)


def alpha(p):   # published outputs are already just the mask, as a small grey picture
    im = Image.open(p)
    if im.mode != "L":
        im = im.convert("RGBA").getchannel("A")
    return im if im.size == SIZE else im.resize(SIZE, Image.BOX if im.width % SIZE[0] == 0 else Image.LANCZOS)


arr = lambda im: np.asarray(im, float) / 255


def overlap(a, b):
    return float(np.minimum(a, b).sum() / max(np.maximum(a, b).sum(), 1e-9))


def score_masks(M, T):
    per = {n: round(100 * overlap(M[n], t), 1) if n in M else 0.0 for n, t in T.items()}; v = list(per.values())
    return {"overlap": (round(sum(v) / len(v), 1), 100), "worst": (min(v), 100), "good": (sum(x >= 95 for x in v), len(v)), "details": {"images": per}}


def truth(inputs):
    return {p.stem: arr(alpha(p)) for p in sorted((inputs / "truth").glob("*.png"))}


def pictures(out):
    """An empty or broken file is no answer, so it counts as missing."""
    for p in sorted(out.glob("*.png")):
        try:
            yield p, alpha(p)
        except OSError:
            pass


def score(out, inputs):
    return score_masks({p.stem: arr(m) for p, m in pictures(out)}, truth(inputs))


def publish(out, inputs):
    """The full pictures stay on the CI run. The repo keeps the mask, which is all the score uses."""
    for p, m in pictures(out):
        m.save(p, optimize=True)


def self_test():
    I = pathlib.Path(__file__).parent / "inputs"; T = truth(I); r = score_masks(T, T); r.pop("details")
    assert len(T) == 10 and all(a == b for a, b in r.values()), "checker rejects a perfect cut-out"
    keep = score_masks({n: np.ones_like(t) for n, t in T.items()}, T); assert keep["overlap"][0] < 45, f"keeping the whole picture must fail: {keep['overlap']}"
    none = score_masks({n: np.zeros_like(t) for n, t in T.items()}, T); assert none["overlap"][0] == 0, "removing everything must score nothing"
    flip = score_masks({n: 1 - t for n, t in T.items()}, T); assert flip["overlap"][0] < 5, "keeping the background instead must fail"
    half = {n: np.where(np.arange(t.shape[1]) < np.nonzero(t.sum(0))[0].mean(), t, 0) for n, t in T.items()}; assert score_masks(half, T)["overlap"][0] < 70, "half an object must cost about half the points"
    box = Image.merge("RGBA", [Image.new("L", (960, 720), 9)] * 3 + [Image.open(I / "truth" / "horse.png")]); box.save("/tmp/aw-horse.png"); a = overlap(arr(alpha("/tmp/aw-horse.png")), T["horse"]); assert a > .999, "a normal PNG with transparency must read the same"


if __name__ == "__main__":
    self_test(); print("background-removal: checker ok")
