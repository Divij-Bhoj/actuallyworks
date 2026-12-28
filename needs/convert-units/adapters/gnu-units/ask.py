"""Asks GNU Units one conversion at a time and reads the number it prints."""
import json, re, subprocess, sys
NAMES = {"imperial_gallon": "brgallon", "imperial_pint": "brpint", "fluid_ounce": "usfloz", "troy_ounce": "troyounce", "short_ton": "shortton", "metric_ton": "tonne", "light_year": "lightyear", "nautical_mile": "nauticalmile",
         "cup": "uscup", "tablespoon": "ustablespoon", "atmosphere": "atm"}
unit = lambda s: re.sub(r"[a-z_]+", lambda m: NAMES.get(m[0], m[0]), s)
TEMP = {"celsius": "tempC", "fahrenheit": "tempF", "kelvin": "tempK"}


def one(a):
    if a["to"] in TEMP:
        (v, u), = a["from"]; ask = [f"{TEMP[u]}({v})", TEMP[a["to"]]]
    else:
        ask = [" + ".join(f"{v} {unit(u)}" for v, u in a["from"]), unit(a["to"])]
    r = subprocess.run(["units", "-t", "-o", "%.10g", *ask], capture_output=True, text=True); print(ask, "=>", (r.stdout + r.stderr).strip()[:200])
    try:
        return float(r.stdout)
    except ValueError:
        return None


json.dump([one(a) for a in json.load(open(sys.argv[1]))], open(sys.argv[2], "w"), indent=1)
