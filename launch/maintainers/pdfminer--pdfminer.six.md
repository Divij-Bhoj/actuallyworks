To: https://github.com/pdfminer/pdfminer.six

Subject: pdfminer.six in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. pdfminer.six is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**PDF to Markdown** (version 20260107): sentence order 66/66, table rows kept together 4/13, footnotes and page breaks 6/8, hindi sentences 3/6.

How we ran it: `pdf2txt.py --outfile "$OUT" "$IN"`

To repeat it: `python3 run.py pdf-to-markdown pdfminer.six`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/pdf-to-markdown

If this isn't how pdfminer.six should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making pdfminer.six.
