"""Counts the tokens each tool saved, and which of the 40 planted facts a reader could still see.
A fact is a few strings that must all still be there, such as an error code and its line number. Wording and layout are free."""
import json, pathlib, re
ENC = None


def tokens(s):
    global ENC
    if ENC is None:
        import tiktoken; ENC = tiktoken.get_encoding("o200k_base")
    return len(ENC.encode(s, disallowed_special=()))


def has(text, part):
    return re.search((r"(?<![\w])" if part[0].isalnum() else "") + re.escape(part) + (r"(?!\w)" if part[-1].isalnum() else ""), text) is not None


def raw(case):
    return (case / "stderr.txt").read_text(encoding="utf-8") + (case / "stdout.txt").read_text(encoding="utf-8")


def score_docs(docs, inputs):
    F = json.loads((inputs / "facts.json").read_text()); kept = 0; cuts = []; per = {}
    for name, facts in F.items():
        r = raw(inputs / name); t = docs.get(name, ""); b = tokens(r)
        # No output at all saves nothing: the agent would have to run the command again.
        a = tokens(t) if t.strip() else b
        k = [all(has(t, p) for p in f) for f in facts]
        kept += sum(k); cuts.append(1 - a / b)
        per[name] = {"before": b, "after": a, "kept": f"{sum(k)}/{len(k)}", "lost": [" + ".join(f) for f, ok in zip(facts, k) if not ok]}
    return {"facts": (kept, sum(map(len, F.values()))), "saved": (max(0, round(100 * sum(cuts) / len(cuts), 1)), 100), "details": {"cases": per}}


def score(out, inputs):
    names = json.loads((inputs / "facts.json").read_text())
    return score_docs({n: (out / f"{n}.txt").read_text(encoding="utf-8", errors="replace") if (out / f"{n}.txt").exists() else "" for n in names}, inputs)


def self_test():
    I = pathlib.Path(__file__).parent / "inputs"; F = json.loads((I / "facts.json").read_text())
    assert sum(map(len, F.values())) == 40, "there must be 40 planted facts"
    same = score_docs({n: raw(I / n) for n in F}, I)
    assert same["facts"][0] == 40, f"a planted fact is missing from the recorded output: {same['details']}"
    assert same["saved"][0] == 0, "passing the output through must save nothing"
    ideal = score_docs({n: "\n".join(" ".join(f) for f in fs) for n, fs in F.items()}, I)
    assert ideal["facts"][0] == 40 and ideal["saved"][0] > 90, "a short answer with every fact must do well"
    none = score_docs({}, I); assert none["facts"][0] == 0 and none["saved"][0] == 0, "an empty answer must not count as a saving"
    vague = score_docs({n: "The command failed. See the log." for n in F}, I)
    assert vague["facts"][0] == 0, "a vague summary must keep no facts"


if __name__ == "__main__":
    self_test(); print("command-output: checker ok")
