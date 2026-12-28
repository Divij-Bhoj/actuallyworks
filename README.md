# actuallyworks

Awesome lists tell you what exists. This tells you what works.

<!-- headline:start -->
**The most-starred tool won 2 of 10 tests.** In 3 more it tied for first. In 1 it matched the best scores but took at least ten times as long.
<!-- headline:end -->

**[Search the picks and compare the raw answers on the website](https://divij-bhoj.github.io/actuallyworks/)**

![A PDF invoice, and what two tools made of it](images/picture.png)

## The picks

<!-- table:start -->
[Documents](#documents) · [Web pages](#web-pages) · [Images](#images) · [Audio and video](#audio-and-video) · [Code](#code) · [Security](#security) · [AI and coding agents](#ai-and-coding-agents) · [and more](#waiting-for-a-first-test)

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

### Waiting for a first test

| Area | Wanted | Such as |
|---|--:|---|
| [Text and language](WANTED.md#text-and-language) | 8 | tell which language a text is in; guess a file's text encoding; split a text into sentences |
| [Data](WANTED.md#data) | 9 | fix broken JSON; turn a messy CSV into JSON; read an Excel file |
| [Search and databases](WANTED.md#search-and-databases) | 5 | match misspelled names; translate SQL between databases; add search to a small site |
| [Files and backup](WANTED.md#files-and-backup) | 6 | find duplicate files; tell what kind of file this is; back up a folder and get it back |
| [Maths and science](WANTED.md#maths-and-science) | 6 | convert units; read a formula from a picture; pull the references out of a paper |
| [Maps and places](WANTED.md#maps-and-places) | 5 | find the time zone of a place; read a postal address; find the nearest town offline |
| [Diagrams and design](WANTED.md#diagrams-and-design) | 5 | draw a diagram from text; colour source code for a page; draw formulas on a web page |
| [Testing and servers](WANTED.md#testing-and-servers) | 6 | compare two screenshots; find mistakes in shell scripts; load-test a web server |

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

- **Command line** (needs Node 18 or newer):

  ```bash
  git clone --depth 1 https://github.com/Divij-Bhoj/actuallyworks
  cd actuallyworks
  node cli/index.js pdf to markdown
  ```

- **Coding agents:** [SKILL.md](skill/SKILL.md)
- **Data:** [one JSON file](DATA.md)
- **Repeat a test** (needs Docker and Python 3): `python3 run.py html-to-markdown`

## Help it cover everything

<!-- count:start -->
10 jobs tested so far, and [112 more wanted](WANTED.md) in 15 areas. Most of them need someone who knows the subject. That could be you.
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

No sponsors, affiliate links or paid places. [MIT](LICENSE).
