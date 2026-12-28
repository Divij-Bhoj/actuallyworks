To: https://github.com/pymupdf/pymupdf4llm

Subject: PyMuPDF4LLM in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. PyMuPDF4LLM is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**PDF to Markdown** (version 2.3): sentence order 49/66, table rows kept together 13/13, rows with every cell right 13/13, headings marked 7/7, rows beside merged cells 8/8, footnotes and page breaks 6/8, hindi sentences 3/6.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/pdf-to-markdown/need.yml)

Note: Can read scans when Tesseract is installed as well. The plain install tested here can't.

To repeat it: `python3 run.py pdf-to-markdown pymupdf4llm`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/pdf-to-markdown

If this isn't how PyMuPDF4LLM should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making PyMuPDF4LLM.
