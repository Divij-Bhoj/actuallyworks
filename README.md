# actuallyworks

Awesome lists tell you what exists. This tells you what works.

<!-- headline:start -->
**The most-starred tool won 2 of 9 tests.** In 3 more it matched the winner's scores but took longer.
<!-- headline:end -->

<!-- table:start -->
| If you need to… | Use | Because | Tools run | Its stars | How the most-starred one did |
|---|---|---|--:|--:|---|
| [Turn a PDF into Markdown](needs/pdf-to-markdown/) | **[docling](https://github.com/docling-project/docling)** | Nothing below 87.5% (its weakest: footnotes and page breaks). The next best, LiteParse, got 75% on footnotes and page breaks, against 87.5% | 12 | 73k | markitdown (205k): No. 7 of the 7 that do all of it. 0% on rows with every cell right |
| [Shrink command output for coding agents](needs/command-output/) | **[headroom](https://github.com/headroomlabs-ai/headroom)** | 31.9% tokens saved. The next best, tokenfold, got 9.8% | 8 | 83k | rtk (91k): 87.5% on planted facts kept, under the 95% this job asks for |
| [Convert Word files to PDF without an office suite](needs/word-to-pdf/) | **[docxide-pdf](https://github.com/sverrejb/docxide-pdf)** | Nothing below 96.9% (its weakest: likeness to the reference). docx4j did as well but took longer than its 0.02 s per file | 8 | 36 | docx4j (2.4k): as good as the winner, but slower (4.02 s against 0.02 s) |
| [Turn HTML into Markdown](needs/html-to-markdown/) | **[pandoc](https://github.com/jgm/pandoc)** | Full marks on every check. The next best, html-to-markdown (Xberg), got 83.3% on literal characters, against 100% | 8 | 47k | markitdown (205k): No. 5 of the 8. 33.3% on literal characters |
| [Pull the article out of a cluttered web page](needs/article-text/) | **[defuddle](https://github.com/kepano/defuddle)** | Nothing below 85.7% (its weakest: clutter left out). The next best, goose3, got 90.8% on article sentences kept, against 100% | 8 | 11k | newspaper3k (15k): No. 3 of the 8. 77.6% on clutter left out |
| [Read the text on a receipt](needs/receipt-ocr/) | **[RapidOCR](https://github.com/RapidAI/RapidOCR)** | Nothing below 98.4% (its weakest: items read from photos). 2 others did as well but took longer than its 2.25 s per file | 7 | 8.9k | PaddleOCR (95k): as good as the winner, but slower (4.85 s against 2.25 s) |
| [Turn speech into text on a laptop, offline](needs/speech-to-text/) | **[Whisper](https://github.com/openai/whisper)** | Nothing below 96% (its weakest: words right with background noise). The next best, Moonshine Voice, got 91.9% on words right with background noise | 4 | 117k | Won |
| [Find leaked keys and passwords in a git repo](needs/leaked-secrets/) | **[gitleaks](https://github.com/gitleaks/gitleaks)** | Nothing below 87.5% (its weakest: planted keys found). The next best, Betterleaks, got 83.3% on look-alikes left alone, against 95.8% | 7 | 32k | Won |
| [Find unused code and packages in a TypeScript project](needs/unused-code/) | **[Fallow](https://github.com/fallow-rs/fallow)** | Full marks on every check. Knip did as well but took longer than its 0.21 s per file | 6 | 5.6k | Knip (13k): as good as the winner, but slower (0.62 s against 0.21 s) |

Last run 28 December 2026.
<!-- table:end -->

![A PDF invoice, and what two tools made of it](site/picture.png)

Star this so you can find it the next time you're choosing a library.

## How testing works

1. Every tool gets the same files and its documented default command, at a pinned version.
2. The right answers are known before any tool runs, because we made the files or planted the facts.
3. Each tool runs in its own container on GitHub's servers, with no network after install.
4. A script does the scoring, and must first pass a perfect answer and fail a broken one.
5. The pick is the tool whose *weakest* score is best. Close calls go to one that is clearly faster, or to nobody.

The full rules are in [METHODOLOGY.md](METHODOLOGY.md). Every test page links its raw outputs and logs.

## Use it

- **Command line:** `npx actuallyworks pdf to markdown`
- **Coding agents:** give yours [SKILL.md](skill/SKILL.md), so it checks here before choosing a library.
- **Website:** [compare outputs side by side](https://divij-bhoj.github.io/actuallyworks/), or read the [JSON](site/api.md).

## Repeat a test

With Docker and Python 3 installed:

```bash
python3 run.py html-to-markdown
```

## Ask for a test

[Open a request](https://github.com/Divij-Bhoj/actuallyworks/issues/new?template=request-a-test.yml). The one with the most 👍 goes next.

<!-- requests:start -->
No requests yet.
<!-- requests:end -->

To add a tool, [change five lines](CONTRIBUTING.md). The test runs on your pull request and posts the score.

## Known limits

- The samples are small. A win here means "did best on these files", not "best at everything".
- Defaults only. A tool may do better once tuned, and its maintainers are welcome to [show us how](CONTRIBUTING.md).
- Everything runs on two processor cores with no graphics card.
- A tool that isn't listed hasn't been tested. It hasn't failed.

There are no sponsors, affiliate links or paid places. [MIT](LICENSE) licensed.
