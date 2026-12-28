"""Asks numbat one conversion at a time and reads the number it prints."""
import json, re, subprocess, sys
NAMES = {"fluid_ounce": "fluidounce", "metric_ton": "tonne", "light_year": "lightyear"}
unit = lambda s: re.sub(r"[a-z_]+", lambda m: NAMES.get(m[0], m[0]), s)
SIGN = {"celsius": "°C", "fahrenheit": "°F", "kelvin": "K"}


def one(a):
    if a["to"] in SIGN:
        (v, u), = a["from"]; ask = f"{v} {SIGN[u]} -> {SIGN[a['to']]}"
    else:
        ask = "(" + " + ".join(f"{v} {unit(u)}" for v, u in a["from"]) + f") -> {unit(a['to'])}"
    r = subprocess.run(["numbat", "--no-config", f"--expression={ask}"], capture_output=True, text=True); print(ask, "=>", (r.stdout + r.stderr).strip()[:200])
    m = re.search(r"-?\d[\d_]*(\.\d+)?(e[+-]?\d+)?", r.stdout)
    return float(m[0].replace("_", "")) if r.returncode == 0 and m else None


json.dump([one(a) for a in json.load(open(sys.argv[1]))], open(sys.argv[2], "w"), indent=1)
