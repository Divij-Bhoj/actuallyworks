"""Shared helpers: where things live, how need.yml is read, how inputs are fingerprinted."""
import hashlib, importlib.util, json, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
NEEDS = ROOT / "needs"
WORK = ROOT / "work"


def need_ids():
    return sorted((p.parent.name for p in NEEDS.glob("*/need.yml")), key=lambda n: (load_need(n)["order"], n))


def load_need(need):
    spec = yaml.safe_load((NEEDS / need / "need.yml").read_text(encoding="utf-8"))
    spec["id"] = need; spec.setdefault("order", 999)   # without a number, a test goes to the end of its area
    ids = [t["id"] for t in spec["tools"]]
    assert len(ids) == len(set(ids)), f"{need}: duplicate tool id"
    for i in [need, *ids]:
        assert re.fullmatch(r"[a-z0-9][a-z0-9.-]*", i), f"{need}: bad id {i!r}"
    return spec


def areas():
    """The areas and their wanted tests, from wanted.yml."""
    return yaml.safe_load((ROOT / "wanted.yml").read_text(encoding="utf-8"))


def load_tool(spec, tool):
    return next(t for t in spec["tools"] if t["id"] == tool)


def load_check(need):
    path = NEEDS / need / "check.py"
    s = importlib.util.spec_from_file_location("check_" + need.replace("-", "_"), path)
    m = importlib.util.module_from_spec(s)
    sys.path.insert(0, str(path.parent))
    try:
        s.loader.exec_module(m)
    finally:
        sys.path.pop(0)
    return m


def sha_files(paths, base):
    h = hashlib.sha256()
    for p in sorted(paths):
        h.update(str(p.relative_to(base)).encode() + b"\0" + hashlib.sha256(p.read_bytes()).digest())
    return h.hexdigest()[:16]


def inputs_dir(spec):
    """Inputs are committed when they can be. Fake keys and audio are rebuilt for each run instead."""
    return NEEDS / spec["id"] / ("inputs" if spec.get("inputs", "committed") == "committed" else "inputs-generated")


def inputs_hash(spec):
    d = inputs_dir(spec)
    return sha_files([p for p in d.rglob("*") if p.is_file() and ".git" not in p.relative_to(d).parts], d)


def check_hash(need):
    return hashlib.sha256((NEEDS / need / "check.py").read_bytes()).hexdigest()[:16]


def tool_hash(spec, tool):
    """Changes when the way a tool is installed or run changes, so stale results can't be mistaken for current ones."""
    keep = {k: v for k, v in tool.items() if k not in ("name", "repo", "about", "note", "skips", "install_hint", "caveats")}
    keep["_need"] = {k: spec.get(k) for k in ("apt", "prelude", "timeout", "memory", "repeats")}
    keep["_harness"] = hashlib.sha256((ROOT / "runner" / "harness.sh").read_bytes()).hexdigest()[:16]
    d = NEEDS / spec["id"] / "adapters" / tool["id"]
    extra = sha_files([p for p in d.rglob("*") if p.is_file()], d) if d.is_dir() else ""
    return hashlib.sha256((json.dumps(keep, sort_keys=True) + extra).encode()).hexdigest()[:16]


def load_results(need):
    p = NEEDS / need / "results.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def all_results():
    return [r for r in (load_results(n) for n in need_ids()) if r]
