"""Turns scores into picks, using only the rules written in need.yml before any tool ran.

Three kinds of job:
  weakest: [a, b, c]   the pick is the tool whose worst measure is best (then second worst, and so on)
  most: a              the highest value of one measure
  fastest: true        the least time
`require: {a: 0.9}` drops tools below 90% on a measure first. Values within MARGIN count as equal.
Nobody wins with a zero. If tools are still equal, a tool at least ten times as fast as the rest wins. Otherwise: no clear winner."""
MARGIN = 0.02
FASTER = 10   # the same tool has differed by 2.6 times between GitHub's machines, so two tools could seem 7 times apart by luck


def share(s):
    """A score as a 0..1 share, or None when the tool doesn't offer this."""
    return None if s is None else s["value"] / s["of"]


def vector(tool, job):
    ms = job.get("weakest") or ([job["most"]] if job.get("most") else [])
    v = [(share(tool["scores"].get(m)), m) for m in ms]
    return None if any(x is None for x, _ in v) else sorted(v)


def eligible(tool, job):
    if not tool.get("scores") or tool.get("tuned"):
        return False
    return vector(tool, job) is not None and all((share(tool["scores"].get(m)) or 0) >= lo for m, lo in job.get("require", {}).items())


def narrow(tools, job):
    left, n = list(tools), len(vector(tools[0], job)) if tools else 0
    for k in range(n):
        best = max(vector(t, job)[k][0] for t in left)
        left = [t for t in left if vector(t, job)[k][0] >= best - job.get("margin", MARGIN) - 1e-9]
    return left


def by_speed(tools):
    """The fastest tool and any too close to it to tell apart."""
    best = max(min(t["seconds"] for t in tools), 0.001)
    return [t for t in tools if t["seconds"] < FASTER * best]


def pct(x):
    p = x * 100
    return f"{p:.0f}%" if abs(p - round(p)) < 0.05 else f"{p:.1f}%"


def because(win, rest, job, labels, level):
    """level: the tools whose scores were as good, when speed had to decide."""
    v = vector(win, job)
    if job.get("fastest"):
        return f"{win['seconds']:g} s per file, the fastest that met the bar"
    low, m = v[0]
    if job.get("most"):
        text = f"{pct(low)} {labels[m].lower()}"
    elif low >= 0.9995:
        text = "full marks on every check"
    else:
        text = f"nothing below {pct(low)} (its weakest: {labels[m].lower()})"
    if level:
        return text + f". {level[0]['name'] if len(level) == 1 else str(len(level)) + ' others'} did as well but took longer than its {win['seconds']:g} s per file"
    if rest:
        nxt = max(rest, key=lambda t: order_key(t, job))
        for (a, _), (b, nm) in zip(v, vector(nxt, job)):   # the first place where the two part ways
            if a - b > job.get("margin", MARGIN) + 1e-9:
                mine = share(win["scores"][nm]); more = "" if job.get("most") else f" on {labels[nm].lower()}" + (f", against {pct(mine)}" if mine > b else "")
                return text + f". The next best, {nxt['name']}, got {pct(b)}{more}"
    return text


def order_key(t, job):
    """Rounded to the margin, so a hair's difference on the worst measure doesn't outrank a clear one further on."""
    m = job.get("margin", MARGIN)
    return [round(x / m) for x, _ in vector(t, job)] + [x for x, _ in vector(t, job)]


def judge(job, tools, labels):
    ok = [t for t in tools if eligible(t, job)]
    out = {"id": job["id"], "label": job["label"], "winner": None, "tied": [], "because": ""}
    if not ok:
        out["because"] = "no tool met the bar for this job"
        return out
    if not job.get("fastest") and max(vector(t, job)[0][0] for t in ok) <= 0:
        out["because"] = "every tool scored zero on at least one part of it"
        return out
    good = ok if job.get("fastest") else narrow(ok, job)
    left = by_speed(good); level = [t for t in good if t not in left]
    if len(left) > 1:
        out["tied"] = [t["id"] for t in sorted(left, key=lambda t: -(t["stars"] or 0))]
        out["because"] = f"{len(left)} tools were too close to separate"
        if level and not job.get("fastest"):
            out["because"] += f". {level[0]['name'] if len(level) == 1 else str(len(level)) + ' others'} did as well but took at least ten times as long"
        return out
    out["winner"] = left[0]["id"]
    out["because"] = because(left[0], [t for t in ok if t is not left[0]], job, labels, level)
    return out


def most_starred(tools, jobs, verdicts, labels):
    pool = [t for t in tools if t.get("stars") and not t.get("tuned")]
    if not pool:
        return None
    t = max(pool, key=lambda t: t["stars"]); job, v = jobs[0], verdicts[0]
    out = {"tool": t["id"], "stars": t["stars"], "won": v["winner"] == t["id"], "tied": t["id"] in v["tied"], "slower": False}
    ok = [o for o in tools if eligible(o, job)]
    out["slower"] = not out["won"] and not out["tied"] and not job.get("fastest") and t in ok and t in narrow(ok, job)
    if out["won"]:
        out["how"] = "Won"
    elif out["tied"]:
        out["how"] = "Tied for first"
    elif out["slower"]:
        w = min((o for o in tools if o["id"] in [v["winner"], *v["tied"]]), key=lambda o: o["seconds"])
        out["how"] = f"As good as {'the winner' if v['winner'] else 'the best'}, but slower ({t['seconds']:g} s against {w['seconds']:g} s)"
    elif not t.get("scores"):
        out["how"] = f"Didn't run: {t['status']}"
    elif vector(t, job) is None:
        gap = [m for m in job.get("weakest", [job.get("most")]) if t["scores"].get(m) is None]
        out["how"] = "Doesn't offer " + ", ".join(labels[m].lower() for m in gap)
    else:
        short = [(m, lo) for m, lo in job.get("require", {}).items() if (share(t["scores"].get(m)) or 0) < lo]
        x, m = (share(t["scores"][short[0][0]]), short[0][0]) if short else vector(t, job)[0]
        better = [o for o in ok if order_key(o, job) > order_key(t, job)]
        whole = len(ok) == sum(bool(o.get("scores")) and not o.get("tuned") for o in tools)
        place = "" if short else f"No. {max(len(better), 1) + 1} of the {len(ok)}{'' if whole else ' that do all of it'}. "
        out["how"] = f"{place}{pct(x)} on {labels[m].lower()}" + (f", under the {pct(short[0][1])} this job asks for" if short else "")
    return out


def self_test():
    T = lambda i, a, b, s, stars=1, **k: {"id": i, "name": i, "scores": {"a": {"value": a, "of": 10}, "b": None if b is None else {"value": b, "of": 10}},
                                    "seconds": s, "stars": stars, "status": "ok", **k}
    J = {"id": "j", "label": "j", "weakest": ["a", "b"]}; L = {"a": "A", "b": "B"}
    assert judge(J, [T("x", 10, 5, 1), T("y", 7, 7, 1)], L)["winner"] == "y", "worst measure must decide"
    assert judge(J, [T("x", 10, None, 1), T("y", 1, 1, 1)], L)["winner"] == "y", "a tool that doesn't offer a measure can't win on it"
    r = judge(J, [T("x", 9, 9, 1), T("y", 9, 9, 1.1)], L)
    assert r["winner"] is None and set(r["tied"]) == {"x", "y"}, "a near tie must be no clear winner"
    assert judge(J, [T("x", 9, 9, 1), T("y", 9, 9, 10)], L)["winner"] == "x", "ten times as fast breaks a tie"
    assert judge(J, [T("x", 9, 9, 1), T("y", 9, 9, 6)], L)["winner"] is None, "a gap the machine could cause must not"
    assert judge({**J, "require": {"a": 0.95}}, [T("x", 9, 9, 1), T("y", 10, 1, 1)], L)["winner"] == "y", "the bar must be enforced"
    assert judge(J, [T("x", 9, 9, 1, tuned=True), T("y", 1, 1, 1)], L)["winner"] == "y", "tuned runs can't win"
    r = judge(J, [T("x", 0, 9, 1), T("y", 9, 0, 1)], L)
    assert r["winner"] is None and not r["tied"], "nobody wins with a zero"
    ts = [T("x", 10, 5, 1, 99), T("y", 7, 7, 1, 3)]
    m = most_starred(ts, [J], [judge(J, ts, L)], L)
    assert m["tool"] == "x" and not m["won"] and "50%" in m["how"], m
    ts = [T("x", 9, 9, 50, 99), T("y", 9, 9, 1, 3), T("z", 9, 9, 1.2)]; v = judge(J, ts, L); m = most_starred(ts, [J], [v], L)
    assert set(v["tied"]) == {"y", "z"} and m["slower"] and not m["tied"] and "against 1 s" in m["how"], "a level but far slower tool doesn't share the draw"
    F = {"id": "f", "label": "f", "require": {"a": 0.9}, "fastest": True}
    assert judge(F, [T("x", 9, 9, 1), T("y", 9, 9, 1.6), T("z", 9, 9, 40)], L)["tied"] == ["x", "y"], "only the near-fastest can draw on speed"
    ts = [T("x", 9, 9, 50, 99), T("y", 9, 9, 1, 3)]; m = most_starred(ts, [J], [judge(J, ts, L)], L)
    assert m["slower"] and not m["won"], "matching the winner but slower is not a win, and must be said"


if __name__ == "__main__":
    self_test(); print("rank.py: ok")
