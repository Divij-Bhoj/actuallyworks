[All tests](../../README.md) / [Web pages](../../README.md#web-pages)

# HTML to Markdown

Turn a web page's HTML into Markdown without losing headings, nested lists, tables, code or links.

- **For keeping the whole structure: [Pandoc](https://github.com/jgm/pandoc).** Full marks on every check. The next best, html-to-markdown (Xberg), got 83.3% on literal characters, against 100%.
- **For tables: no clear winner** between Pandoc, html-to-markdown (Xberg), node-html-markdown. 3 tools were too close to separate.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/html-to-markdown/) on the website.

## Scores

| Tool | Version (log) | Stars | Headings | List items | Table rows | Code | Links | Literal characters | Seconds |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| [Pandoc](https://github.com/jgm/pandoc) | [3.15](outputs/pandoc/_log.txt) | 47k | 13/13 | 13/13 | 11/11 | 4/4 | 6/6 | 6/6 | 0.01 |
| [html-to-markdown (Go) + table option](https://github.com/JohannesKaufmann/html-to-markdown) *(tuned)* | [2.5.3](outputs/html-to-markdown-go-table/_log.txt) | 3.9k | 13/13 | 13/13 | 11/11 | 4/4 | 6/6 | 6/6 | 0.00 |
| [html-to-markdown (Xberg)](https://github.com/xberg-io/html-to-markdown) | [4.2.1](outputs/html-to-markdown/_log.txt) | 908 | 12/13 | 11/13 | 11/11 | 4/4 | 6/6 | 5/6 | 0.05 |
| [node-html-markdown](https://github.com/crosstype/node-html-markdown) | [2.0.0](outputs/node-html-markdown/_log.txt) | 272 | 13/13 | 9/13 | 11/11 | 4/4 | 5/6 | 5/6 | 0.05 |
| [html2text](https://github.com/Alir3z4/html2text) | [2025.4.15](outputs/html2text/_log.txt) | 2.2k | 13/13 | 13/13 | 10/11 | 4/4 | 5/6 | 3/6 | 0.04 |
| [turndown + GFM plugin](https://github.com/mixmark-io/turndown) *(tuned)* | [7.2.5](outputs/turndown-gfm/_log.txt) | 12k | 13/13 | 11/13 | 4/11 | 4/4 | 6/6 | 5/6 | 0.08 |
| [MarkItDown](https://github.com/microsoft/markitdown) | [0.1.10](outputs/markitdown/_log.txt) | 205k | 13/13 | 11/13 | 10/11 | 4/4 | 6/6 | 2/6 | 0.41 |
| [markdownify](https://github.com/matthewwithanm/python-markdownify) | [1.2.4](outputs/markdownify/_log.txt) | 2.3k | 13/13 | 11/13 | 10/11 | 4/4 | 5/6 | 2/6 | 0.07 |
| [html-to-markdown (Go)](https://github.com/JohannesKaufmann/html-to-markdown) | [2.5.3](outputs/html-to-markdown-go/_log.txt) | 3.9k | 13/13 | 13/13 | 0/11 | 4/4 | 6/6 | 6/6 | 0.01 |
| [Turndown](https://github.com/mixmark-io/turndown) | [7.2.5](outputs/turndown/_log.txt) | 12k | 13/13 | 11/13 | 0/11 | 4/4 | 6/6 | 5/6 | 0.08 |

– means the tool doesn't offer this. It is not a failure.

- **Headings:** Right level and right words.
- **List items:** Right kind of list, right depth, right words.
- **Table rows:** Every cell of the row right, in a Markdown table.
- **Code:** Code blocks exact to the space, and inline code kept as code.
- **Links:** Right words and right address, including awkward addresses.
- **Literal characters:** Text such as *all* or snake_case still reads the same.

## Compare the outputs

The same file, `literal`, from every tool. [What went in](inputs/literal.html).

- [Pandoc](outputs/pandoc/literal.md)
- [html-to-markdown (Go) + table option](outputs/html-to-markdown-go-table/literal.md)
- [html-to-markdown (Xberg)](outputs/html-to-markdown/literal.md)
- [node-html-markdown](outputs/node-html-markdown/literal.md)
- [html2text](outputs/html2text/literal.md)
- [turndown + GFM plugin](outputs/turndown-gfm/literal.md)
- [MarkItDown](outputs/markitdown/literal.md)
- [markdownify](outputs/markdownify/literal.md)
- [html-to-markdown (Go)](outputs/html-to-markdown-go/literal.md)
- [Turndown](outputs/turndown/literal.md)

## What broke

**MarkItDown**: Text that only looks like Markdown isn't escaped, so a plain sentence turns into a list and another into a heading. ([whole file](outputs/markitdown/literal.md))

```text
1. is not a list here

# neither is this a heading

Use <div> for blocks & [brackets] stay.
```

**html-to-markdown (Go)**: Without its table option, a table collapses into one run of words. ([whole file](outputs/html-to-markdown-go/plain-table.md))

```text
DayOpensClosesMonday09:0017:30 Saturday10:00**14:00**Sundayclosed
```


## How some tools were run

- **Pandoc:** Asked for GitHub-style Markdown (gfm), because its own Markdown dialect isn't what most readers mean by Markdown.
- **html-to-markdown (Go) + table option:** The same tool with --plugin-table. Shown for comparison; tuned runs can't win.
- **turndown + GFM plugin:** The same tool with

## What went in

Five small HTML pages - a how-to guide, release notes, a table with no header row, text full of characters Markdown treats as formatting, and untidy HTML exported from an editor.

## Limits

- Five hand-written pages, not a sample of the live web.
- The output is read back with a Markdown parser, so any valid style of Markdown counts. HTML tables left inside the Markdown don't count as converted.
- Seconds include starting the program.

## Changes made after seeing results

- 28 December 2026: Pandoc was first the pick for tables, on speed alone. Speed now settles a draw only at ten times as fast, because the same tool can take 2.6 times longer on another of GitHub's machines.
- 28 December 2026: the first results marked links wrong when their text wrapped onto a new line, and headings wrong when a curly apostrophe became a straight one. Both were faults in the check, found by reading pandoc's and html2text's output. They were fixed and everyone was scored again.
- 28 December 2026: a second run of the Go html-to-markdown with its table option was added after seeing that the default leaves tables out. It is marked as tuned and can't win.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py html-to-markdown
```

Add a tool's name to run only that one, such as `python3 run.py html-to-markdown pandoc`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
