[All tests](../../README.md) / [Documents](../../README.md#documents)

# PDF to Markdown

Turn a PDF into Markdown that keeps the text in order, the tables as tables and the headings as headings.

- **For Markdown with tables and headings: [Docling](https://github.com/docling-project/docling).** Nothing below 87.5% (its weakest: footnotes and page breaks). The next best, LiteParse, got 75% on footnotes and page breaks, against 87.5%.
- **For plain text in the right order: [Docling](https://github.com/docling-project/docling).** Nothing below 87.5% (its weakest: footnotes and page breaks). The next best, MarkItDown, got 75% on footnotes and page breaks, against 87.5%.
- **For scanned pages: no clear winner** between MinerU, Docling, Marker. 3 tools were too close to separate.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/pdf-to-markdown/) on the website.

## Scores

| Tool | Version (log) | Stars | Sentence order | Table rows kept together | Rows with every cell right | Headings marked | Rows beside merged cells | Footnotes and page breaks | Scanned sentences | Hindi sentences | Seconds |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [Docling](https://github.com/docling-project/docling) | [2.159.2](outputs/docling/_log.txt) | 73k | 66/66 | 13/13 | 13/13 | 7/7 | 8/8 | 7/8 | 8/8 | 6/6 | 13.0 |
| [LiteParse](https://github.com/run-llama/liteparse) | [2.26.0](outputs/liteparse/_log.txt) | 14k | 66/66 | 13/13 | 13/13 | 7/7 | 8/8 | 6/8 | 3/8 | 6/6 | 0.18 |
| [Marker](https://github.com/datalab-to/marker) | [2.2.1](outputs/marker/_log.txt) | 41k | 66/66 | 13/13 | 13/13 | 6/7 | 8/8 | 6/8 | 8/8 | 6/6 | 6.2 |
| [PyMuPDF4LLM](https://github.com/pymupdf/pymupdf4llm) | [2.3](outputs/pymupdf4llm/_log.txt) | 2.3k | 49/66 | 13/13 | 13/13 | 7/7 | 8/8 | 6/8 | – | 3/6 | 1.2 |
| [MinerU](https://github.com/opendatalab/MinerU) | [4.5.6](outputs/mineru/_log.txt) | 88k | 66/66 | 13/13 | 13/13 | 4/7 | 8/8 | 6/8 | 8/8 | 6/6 | 14.1 |
| [OpenDataLoader PDF](https://github.com/opendataloader-project/opendataloader-pdf) | [2.7.0](outputs/opendataloader-pdf/_log.txt) | 31k | 66/66 | 13/13 | 7/13 | 6/7 | 8/8 | 6/8 | – | 3/6 | 0.68 |
| [MarkItDown](https://github.com/microsoft/markitdown) | [0.1.10](outputs/markitdown/_log.txt) | 205k | 66/66 | 13/13 | 0/13 | 0/7 | 8/8 | 6/8 | – | 3/6 | 0.35 |
| [pypdfium2](https://github.com/pypdfium2-team/pypdfium2) | [5.16.1](outputs/pypdfium2/_log.txt) | 891 | 66/66 | 13/13 | – | – | – | 6/8 | – | 6/6 | 0.05 |
| pdftotext | [25.03](outputs/pdftotext/_log.txt) | – | 60/66 | 12/13 | – | – | – | 6/8 | – | 6/6 | 0.02 |
| [pypdf](https://github.com/py-pdf/pypdf) | [7.4.2](outputs/pypdf/_log.txt) | 10k | 66/66 | 13/13 | – | – | – | 6/8 | – | 3/6 | 0.14 |
| [pdfminer.six](https://github.com/pdfminer/pdfminer.six) | [20260107](outputs/pdfminer.six/_log.txt) | 7.1k | 66/66 | 7/13 | – | – | – | 6/8 | – | 3/6 | 0.15 |
| [pdfplumber](https://github.com/jsvine/pdfplumber) | [0.11.11](outputs/pdfplumber/_log.txt) | 11k | 25/66 | 13/13 | – | – | – | 6/8 | – | 2/6 | 0.09 |

– means the tool doesn't offer this. It is not a failure.

- **Sentence order:** Pairs of sentences on a two-column page that come out in reading order.
- **Table rows kept together:** Every value of a table row appears, side by side and in order.
- **Rows with every cell right:** A real table row with each value in its own cell.
- **Headings marked:** Titles written as Markdown headings.
- **Rows beside merged cells:** Rows still right in a table with merged cells.
- **Footnotes and page breaks:** Sentences whole across a page break, and notes kept.
- **Scanned sentences:** Sentences read from a page that is only a picture.
- **Hindi sentences:** Sentences exactly right in Devanagari script.

## Compare the outputs

The same file, `invoice`, from every tool. [What went in](inputs/invoice.html).

- [Docling](outputs/docling/invoice.md)
- [LiteParse](outputs/liteparse/invoice.md)
- [Marker](outputs/marker/invoice.md)
- [PyMuPDF4LLM](outputs/pymupdf4llm/invoice.md)
- [MinerU](outputs/mineru/invoice.md)
- [OpenDataLoader PDF](outputs/opendataloader-pdf/invoice.md)
- [MarkItDown](outputs/markitdown/invoice.md)
- [pypdfium2](outputs/pypdfium2/invoice.md)
- [pdftotext](outputs/pdftotext/invoice.md)
- [pypdf](outputs/pypdf/invoice.md)
- [pdfminer.six](outputs/pdfminer.six/invoice.md)
- [pdfplumber](outputs/pdfplumber/invoice.md)

## What broke

**MarkItDown**: Finds the table, but puts quantity and unit price in one cell, and tax and total in another. Five columns become three. ([whole file](outputs/markitdown/invoice.md))

```text
| Item           | Qty Unit price | Tax Line total |
| -------------- | -------------- | -------------- |
| Desk lamp      | 4 $40.00       | 10% $176.00    |
| Office chair   | 12 $185.00     | 10% $2,442.00  |
```

**pdfplumber**: Reads straight across a two-column page, so sentences from both columns are mixed. ([whole file](outputs/pdfplumber/paper.md))

```text
A spare unit was installed beside the lock gate.
The river gauge at Marlow failed on the ninth of Staff described the week as busy but orderly, and
March. Staff described the week as busy but thanked neighbours for lending pumps and
orderly, and thanked neighbours for lending pumps sandbags.
and sandbags.
```

**LiteParse**: On a scanned page, some words drop out of their sentence and land on a line of their own. ([whole file](outputs/liteparse/scan.md))

```text
Visitors should the entrance on Harbour Street instead.

use

Two guides will stand at the crossing between nine and five.
```


## How some tools were run

- **Docling:** Run with PyTorch 2.15. With 2.16, released this month, a plain install can't load its default OCR model (docling issue 6013).
- **Marker:** Runs in its documented default mode for a machine without a graphics card ("fast").
- **PyMuPDF4LLM:** Can read scans when Tesseract is installed as well. The plain install tested here can't.
- **pdftotext:** Part of Poppler, which isn't hosted on GitHub, so it has no star count.

## What went in

Seven short PDFs from three producers (Chrome, LibreOffice, ReportLab) - a two-column article, a ruled invoice, a table without lines, a scan, footnotes across a page break, merged cells and a page of Hindi.

## Limits

- Seven short documents is a small sample. Long, messy, real-world PDFs will behave differently.
- Seconds include starting the program and loading its models, because that is what one conversion costs.
- Tools that return plain text by design show "–" for tables and headings. That means "doesn't offer this", not "broken".

## Changes made after seeing results

- 28 December 2026: the made-up invoice was in rupees and is now in dollars, with everyday prices. The table has the same shape as before. The files were made again and everyone was run again.
- 28 December 2026: marker was first the pick for scanned pages, on speed alone. Speed now settles a draw only at ten times as fast, because the same tool can take 2.6 times longer on another of GitHub's machines.
- 28 December 2026: the test reused one temporary folder between files, so OpenDataLoader was scored on another file's output. That was our fault. Every run now gets an empty folder, and everyone was run again.
- 28 December 2026: an earlier three-document version of this test was run before this repo existed. Its order check was changed once after results were seen, because the first version missed shuffled columns, and everyone was re-run.
- 28 December 2026: four documents and four measures were added, and HTML tables were accepted alongside pipe tables, before any tool was run on them. The rules for picking winners were written knowing the earlier three-document results.

## Not tested

- **[Unstructured](https://github.com/Unstructured-IO/unstructured):** Splits documents into typed elements rather than writing Markdown.
- **[Xberg](https://github.com/xberg-io/xberg):** Not tested yet. Next in line.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py pdf-to-markdown
```

Add a tool's name to run only that one, such as `python3 run.py pdf-to-markdown docling`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
