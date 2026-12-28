"""Installs one tool in a fresh container, cuts the network, and runs it on every input of a need.

    python runner/run_tool.py <need> <tool>

Leaves the raw outputs in work/out/<need>/<tool>/. Needs Docker, so it is meant for CI."""
import json, pathlib, re, shutil, statistics, subprocess, sys, time
from common import ROOT, WORK, NEEDS, load_need, load_tool, inputs_dir, inputs_hash, tool_hash

BASES = {"pypi": "python:3.12-slim-trixie", "npm": "node:24-trixie-slim", "crates": "rust:1-slim-trixie",
         "github": "debian:trixie-slim", "apt": "debian:trixie-slim", "source": "debian:trixie-slim",
         "maven": "maven:3-eclipse-temurin-21"}


def dockerfile(spec, tool):
    kind, _, pkg = tool["from"].partition(":")
    v = str(tool["version"])
    pkg = pkg.replace("{version}", v)
    apt = ["bash", "ca-certificates", "coreutils", "curl", *spec.get("apt", []), *tool.get("apt", [])]
    L = [f"FROM {tool.get('base', BASES[kind])}", "SHELL [\"/bin/bash\", \"-euo\", \"pipefail\", \"-c\"]",
         f"RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends {' '.join(apt)} >/dev/null",
         f"ENV VERSION={v} HOME=/root PIP_ROOT_USER_ACTION=ignore PIP_DISABLE_PIP_VERSION_CHECK=1 PIP_NO_CACHE_DIR=1",
         "WORKDIR /app", "COPY adapter/ /adapter/"]
    if kind == "pypi":
        name, extra = re.fullmatch(r"([^\[]+)(\[.*\])?", pkg).groups()
        idx = " --extra-index-url https://download.pytorch.org/whl/cpu" if tool.get("torch") else ""
        L.append(f"RUN pip install -q{idx} '{name}{extra or ''}=={v}' {' '.join(repr(w) for w in tool.get('with', []))}")
        L.append("RUN pip freeze > /installed.txt")
    elif kind == "npm":
        L.append(f"RUN npm init -y >/dev/null && npm install --no-fund --no-audit --loglevel=error '{pkg}@{v}' {' '.join(tool.get('with', []))}")
        L.append("ENV PATH=/app/node_modules/.bin:$PATH")
        L.append("RUN npm ls --depth=0 > /installed.txt || true")
    elif kind == "crates":
        L.append(f"RUN cargo install '{pkg}' --version '{v}' --locked --root /usr/local 2>&1 | tail -40 | tee /installed.txt")
    elif kind == "github":
        tag = tool.get("tag", "v{version}").replace("{version}", v)
        url = f"https://github.com/{tool['repo']}/releases/download/{tag}/{pkg}"
        L.append(f"RUN mkdir -p /opt/tool && cd /opt/tool && curl -fsSL --retry 3 -o '{pkg}' '{url}' && sha256sum '{pkg}' | tee /installed.txt")
        if pkg.endswith(".deb"):
            L.append(f"RUN apt-get install -y -qq '/opt/tool/{pkg}' >/dev/null")
        elif pkg.endswith((".tar.gz", ".tgz")):
            L.append(f"RUN cd /opt/tool && tar xzf '{pkg}' && find . -type f -perm -u+x ! -name '*.so*' -exec ln -sf \"$PWD/{{}}\" /usr/local/bin/ \\;")
        else:
            L.append(f"RUN install -m755 '/opt/tool/{pkg}' /usr/local/bin/{tool['id']}")
    elif kind == "apt":
        L.append(f"RUN apt-get install -y -qq --no-install-recommends {pkg} >/dev/null && dpkg-query -W {pkg} | tee /installed.txt")
    for k, val in (tool.get("env") or {}).items():
        L.append(f"ENV {k}={json.dumps(str(val))}")
    L.append("COPY setup.sh /setup.sh")
    if tool.get("setup"):
        L.append("RUN bash -euo pipefail /setup.sh")
    L.append("COPY harness/ /harness/")
    if tool.get("warm"):
        # One throwaway run with the network on, so a tool that fetches its models on first use has them.
        L += ["COPY warm/ /warm/", "RUN mkdir -p /tmp/w /fresh && cd /tmp/w && cp -r /warm/* . && export FRESH=/fresh "
              f"IN=/tmp/w/{tool['warm']} OUT=/tmp/w/out.{spec['output']} CASE=warm; (bash /harness/run.sh 2>&1 || echo 'WARM-UP RUN FAILED') | tail -40; rm -rf /tmp/w /fresh/*"]
    return "\n".join(L) + "\n"


def run_script(spec, tool):
    head = "set -e -o pipefail\n" + (spec.get("prelude") or "")
    if "py" in tool:
        return head + "\npython /harness/tool.py\n"
    if "js" in tool:
        return head + "\nnode /app/tool.mjs\n"
    return head + "\n" + tool["run"] + "\n"


def main(need, tool_id):
    spec = load_need(need); tool = load_tool(spec, tool_id)
    out = WORK / "out" / need / tool_id; ctx = WORK / "ctx" / need / tool_id
    for d in (out, ctx):
        shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    out.chmod(0o777)
    src = inputs_dir(spec)
    cases = sorted(str(p.relative_to(src)) for g in spec["cases"] for p in src.glob(g))
    assert cases, f"no inputs in {src}"

    for d in ("harness", "adapter", "warm"):
        (ctx / d).mkdir()
    (ctx / "adapter" / ".keep").touch(); (ctx / "warm" / ".keep").touch()
    ad = NEEDS / need / "adapters" / tool_id
    if ad.is_dir():
        shutil.copytree(ad, ctx / "adapter", dirs_exist_ok=True)
    shutil.copy(ROOT / "runner" / "harness.sh", ctx / "harness" / "harness.sh")
    (ctx / "harness" / "run.sh").write_text(run_script(spec, tool))
    (ctx / "harness" / "cases.txt").write_text("\n".join(cases) + "\n")
    setup = tool.get("setup", "")
    if "py" in tool:
        (ctx / "harness" / "tool.py").write_text("import os; IN, OUT = os.environ['IN'], os.environ['OUT']\n" + tool["py"])
    if "js" in tool:
        js = "const {IN, OUT} = process.env;\n" + tool["js"]
        # ES modules resolve packages from the file's own folder, so the script has to live beside node_modules.
        setup = "cat > /app/tool.mjs <<'AW_EOF'\n" + js + "\nAW_EOF\n" + setup
        tool = {**tool, "setup": setup}
    (ctx / "setup.sh").write_text(setup)
    if tool.get("warm"):
        w = src / tool["warm"]
        (shutil.copytree if w.is_dir() else shutil.copy)(w, ctx / "warm" / tool["warm"])
    (ctx / "Dockerfile").write_text(dockerfile(spec, tool))

    tag = f"aw-{need}-{tool_id}"; meta = {"need": need, "tool": tool_id, "version": str(tool["version"]),
        "inputs_hash": inputs_hash(spec), "tool_hash": tool_hash(spec, load_tool(spec, tool_id)), "status": "ok"}
    t = time.time()
    b = subprocess.run(["docker", "build", "--progress=plain", "-t", tag, str(ctx)], capture_output=True, text=True, timeout=2400)
    log = f"$ docker build  ({time.time() - t:.0f}s, exit {b.returncode})\n" + (b.stdout + b.stderr)[-9000:]
    if b.returncode:
        meta["status"] = "install failed"
    else:
        limit = tool.get("timeout", spec.get("timeout", 120)); reps = tool.get("repeats", spec.get("repeats", 3))
        net = tool.get("network", "none")
        cmd = ["docker", "run", "--rm", "--name", tag, "--network", net, "--memory", str(spec.get("memory", "6g")), "--cpus", "2",
               "--pids-limit", "2048", "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--shm-size", "1g",
               "-e", f"LIMIT={limit}", "-e", f"REPEATS={reps}", "-e", f"EXT={spec['output']}",
               "-v", f"{src}:/in:ro", "-v", f"{out}:/out", tag, "bash", "/harness/harness.sh"]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=tool.get("total", spec.get("total", 1500)))
            log += f"\n$ docker run --network {net}  (exit {r.returncode})\n" + (r.stdout + r.stderr)[-2000:]
        except subprocess.TimeoutExpired:
            subprocess.run(["docker", "kill", tag], capture_output=True)
            meta["status"] = "ran out of time"; log += "\nstopped: over the time limit for the whole job"
        inst = subprocess.run(["docker", "run", "--rm", "--network", "none", tag, "cat", "/installed.txt"], capture_output=True, text=True).stdout
        (out / "_installed.txt").write_text(inst)
        ms = {}
        if (out / "_times.tsv").exists():
            for line in (out / "_times.tsv").read_text().splitlines()[1:]:
                c, _, m, code = line.split("\t"); ms.setdefault(c, []).append((int(m), int(code)))
        meta["cases"] = {c: {"seconds": round(statistics.median(m for m, _ in v) / 1000, 3), "exit": v[-1][1]} for c, v in ms.items()}
        meta["network"] = net
        failed = [c for c, v in meta["cases"].items() if v["exit"]]
        if failed and meta["status"] == "ok":
            meta["status"] = "failed on every input" if len(failed) == len(meta["cases"]) else "failed on " + ", ".join(failed)
    for f in sorted((out / "_log").glob("*.txt")) if (out / "_log").exists() else []:
        log += f"\n--- {f.stem}\n" + f.read_text(errors="replace")[-2500:]
    (out / "_log.txt").write_text(log); shutil.rmtree(out / "_log", ignore_errors=True)
    (out / "_run.json").write_text(json.dumps(meta, indent=1))
    print(log[-5000:]); print(json.dumps(meta, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:3])
