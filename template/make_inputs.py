"""Writes the files every tool gets, and truth.json with the right answers. We make the files, so we know what's in them."""
import json, pathlib
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)

FILES = {"plain": """name: harbour
port: 8080
debug: false
hosts:
  - north.example.com
  - south.example.com
limits:
  size: 2.5
  retries: 3
""", "tricky": """country: NO
version: "1.10"
mode: 0o14
answer: yes
nothing: ~
note: |
  first line
  second line
defaults: &d {colour: blue}
page: *d
"""}
TRUTH = {"plain": {"name": "harbour", "port": 8080, "debug": False, "hosts": ["north.example.com", "south.example.com"], "limits": {"size": 2.5, "retries": 3}},
         "tricky": {"country": "NO", "version": "1.10", "mode": 12, "answer": "yes", "nothing": None, "note": "first line\nsecond line\n", "defaults": {"colour": "blue"}, "page": {"colour": "blue"}}}

for name, text in FILES.items():
    (out / f"{name}.yml").write_text(text, encoding="utf-8")
(out / "truth.json").write_text(json.dumps(TRUTH, indent=1), encoding="utf-8")
