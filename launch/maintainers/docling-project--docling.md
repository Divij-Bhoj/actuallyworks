To: https://github.com/docling-project/docling

Subject: Docling in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Docling is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**PDF to Markdown** (version 2.159.2): sentence order 66/66, table rows kept together 13/13, rows with every cell right 13/13, headings marked 7/7, rows beside merged cells 8/8, footnotes and page breaks 7/8, scanned sentences 8/8, hindi sentences 6/6. It is the pick for Markdown with tables and headings and plain text in the right order.

How we ran it: `docling "$IN" --to md --image-export-mode placeholder --output $FRESH && cp "$FRESH/$(basename "${IN%.pdf}").md" "$OUT"`

Note: Run with PyTorch 2.15. With 2.16, released this month, a plain install can't load its default OCR model (docling issue 6013).

To repeat it: `python3 run.py pdf-to-markdown docling`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/pdf-to-markdown

If this isn't how Docling should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/images/badges/pdf-to-markdown--markdown.svg)](https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/pdf-to-markdown)`

Thank you for making Docling.
