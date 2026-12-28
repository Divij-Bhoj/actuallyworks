"""Reads each tool's findings as a list of (kind, name) and compares them with what was planted.

Each output file holds the tool's own report, then the same findings as lines of "@@ kind<TAB>name" (kind is file, export or
package). The small adapters in need.yml only reshape the report into those lines. A live thing counts as a false alarm only when it is named as that kind of dead thing."""
import json, pathlib
KIND = {"files": "file", "exports": "export", "packages": "package"}


def parse(t):
    rows = {tuple(l[3:].split("\t")[:2]) for l in t.splitlines() if l.startswith("@@ ") and "\t" in l}
    return {(k, n.removeprefix("./").removeprefix("/scratch/app/") if k == "file" else n) for k, n in rows}


def score_text(t, T):
    got = parse(t); r, missed, false = {}, [], []
    for key, kind in KIND.items():
        dead = [n for n in T[key] if (kind, n) in got]; r[key] = (len(dead), len(T[key])); missed += [n for n in T[key] if n not in dead]
        false += [n for n in T["live_kind"][key] if (kind, n) in got]
    n = sum(map(len, T["live_kind"].values())); any_found = any(a for a, _ in r.values())
    r["quiet"] = (n - len(false) if any_found else 0, n); r["details"] = {"missed": missed, "false_alarms": false}
    return r


def score(out, inputs):
    T = json.loads((inputs / "truth.json").read_text()); p = out / "app.txt"
    return score_text(p.read_text(errors="replace") if p.exists() else "", T)


def self_test():
    T = json.loads((pathlib.Path(__file__).parent / "inputs-generated" / "truth.json").read_text())
    good = "\n".join(f"@@ {KIND[k]}\t{n}" for k in KIND for n in T[k]); r = score_text(good, T); r.pop("details")
    assert all(a == b for a, b in r.values()), "checker rejects a perfect answer"
    noisy = good + "\n" + "\n".join(f"@@ {KIND[k]}\t{n}" for k in KIND for n in T["live_kind"][k])
    assert score_text(noisy, T)["quiet"][0] == 0, "flagging everything must cost every false alarm"
    r = score_text("", T); r.pop("details"); assert all(a == 0 for a, _ in r.values()), "an empty report must score nothing"
    r = score_text("\n".join(f"@@ export\t{n}" for n in T["files"] + T["packages"]), T); assert r["files"][0] == r["packages"][0] == 0, "the wrong kind must not count"
    app = pathlib.Path(__file__).parent / "inputs-generated" / "app"; src = "\n".join(p.read_text() for p in app.rglob("*.ts") if "node_modules" not in p.parts)
    assert all((app / f).exists() for f in T["files"] + T["live_kind"]["files"]) and all(e in src for e in T["exports"] + T["live_kind"]["exports"]), "the project and the answer key disagree"


if __name__ == "__main__":
    self_test(); print("unused-code: checker ok")
