To: https://github.com/run-llama/liteparse

Subject: LiteParse in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. LiteParse is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**PDF to Markdown** (version 2.26.0): sentence order 66/66, table rows kept together 13/13, rows with every cell right 13/13, headings marked 7/7, rows beside merged cells 8/8, footnotes and page breaks 6/8, scanned sentences 3/8, hindi sentences 6/6.

How we ran it: `lit parse "$IN" --format markdown -o "$OUT"`

To repeat it: `python3 run.py pdf-to-markdown liteparse`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/pdf-to-markdown

If this isn't how LiteParse should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making LiteParse.
