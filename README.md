# actuallyworks

Awesome lists tell you what exists. This tells you what works.

<!-- headline:start -->
**The most-starred tool won 2 of 10 tests.** In 4 more it matched the best scores but took longer.
<!-- headline:end -->

<!-- table:start -->
| If you need to… | Use | Because | Tools run | Its stars | How the most-starred one did |
|---|---|---|--:|--:|---|
| [Turn a PDF into Markdown](needs/pdf-to-markdown/) | **[Docling](https://github.com/docling-project/docling)** | At worst 87.5%, on footnotes and page breaks. Next best: LiteParse, 75% on footnotes and page breaks | 12 | 73k | MarkItDown (205k): No. 7 of the 7 that do all of it. 0% on rows with every cell right |
| [Shrink command output for coding agents](needs/command-output/) | **[Headroom](https://github.com/headroomlabs-ai/headroom)** | 31.9% tokens saved. Next best: Tokenfold, 9.8% | 8 | 83k | rtk (91k): 87.5% on planted facts kept, under the 95% this job asks for |
| [Convert Word files to PDF without an office suite](needs/word-to-pdf/) | **[docxide-pdf](https://github.com/sverrejb/docxide-pdf)** | At worst 96.9%, on likeness to the reference. docx4j did as well but took longer | 8 | 36 | docx4j (2.4k): as good as the winner, but slower (4.02 s against 0.02 s) |
| [Turn HTML into Markdown](needs/html-to-markdown/) | **[Pandoc](https://github.com/jgm/pandoc)** | Full marks. Next best: html-to-markdown (Xberg), 83.3% on literal characters | 8 | 47k | MarkItDown (205k): No. 5 of the 8. 33.3% on literal characters |
| [Pull the article out of a cluttered web page](needs/article-text/) | **[Defuddle](https://github.com/kepano/defuddle)** | At worst 85.7%, on clutter left out. Next best: goose3, 90.8% on article sentences kept, against 100% | 8 | 11k | newspaper3k (15k): No. 3 of the 8. 77.6% on clutter left out |
| [Read the text on a receipt](needs/receipt-ocr/) | **[RapidOCR](https://github.com/RapidAI/RapidOCR)** | At worst 98.4%, on items read from photos. 2 others did as well but took longer | 7 | 8.9k | PaddleOCR (95k): as good as the winner, but slower (4.85 s against 2.25 s) |
| [Turn speech into text on a laptop, offline](needs/speech-to-text/) | **[Whisper](https://github.com/openai/whisper)** | At worst 97%, on words right with background noise. Next best: sherpa-onnx, 95.5% on words right with background noise | 7 | 117k | Won |
| [Remove the background from a photo](needs/background-removal/) | No clear winner: [withoutbg](https://github.com/withoutbg/withoutbg-python) or [transparent-background](https://github.com/plemeri/transparent-background) | 2 tools were too close to separate. rembg did as well but took at least twice as long | 6 | – | rembg (26k): as good as the best, but slower (70.53 s against 23.93 s) |
| [Find leaked keys and passwords in a git repo](needs/leaked-secrets/) | **[Gitleaks](https://github.com/gitleaks/gitleaks)** | At worst 87.5%, on planted keys found. Next best: Betterleaks, 83.3% on look-alikes left alone, against 95.8% | 7 | 32k | Won |
| [Find unused code and packages in a TypeScript project](needs/unused-code/) | **[Fallow](https://github.com/fallow-rs/fallow)** | Full marks. Knip did as well but took longer | 6 | 5.6k | Knip (13k): as good as the winner, but slower (0.62 s against 0.21 s) |

Last run 28 December 2026.
<!-- table:end -->

![A PDF invoice, and what two tools made of it](site/picture.png)

Star this so you can find it the next time you're choosing a library.

## How testing works

1. Every tool gets the same files and its documented default command, at a pinned version.
2. The right answers are known before any tool runs.
3. Each tool runs in its own container, with no network after install.
4. A script scores the output. It must first pass a perfect answer and fail a broken one.
5. The pick is the tool whose *weakest* score is best. If scores are level, a tool twice as fast as the rest wins. Otherwise nobody does.

[The full rules](METHODOLOGY.md). Every test page has the raw outputs and logs.

## Use it

- **Command line:** `npx actuallyworks pdf to markdown`
- **Coding agents:** give yours [SKILL.md](skill/SKILL.md).
- **Website:** [compare outputs side by side](https://divij-bhoj.github.io/actuallyworks/), or get the [JSON](site/api.md).
- **Repeat a test**, with Docker and Python 3: `python3 run.py html-to-markdown`

## Ask for a test

[Open a request](https://github.com/Divij-Bhoj/actuallyworks/issues/new?template=request-a-test.yml). The one with the most 👍 goes next. [Adding a tool](CONTRIBUTING.md) takes five lines.

<!-- requests:start -->
No requests yet.
<!-- requests:end -->

## Known limits

- The samples are small. A win means "did best on these files".
- Defaults only, on two processor cores with no graphics card. Maintainers can [send better settings](CONTRIBUTING.md).
- A tool that isn't listed hasn't been tested. It hasn't failed.

No sponsors, affiliate links or paid places. [MIT](LICENSE).
