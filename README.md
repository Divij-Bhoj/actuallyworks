# actuallyworks

Awesome lists tell you what exists. This tells you what works.

<!-- headline:start -->
**The most-starred tool won 5 of 18 tests.** In 4 more it tied for first. In 1 it matched the best scores but took at least ten times as long.
<!-- headline:end -->

**[Search the picks and compare the raw answers on the website](https://divij-bhoj.github.io/actuallyworks/)**

![A PDF invoice, and what two tools made of it](images/picture.png)

## Check your own project

Which of your dependencies are archived or deprecated, and where did another tool do better on the same files? In your project's folder (needs Node 18 or newer and git):

```bash
npx github:Divij-Bhoj/actuallyworks check
```

```text
2 of 46 archived or deprecated

  langchain-community  archived by its owner, last code 2026-06-19
    https://github.com/langchain-ai/langchain-community
```

It reads `package.json`, `requirements*.txt` and `pyproject.toml`. Nothing is installed in your project. The names of your packages are looked up on npm, PyPI, GitHub and [ecosyste.ms](https://ecosyste.ms), and nothing else is sent.

**In Claude Code**, this plugin tells Claude to check a package before adding it:

```text
/plugin install actuallyworks --marketplace Divij-Bhoj/actuallyworks
```

Why: [asked for a tool to spot prompt injection](agents/WIDE.md), Claude named the same archived project six times out of six.

## The picks

<!-- table:start -->
[Documents](#documents) · [Web pages](#web-pages) · [Images](#images) · [Audio and video](#audio-and-video) · [Text and language](#text-and-language) · [Data](#data) · [Code](#code) · [Security](#security) · [AI and coding agents](#ai-and-coding-agents) · [Search and databases](#search-and-databases) · [Files and backup](#files-and-backup) · [Maths and science](#maths-and-science) · [Maps and places](#maps-and-places) · [Diagrams and design](#diagrams-and-design) · [Testing and servers](#testing-and-servers)

### Documents

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Turn a PDF into Markdown](needs/pdf-to-markdown/) | **[Docling](https://github.com/docling-project/docling)** (73k) | At worst 87.5%, on footnotes and page breaks. Next best: LiteParse, 75% on footnotes and page breaks | MarkItDown (205k): No. 7 of the 7 that do all of it. 0% on rows with every cell right |
| [Convert Word files to PDF without an office suite](needs/word-to-pdf/) | **[docxide-pdf](https://github.com/sverrejb/docxide-pdf)** (36) | At worst 96.9%, on likeness to the reference. docx4j did as well but took longer | docx4j (2.4k): as good as the winner, but slower (3.2 s against 0.02 s) |
| [Read the text on a receipt](needs/receipt-ocr/) | No clear winner: [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR), [RapidOCR](https://github.com/RapidAI/RapidOCR) or [docTR](https://github.com/mindee/doctr) | 3 tools were too close to separate | PaddleOCR (95k): tied for first |

[10 more tests wanted](WANTED.md#documents)

### Web pages

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Turn HTML into Markdown](needs/html-to-markdown/) | **[Pandoc](https://github.com/jgm/pandoc)** (47k) | Full marks. Next best: html-to-markdown (Xberg), 83.3% on literal characters | MarkItDown (205k): No. 5 of the 8. 33.3% on literal characters |
| [Pull the article out of a cluttered web page](needs/article-text/) | **[Defuddle](https://github.com/kepano/defuddle)** (11k) | At worst 85.7%, on clutter left out. Next best: goose3, 90.8% on article sentences kept, against 100% | newspaper3k (15k): No. 3 of the 8. 77.6% on clutter left out |

[9 more tests wanted](WANTED.md#web-pages)

### Images

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Remove the background from a photo](needs/background-removal/) | No clear winner: [rembg](https://github.com/danielgatis/rembg), [withoutbg](https://github.com/withoutbg/withoutbg-python) or [transparent-background](https://github.com/plemeri/transparent-background) | 3 tools were too close to separate | rembg (26k): tied for first |

[9 more tests wanted](WANTED.md#images)

### Audio and video

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Turn speech into text on a laptop, offline](needs/speech-to-text/) | **[Whisper](https://github.com/openai/whisper)** (117k) | At worst 97%, on words right with background noise. Next best: sherpa-onnx, 95.5% on words right with background noise | It is the pick |

[10 more tests wanted](WANTED.md#audio-and-video)

### Text and language

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Tell which language a text is in](needs/detect-language/) | **[ELD](https://github.com/nitotm/efficient-language-detector-js)** (133) | Full marks. Next best: Lingua, 94.4% on short questions | franc (4.4k): No. 7 of the 8. 58.3% on short questions |

[7 more tests wanted](WANTED.md#text-and-language)

### Data

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Fix broken JSON](needs/repair-json/) | **[json_repair](https://github.com/mangiucugna/json_repair)** (5.2k) | At worst 90%, on cut short. Next best: jsonrepair, 57.1% on wrapped in text, against 100% | It is the pick |

[8 more tests wanted](WANTED.md#data)

### Code

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Find unused code and packages in a TypeScript project](needs/unused-code/) | No clear winner: [Knip](https://github.com/webpro-nl/knip) or [Fallow](https://github.com/fallow-rs/fallow) | 2 tools were too close to separate | Knip (13k): tied for first |

[10 more tests wanted](WANTED.md#code)

### Security

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Find leaked keys and passwords in a git repo](needs/leaked-secrets/) | **[Gitleaks](https://github.com/gitleaks/gitleaks)** (32k) | At worst 87.5%, on planted keys found. Next best: Betterleaks, 83.3% on look-alikes left alone, against 95.8% | It is the pick |

[7 more tests wanted](WANTED.md#security)

### AI and coding agents

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Shrink command output for coding agents](needs/command-output/) | **[Headroom](https://github.com/headroomlabs-ai/headroom)** (83k) | 31.9% tokens saved. Next best: Tokenfold, 9.8% | rtk (91k): 87.5% on planted facts kept, under the 95% this job asks for |

[7 more tests wanted](WANTED.md#ai-and-coding-agents)

### Search and databases

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Match a misspelled name to the right one in a list](needs/match-names/) | **[Fuse.js](https://github.com/krisk/Fuse)** (21k) | Full marks. Next best: RapidFuzz, 94.4% on part of the name | It is the pick |

[4 more tests wanted](WANTED.md#search-and-databases)

### Files and backup

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Tell what kind of file something is](needs/file-type/) | **[Magika](https://github.com/google/magika)** (19k) | At worst 88.2%, on pictures, sound, video. Next best: libmagic (python-magic), 78.6% on text and code, against 100% | It is the pick |

[5 more tests wanted](WANTED.md#files-and-backup)

### Maths and science

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Convert units](needs/convert-units/) | No clear winner: [Pint](https://github.com/hgrecco/pint), [Qalculate! (qalc)](https://github.com/Qalculate/libqalculate) or GNU Units | 3 tools were too close to separate | math.js (15k): No. 6 of the 6 that do all of it. 50% on lookalike units |

[5 more tests wanted](WANTED.md#maths-and-science)

### Maps and places

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Find the time zone of a place on the map](needs/time-zone/) | No clear winner: [timezonefinder](https://github.com/jannikmi/timezonefinder), [geo-tz](https://github.com/evansiroky/node-geo-tz) or [tzfpy](https://github.com/ringsaturn/tzfpy) | 3 tools were too close to separate. Timeshape did as well but took at least ten times as long | timezonefinder (541): tied for first |

[4 more tests wanted](WANTED.md#maps-and-places)

### Diagrams and design

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Colour source code for a web page](needs/highlight-code/) | **[Shiki](https://github.com/shikijs/shiki)** (14k) | Full marks. Next best: Chroma, 97.9% on keywords and numbers | highlight.js (25k): No. 5 of the 6. 97% on text in quotes |

[4 more tests wanted](WANTED.md#diagrams-and-design)

### Testing and servers

| If you need to… | Use | Because | The most-starred tool |
|---|---|---|---|
| [Tell whether two screenshots really differ](needs/compare-screenshots/) | **[Resemble.js](https://github.com/rsmbl/Resemble.js)** (4.6k) | At worst 80%, on real changes found. Next best: pixelmatch, 68.8% on same page passed, against 81.2% | pixelmatch (7.1k): No. 2 of the 6. 68.8% on same page passed |

[5 more tests wanted](WANTED.md#testing-and-servers)

Last run 28 December 2026.
<!-- table:end -->

Star this so you can find it the next time you're choosing a library.

## How testing works

1. Every tool gets the same files and runs its documented default command.
2. The right answers are known before any tool runs.
3. Each tool has its own container, with no network after install.
4. A script scores the output. No AI judges.
5. The tool whose *weakest* score is best wins. If scores are level, a tool ten times as fast as the rest wins, or nobody does.

[Full rules](METHODOLOGY.md). Raw outputs and logs are on every test page.

## Use it

- **Find the pick for a job:** `npx github:Divij-Bhoj/actuallyworks pdf to markdown`
- **Check some packages:** `npx github:Divij-Bhoj/actuallyworks check npm:turndown pypi:llm-guard`. It exits with 1 if one is archived or deprecated.
- **Coding agents:** the plugin above, or [SKILL.md](cli/skills/actuallyworks/SKILL.md)
- **Data:** [one JSON file](DATA.md)
- **Repeat a test** (needs Docker and Python 3): `python3 run.py html-to-markdown`

## Help it cover everything

<!-- count:start -->
18 jobs tested so far, and [104 more wanted](WANTED.md) in 15 areas. Most of them need someone who knows the subject. That could be you.
<!-- count:end -->

- **1 minute:** vote 👍 on [the tests you want](https://github.com/Divij-Bhoj/actuallyworks/issues?q=is%3Aopen+label%3A%22test+request%22).
- **15 minutes:** [add a tool](CONTRIBUTING.md#add-a-tool) to a test, in five lines.
- **An afternoon:** [build a new test](template/README.md) from a template that already works. GitHub runs the tools for you, and your name goes on the page.

**Most wanted**

<!-- requests:start -->
No votes yet.
<!-- requests:end -->

## Known limits

- Samples are small. A win means "best on these files".
- Defaults only, on two processor cores. Maintainers can [send better settings](CONTRIBUTING.md).
- Not listed means not tested, not failed.
- `check` looks at the packages you list, not at theirs. We haven't measured how much the plugin changes what Claude installs.

No sponsors, affiliate links or paid places. Built with [Claude Code](https://claude.com/claude-code), scored by scripts. [MIT](LICENSE).
