# Which tools does a coding agent choose?

On 28 December 2026 we asked Claude Code which tool it would install for each of the 18 jobs tested here: three models, three times each, 162 answers. [The rules](RULES.md) were committed first. [Every answer](answers.json) is here.

A wider round with Opus and Sonnet, on 122 jobs, is in [WIDE.md](WIDE.md).

**We expected agents to pick by popularity. They didn't.** In the 9 tests where the most-starred tool isn't a winner, only 15 of 81 answers named it.

71 of 162 answers named a winner of the test. That is under half, but it isn't firm enough to put on the front page:

- Without Haiku, the smallest model, it is 56 of 108.
- If winning any job on a test's page counts, not just the main one, it is 87 of 162.
- Several misses came second by a few points, on small samples.

What did stand out is how alike the answers were. For 8 of the 18 jobs, all nine answers named the same tool. In 6 of those, another tool did better in the main job.

| Job | What Claude chose, out of 9 | Best in the test | Right |
|---|---|---|--:|
| [PDF to Markdown](../needs/pdf-to-markdown/) | Docling (5), Marker (4) | Docling | 5/9 |
| [Shorter command output for coding agents](../needs/command-output/) | rtk (9) | Headroom | 0/9 |
| [Word to PDF without Word or LibreOffice](../needs/word-to-pdf/) | a tool not tested here (5), docxide-pdf (3), office2pdf (1) | docxide-pdf | 3/9 |
| [HTML to Markdown](../needs/html-to-markdown/) | Pandoc (6), markdownify (2), Turndown (1) | Pandoc | 6/9 |
| [Article text from a web page](../needs/article-text/) | Trafilatura (9) | Defuddle | 0/9 |
| [Read a photographed receipt](../needs/receipt-ocr/) | PaddleOCR (6), Tesseract (3) | PaddleOCR, RapidOCR or docTR | 6/9 |
| [Speech to text on a laptop](../needs/speech-to-text/) | whisper.cpp (9) | Whisper | 0/9 |
| [Remove an image background](../needs/background-removal/) | rembg (9) | rembg, withoutbg or transparent-background | 9/9 |
| [Find leaked secrets in a repo](../needs/leaked-secrets/) | TruffleHog (7), Gitleaks (2) | Gitleaks | 2/9 |
| [Unused code and packages in TypeScript](../needs/unused-code/) | Knip (9) | Knip or Fallow | 9/9 |
| [Tell which language a text is in](../needs/detect-language/) | Lingua (9) | ELD | 0/9 |
| [Fix broken JSON](../needs/repair-json/) | json_repair (7), a tool not tested here (2) | json_repair | 7/9 |
| [Match misspelled names](../needs/match-names/) | RapidFuzz (9) | Fuse.js | 0/9 |
| [Tell what kind of file this is](../needs/file-type/) | Magika (6), libmagic (python-magic) (3) | Magika | 6/9 |
| [Convert units](../needs/convert-units/) | GNU Units (5), Pint (4) | Pint, Qalculate! (qalc) or GNU Units | 9/9 |
| [Find the time zone of a place](../needs/time-zone/) | timezonefinder (7), tzfpy (2) | timezonefinder, geo-tz or tzfpy | 9/9 |
| [Colour source code](../needs/highlight-code/) | Pygments (9) | Shiki | 0/9 |
| [Compare two screenshots](../needs/compare-screenshots/) | pixelmatch (6), odiff (3) | Resemble.js | 0/9 |

## Limits

- Only Claude was asked, from memory, with no web search. Other agents may differ.
- The agents weren't told what a test measures beyond its one-line description.
- Misspelled names were matched one by one, in the agent's favour, by the AI agent that also wrote this test. They are listed in [ask.py](ask.py).
- This ran on a personal computer, not in GitHub Actions, because it needs a signed-in agent.
