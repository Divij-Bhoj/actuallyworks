"""Breaks good JSON in known ways. truth.txt holds what each piece said before we broke it, so nothing is left to opinion.
Where a cut leaves two fair answers, such as keeping or dropping a half-written word, both are listed."""
import json, pathlib
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)
F = chr(96) * 3

ORDER = {"order": 1042, "paid": True, "items": ["lamp", "chair"], "note": None}
CASES = {
    "syntax": [   # (broken text, [fair answers])
        ('{"name": "Ana", "age": 31,}', [{"name": "Ana", "age": 31}]),
        ('[1, 2, 3,]', [[1, 2, 3]]),
        ("{'city': 'Lisbon', 'open': true}", [{"city": "Lisbon", "open": True}]),
        ('{name: "Ana", age: 31}', [{"name": "Ana", "age": 31}]),
        ('{"a": 1 "b": 2}', [{"a": 1, "b": 2}]),
        ('{"a": 1,\n "b": 2\n "c": 3}', [{"a": 1, "b": 2, "c": 3}]),
        ('["red" "green" "blue"]', [["red", "green", "blue"]]),
        ("{'order': 1042, 'paid': True, 'items': ['lamp', 'chair'], 'note': None}", [ORDER]),
        ('{\n  // the customer\n  "name": "Ana", /* years */ "age": 31\n}', [{"name": "Ana", "age": 31}]),
        ('{“name”: “Ana”, “age”: 31}', [{"name": "Ana", "age": 31}]),
        ('{"a": 1, "b": 2}}', [{"a": 1, "b": 2}]),
        ('{"list": [1, 2, 3, "done": true}', [{"list": [1, 2, 3], "done": True}]),
        ('{"price": 40, "size" "small"}', [{"price": 40, "size": "small"}]),
        ('{\\"name\\": \\"Ana\\", \\"age\\": 31}', [{"name": "Ana", "age": 31}]),
    ],
    "cut": [
        ('{"name": "Ana", "tags": ["new", "paid"', [{"name": "Ana", "tags": ["new", "paid"]}]),
        ('{"name": "Ana", "city": "Lis', [{"name": "Ana", "city": "Lis"}, {"name": "Ana"}]),
        ('{"user": {"id": 7, "roles": ["admin", "edi', [{"user": {"id": 7, "roles": ["admin", "edi"]}}, {"user": {"id": 7, "roles": ["admin"]}}]),
        ('[{"id": 1}, {"id": 2}, {"id"', [[{"id": 1}, {"id": 2}], [{"id": 1}, {"id": 2}, {}], [{"id": 1}, {"id": 2}, {"id": None}]]),
        ('{"a": 1, "b":', [{"a": 1}, {"a": 1, "b": None}, {"a": 1, "b": ""}]),
        ('{"a": 1, "b": 2,', [{"a": 1, "b": 2}]),
        ('{"done": true, "ok": tr', [{"done": True, "ok": True}, {"done": True}, {"done": True, "ok": None}, {"done": True, "ok": "tr"}]),
        ('{"rows": [[1, 2], [3, 4], [5', [{"rows": [[1, 2], [3, 4], [5]]}]),
        ('{"text": "He said \\"yes\\" and', [{"text": 'He said "yes" and'}, {}]),
        ('{"a": {"b": {"c": [', [{"a": {"b": {"c": []}}}]),
    ],
    "wrapped": [
        (f'{F}json\n{{"name": "Ana", "age": 31}}\n{F}', [{"name": "Ana", "age": 31}]),
        (f'Here is the JSON you asked for:\n\n{F}json\n{{"total": 218.5, "currency": "EUR"}}\n{F}\n\nLet me know if you need anything else!', [{"total": 218.5, "currency": "EUR"}]),
        ('Sure! {"name": "Ana", "age": 31} Hope this helps.', [{"name": "Ana", "age": 31}]),
        ('callback({"name": "Ana", "age": 31});', [{"name": "Ana", "age": 31}]),
        ('var data = {"name": "Ana", "age": 31};', [{"name": "Ana", "age": 31}]),
        (f'{F}\n[1, 2, 3]\n{F}', [[1, 2, 3]]),
        (f'{F}json\n{{"steps": ["mix", "bake"', [{"steps": ["mix", "bake"]}]),
    ],
    "strings": [
        ('{"title": "The "best" lamp", "price": 40}', [{"title": 'The "best" lamp', "price": 40}]),
        ('{"text": "first line\nsecond line", "n": 2}', [{"text": "first line\nsecond line", "n": 2}]),
        ('{"path": "C:\\Users\\ana", "ok": true}', [{"path": "C:\\Users\\ana", "ok": True}]),
        ('{"html": "<a href="/home">Home</a>", "n": 1}', [{"html": '<a href="/home">Home</a>', "n": 1}]),
        ("{'say': 'it\\'s fine', 'n': 1}", [{"say": "it's fine", "n": 1}]),
        ('{"say": "it\'s 5 o\'clock", "n": 1,}', [{"say": "it's 5 o'clock", "n": 1}]),
        ('{"link": "https://example.com/a//b", "n": 1,}', [{"link": "https://example.com/a//b", "n": 1}]),
        ('{"code": "if (a) { b[0] = 1, c }", "n": 1,}', [{"code": "if (a) { b[0] = 1, c }", "n": 1}]),
        ('{"size": "5" wide", "n": 1}', [{"size": '5" wide', "n": 1}]),
        ('{"tab": "a\tb", "n": 1}', [{"tab": "a\tb", "n": 1}]),
    ],
    "good": [(t, [json.loads(t)]) for t in (
        '{"name": "Zoë Müller", "city": "東京", "face": "😀"}', '{"id": 12345678901234567, "rate": 0.1, "big": 1.5e10}', '{"text": "She said \\"hi\\"\\nand left", "path": "C:\\\\new\\\\table"}',
        '{"text": "a, b: {c} [d] // not a comment", "true": "false"}', '[]', '{"zip": "00420", "empty": "", "none": null, "deep": [[[{}]]]}', '{"md": "' + F + 'json {} ' + F + '"}', '"just text"')],
}
for name, rows in CASES.items():
    (out / f"{name}.json").write_text(json.dumps([t for t, _ in rows], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
(out / "truth.txt").write_text(json.dumps({n: [ok for _, ok in rows] for n, rows in CASES.items()}, ensure_ascii=False) + "\n", encoding="utf-8")
