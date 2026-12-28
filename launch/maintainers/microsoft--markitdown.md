To: https://github.com/microsoft/markitdown

Subject: MarkItDown in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. MarkItDown is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**PDF to Markdown** (version 0.1.10): sentence order 66/66, table rows kept together 13/13, rows with every cell right 0/13, headings marked 0/7, rows beside merged cells 8/8, footnotes and page breaks 6/8, hindi sentences 3/6.

How we ran it: `markitdown "$IN" -o "$OUT"`

To repeat it: `python3 run.py pdf-to-markdown markitdown`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/pdf-to-markdown

**HTML to Markdown** (version 0.1.10): headings 13/13, list items 11/13, table rows 10/11, code 4/4, links 6/6, literal characters 2/6.

How we ran it: `markitdown "$IN" -o "$OUT"`

To repeat it: `python3 run.py html-to-markdown markitdown`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/html-to-markdown

If this isn't how MarkItDown should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making MarkItDown.
