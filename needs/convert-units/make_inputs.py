"""Writes conversions to do, and works out the exact answers from the legal definitions of the units with whole fractions."""
import json, pathlib, re
from fractions import Fraction as F
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)

IN, LB, GAL, UKGAL = F("0.0254"), F("0.45359237"), F("3.785411784"), F("4.54609")   # metres, kilograms, litres
G = F("9.80665")
SIZE = {   # each unit in metres, kilograms, seconds, litres or bytes
    "meter": 1, "kilometer": 1000, "centimeter": F(1, 100), "inch": IN, "foot": 12 * IN, "yard": 36 * IN, "mile": 63360 * IN, "nautical_mile": 1852, "light_year": 299792458 * F("31557600"),
    "kilogram": 1, "gram": F(1, 1000), "pound": LB, "ounce": LB / 16, "stone": 14 * LB, "short_ton": 2000 * LB, "metric_ton": 1000, "troy_ounce": F("0.0311034768"),
    "second": 1, "minute": 60, "hour": 3600, "day": 86400, "knot": F(1852, 3600),
    "liter": F(1, 1000), "milliliter": F(1, 10**6), "gallon": GAL / 1000, "cup": GAL / 16000, "tablespoon": GAL / 256000, "fluid_ounce": GAL / 128000, "imperial_gallon": UKGAL / 1000, "imperial_pint": UKGAL / 8000,
    "acre": 43560 * (12 * IN) ** 2, "hectare": 10000, "bar": 10**5, "psi": LB * G / IN**2, "atmosphere": 101325, "watt": 1, "kilowatt": 1000, "megajoule": 10**6,
    "byte": 1, "megabyte": 10**6, "gigabyte": 10**9, "mebibyte": 2**20, "gibibyte": 2**30, "megabit": F(10**6, 8)}

ASK = {
    "everyday": ["5 mile > kilometer", "26.2 mile > kilometer", "180 pound > kilogram", "75 kilogram > pound", "8 ounce > gram", "2 gallon > liter", "500 milliliter > cup", "3 tablespoon > milliliter", "10 acre > hectare",
                 "90 minute > hour", "100 yard > meter", "12 inch > centimeter", "32 psi > bar", "2 atmosphere > psi"],
    "temperature": ["98.6 fahrenheit > celsius", "350 fahrenheit > celsius", "-40 fahrenheit > celsius", "20 celsius > fahrenheit", "0 kelvin > celsius", "37 celsius > kelvin", "-10 celsius > fahrenheit", "451 fahrenheit > kelvin"],
    "combined": ["5 foot + 10 inch > centimeter", "8 pound + 6 ounce > kilogram", "2 hour + 45 minute > minute", "9 stone + 4 pound > kilogram", "65 mile/hour > kilometer/hour", "10 meter/second > mile/hour", "120 foot^2 > meter^2", "3 meter^3 > liter",
                 "1.5 gram/centimeter^3 > kilogram/meter^3", "2.5 kilowatt*hour > megajoule", "100 megabit/second > megabyte/second", "8 minute/mile > minute/kilometer"],
    "lookalikes": ["1 imperial_gallon > liter", "1 imperial_pint > milliliter", "10 fluid_ounce > milliliter", "1 troy_ounce > gram", "1 short_ton > kilogram", "2000 pound > metric_ton", "10 nautical_mile > kilometer", "20 knot > kilometer/hour",
                   "1 gigabyte > mebibyte", "16 gibibyte > gigabyte", "1 mebibyte > byte", "4 light_year > kilometer"],
}
KELVIN = {"celsius": (F(1), F("273.15")), "fahrenheit": (F(5, 9), F("459.67") * F(5, 9)), "kelvin": (F(1), F(0))}


def size(unit):
    n = F(1)
    for op, name, power in re.findall(r"([*/]?)([a-z_]+)(?:\^(\d))?", unit):
        x = F(SIZE[name]) ** int(power or 1); n = n / x if op == "/" else n * x
    return n


def solve(parts, to):
    if to in KELVIN:
        (v, u), = parts; k = v * KELVIN[u][0] + KELVIN[u][1]; return (k - KELVIN[to][1]) / KELVIN[to][0]
    return sum(v * size(u) for v, u in parts) / size(to)


truth = {}
for name, asks in ASK.items():
    rows, truth[name] = [], []
    for a in asks:
        left, to = a.split(" > "); parts = [p.split(" ") for p in left.split(" + ")]
        rows.append({"from": [[float(v) if "." in v else int(v), u] for v, u in parts], "to": to}); truth[name].append(float(solve([(F(v), u) for v, u in parts], to)))
    (out / f"{name}.json").write_text("[\n" + ",\n".join(json.dumps(r) for r in rows) + "\n]\n")
(out / "truth.txt").write_text(json.dumps(truth, indent=1) + "\n")
