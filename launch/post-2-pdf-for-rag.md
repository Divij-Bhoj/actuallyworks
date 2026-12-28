# Post 2: PDF to Markdown, for people feeding documents to models

**Where it fits:** r/LocalLLaMA or r/Rag. Check the rules first.

**Title:** 12 PDF tools, 7 small PDFs with known answers: where the tables, headings and footnotes go

I made seven short PDFs with known text: a two-column article, a ruled invoice, a table without lines, a scan, footnotes across a page break, merged cells and a page of Hindi. Then I ran 12 open-source tools on them with default settings, on two processor cores.

| Tool | Sentence order | Table rows right | Headings | Scan | Hindi | Seconds |
|---|--:|--:|--:|--:|--:|--:|
| MarkItDown | 66/66 | 0/13 | 0/7 | – | 3/6 | 0.38 |
| Docling | 66/66 | 13/13 | 7/7 | 8/8 | 6/6 | 12.8 |
| MinerU | 66/66 | 13/13 | 4/7 | 8/8 | 6/6 | 14.8 |
| Marker | 66/66 | 13/13 | 6/7 | 8/8 | 6/6 | 15.9 |
| OpenDataLoader PDF | 66/66 | 7/13 | 6/7 | – | 3/6 | 0.69 |
| LiteParse | 66/66 | 13/13 | 7/7 | 3/8 | 6/6 | 0.24 |
| PyMuPDF4LLM | 49/66 | 13/13 | 7/7 | – | 3/6 | 0.78 |
| pdfplumber | 25/66 | – | – | – | 2/6 | 0.10 |
| pypdf | 66/66 | – | – | – | 3/6 | 0.13 |
| pdfminer.six | 66/66 | – | – | – | 3/6 | 0.11 |
| pypdfium2 | 66/66 | – | – | – | 6/6 | 0.05 |
| pdftotext | 60/66 | – | – | – | 6/6 | 0.01 |

"–" means the tool doesn't offer that, which isn't a failure.

- Docling lost the least overall, but takes 12.8 seconds a file, model loading included.
- LiteParse comes close in 0.24 seconds. Its weak spot is scans (3 of 8 sentences).
- MarkItDown, the most-starred at 205k, keeps the words in order but got 0 of 13 table rows fully right. It put quantity and price in one cell.
- For plain text, pypdfium2 takes 0.05 seconds and had the order and the Hindi right.

Seven short files is a small sample, so try the top two on your own documents. Every raw output: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/pdf-to-markdown
