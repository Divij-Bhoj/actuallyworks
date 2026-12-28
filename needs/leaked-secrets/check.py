"""Each planted key and each harmless look-alike lives in its own file. A tool has reported one when its findings name that file."""
import json, pathlib, re


def names(text, path):
    return re.search(r"(?<![\w.-])(?:[\w./-]*/)?" + re.escape(path) + r"(?![\w-]|\.\w)", text) is not None


def score_text(t, T):
    f = {k: [p for p in T[k] if names(t, p)] for k in ("secrets", "history", "harmless")}
    # Saying nothing raises no false alarms either. That earns nothing.
    quiet = len(T["harmless"]) - len(f["harmless"]) if f["secrets"] else 0
    return {"found": (len(f["secrets"]), len(T["secrets"])), "history": (len(f["history"]), len(T["history"])), "quiet": (quiet, len(T["harmless"])),
            "details": {"missed": [p for p in T["secrets"] + T["history"] if p not in f["secrets"] + f["history"]], "false_alarms": f["harmless"]}}


def score(out, inputs):
    T = json.loads((inputs / "truth.json").read_text()); p = out / "repo.txt"
    return score_text(p.read_text(errors="replace") if p.exists() else "", T)


def publish(out, inputs):
    """Fake or not, key-shaped strings are masked before the outputs go into the repo."""
    vals = json.loads((inputs / "truth.json").read_text())["values"]
    # The random-looking runs inside each value too, because a tool may print the key without the "NAME=" in front of it.
    vals = sorted({*vals, *(x for v in vals for x in re.findall(r"[A-Za-z0-9+/_\-]{16,}", v) if re.search(r"\d", x) and re.search(r"[a-z]", x))}, key=len, reverse=True)
    for p in out.rglob("*"):
        if p.is_file() and p.name != "_run.json":
            t = p.read_text(errors="replace")
            for v in vals: t = t.replace(v, v[:4] + "[masked]")
            t = re.sub(r"(AKIA|ghp_|github_pat_|sk_live_|xox[bp]-|SG\.|AIza|sk-proj-|sk-ant-|npm_|glpat-|pypi-|hf_)[A-Za-z0-9_\-.]{12,}|\bAC[0-9a-f]{32}", lambda m: (m[1] or "AC") + "[masked]", t)
            p.write_text(re.sub(r"(?s)(-----BEGIN [A-Z ]*PRIVATE KEY-----).*?(-----END|\"|\Z)", r"\1[masked]\2", t))


def self_test():
    T = json.loads((pathlib.Path(__file__).parent / "inputs-generated" / "truth.json").read_text()); n = {k: len(v) for k, v in T.items()}
    r = score_text("\n".join(f'{{"File": "/scratch/repo/{p}", "Line": 3}}' for p in T["secrets"] + T["history"]), T)
    assert r["found"][0] == n["secrets"] and r["history"][0] == n["history"] and r["quiet"][0] == n["harmless"], "checker rejects a perfect answer"
    r = score_text("\n".join(f"{p}:1: secret" for k in ("secrets", "history", "harmless") for p in T[k]), T)
    assert r["quiet"][0] == 0, "flagging everything must cost every false alarm"
    r = score_text("", T); assert r["found"][0] == r["quiet"][0] == 0, "an empty report must score nothing"
    r = score_text("\n".join(p for p in T["harmless"]), T); assert r["found"][0] == r["history"][0] == 0, "naming harmless files must find nothing"


if __name__ == "__main__":
    self_test(); print("leaked-secrets: checker ok")
