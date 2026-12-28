[All tests](../../README.md) / [Documents](../../README.md#documents)

# Word to PDF without Word or LibreOffice

Turn a .docx into a PDF that looks the way an office suite would print it, without installing one.

- **For the closest match to an office suite: [docxide-pdf](https://github.com/sverrejb/docxide-pdf).** Nothing below 96.9% (its weakest: likeness to the reference). docx4j did as well but took longer than its 0.02 s per file.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/word-to-pdf/) on the website.

## Scores

| Tool | Version (log) | Stars | Text present | Table rows intact | Files with the right page count | Likeness to the reference | Seconds |
|---|---|--:|--:|--:|--:|--:|--:|
| [docxide-pdf](https://github.com/sverrejb/docxide-pdf) | [0.23.4](outputs/docxide-pdf/_log.txt) | 36 | 46/46 | 49/49 | 6/6 | 96.9% | 0.02 |
| [docx4j](https://github.com/plutext/docx4j) | [17.3.9](outputs/docx4j/_log.txt) | 2.4k | 46/46 | 49/49 | 6/6 | 96.7% | 3.2 |
| [topdf](https://github.com/itsgiahung/topdf) | [0.2.2](outputs/topdf/_log.txt) | 0 | 46/46 | 49/49 | 6/6 | 92.4% | 0.17 |
| [ReamKit](https://github.com/alex-krassavin/reamkit) | [1.40.1](outputs/reamkit/_log.txt) | 22 | 46/46 | 49/49 | 6/6 | 85.5% | 0.60 |
| [office2pdf](https://github.com/developer0hye/office2pdf) | [0.12.1](outputs/office2pdf/_log.txt) | 158 | 46/46 | 49/49 | 6/6 | 81.5% | 0.08 |
| [dxpdf](https://github.com/nerdy-pro/dxpdf) | [0.8.1](outputs/dxpdf/_log.txt) | 60 | 46/46 | 49/49 | 6/6 | 51.9% | 0.21 |
| [Ream](https://github.com/tanlei888/ream) | [0.2.0](outputs/ream/_log.txt) | 5 | 46/46 | 49/49 | 5/6 | 39.9% | 0.06 |
| [XDocReport](https://github.com/opensagres/xdocreport) | [2.2.0](outputs/xdocreport/_log.txt) | 1.3k | 46/46 | 49/49 | 5/6 | 38.7% | 0.97 |

– means the tool doesn't offer this. It is not a failure.

- **Text present:** Headings, sentences and words in other alphabets that made it into the PDF.
- **Table rows intact:** All cells of a row on one line, in order.
- **Files with the right page count:** Same number of pages as the reference.
- **Likeness to the reference:** Picture similarity to LibreOffice's pages, ignoring blank areas.

## Compare the outputs

The same file, `brochure`, from every tool. [What went in](inputs/brochure.docx).

- [docxide-pdf](outputs/docxide-pdf/brochure.pdf)
- [docx4j](outputs/docx4j/brochure.pdf)
- [topdf](outputs/topdf/brochure.pdf)
- [ReamKit](outputs/reamkit/brochure.pdf)
- [office2pdf](outputs/office2pdf/brochure.pdf)
- [dxpdf](outputs/dxpdf/brochure.pdf)
- [Ream](outputs/ream/brochure.pdf)
- [XDocReport](outputs/xdocreport/brochure.pdf)

## What broke

**XDocReport**: Puts a two-column page in one column, and lets lines of text overlap in tables. ([the file](outputs/xdocreport/brochure.pdf))

**Ream**: Sets everything in another font with taller lines, so a three-page report runs to four. ([the file](outputs/ream/report.pdf))

**dxpdf**: Looks right, but several pages start a few millimetres higher than the reference. The likeness score is hard on that. ([the file](outputs/dxpdf/invoice.pdf))


## How some tools were run

- **docx4j:** Uses its free built-in route (XSL-FO), not the paid or cloud converters its site also describes.
- **topdf:** Its Word engine is docxide-pdf, packaged inside a Go program.
- **ReamKit:** By default it downloads fonts while converting. The network is off here, so it was given the installed Liberation Sans, as its docs describe.
- **Ream:** On Linux it needs a Chinese font installed before it will start, as its README says. It got one.

## What went in

Six Word files - a letter, an invoice with merged cells, a report with lists and page numbers, a two-column brochure with a picture, a timetable that turns landscape and runs over a page, and a page in four alphabets.

## Limits

- The likeness score is strict about position. A page that looks right but sits a few millimetres higher, as some of dxpdf's do, loses a lot of it.
- LibreOffice's rendering is the reference. It is not the truth, and Word may lay the same file out differently. A tool that copies Word more closely than LibreOffice does can lose points here.
- The files were written by a program (python-docx), so they are tidier than files people have edited for years.
- Every tool had the same fonts installed as the reference (Liberation and DejaVu).

## Not tested

- **[Pandoc](https://github.com/jgm/pandoc):** Needs a second program (LaTeX, Typst or a browser) to make the PDF, and keeps the content rather than the layout.
- **[Gotenberg](https://github.com/gotenberg/gotenberg):** Runs LibreOffice inside, which this need rules out.
- **[docx2pdf](https://github.com/AlJohri/docx2pdf):** Drives Microsoft Word, which this need rules out.
- **[DocxToPdfConverter](https://github.com/shiro-null/DocxToPdfConverter):** Only offers a rolling beta download, so the version can't be pinned.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py word-to-pdf
```

Add a tool's name to run only that one, such as `python3 run.py word-to-pdf docxide-pdf`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
