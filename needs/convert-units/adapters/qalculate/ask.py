"""Asks qalc one conversion at a time and reads the number it prints."""
import json, re, subprocess, sys
NAMES = {"metric_ton": "tonne", "light_year": "lightyear", "celsius": "°C", "fahrenheit": "°F", "kelvin": "K"}
unit = lambda s: re.sub(r"[a-z_]+", lambda m: NAMES.get(m[0], m[0]), s)


def one(a):
    ask = " + ".join(f"{v} {unit(u)}" for v, u in a["from"]) + f" to {'' if a['to'] in ('celsius', 'fahrenheit') else '-'}{unit(a['to'])}"   # the minus asks for one unit, not "165 lb + 5.5 oz"
    r = subprocess.run(["qalc", "-t", ask], capture_output=True, text=True); said = r.stdout.strip().replace("−", "-"); print(ask, "=>", said[:200], r.stderr.strip()[:200])
    m = re.match(r"-?\d[\d ]*(\.\d+)?(E[+-]?\d+)?", said)
    return float(m[0].replace(" ", "")) if m else None


json.dump([one(a) for a in json.load(open(sys.argv[1]))], open(sys.argv[2], "w"), indent=1)
