"""Writes the texts every tool gets, and truth.json with the right sentence breaks."""
import json, pathlib
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)

FILES = {
    "abbreviations": (
        "Dr. Smith lives on St. Mary's Rd. in Washington, D.C. "
        "He works at Acme Corp. and has a Ph.D. in physics. "
        "Every day he leaves at 8 a.m. and gets home around 6 p.m. "
        "His boss, Mr. Jones Jr., says he is doing great."
    ),
    "quotes": (
        '"I am fine," she said. '
        '"Are you coming to the meeting at 3 p.m.?" '
        'He nodded and said, "Yes, I will be there."'
    ),
    "list": (
        "Please follow these steps.\n"
        "- Arrive by 9 a.m. and check in at the front desk.\n"
        "- Bring your ID, e.g. a passport or driver's license.\n"
        "- Call Dr. Patel if you have questions."
    ),
}

TRUTH = {
    "abbreviations": [
        "Dr. Smith lives on St. Mary's Rd. in Washington, D.C.",
        "He works at Acme Corp. and has a Ph.D. in physics.",
        "Every day he leaves at 8 a.m. and gets home around 6 p.m.",
        "His boss, Mr. Jones Jr., says he is doing great.",
    ],
    "quotes": [
        '"I am fine," she said.',
        '"Are you coming to the meeting at 3 p.m.?"',
        'He nodded and said, "Yes, I will be there."',
    ],
    "list": [
        "Please follow these steps.",
        "- Arrive by 9 a.m. and check in at the front desk.",
        "- Bring your ID, e.g. a passport or driver's license.",
        "- Call Dr. Patel if you have questions.",
    ],
}

for name, text in FILES.items():
    (out / f"{name}.txt").write_text(text, encoding="utf-8")
(out / "truth.json").write_text(json.dumps(TRUTH, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
