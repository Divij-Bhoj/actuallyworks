To: https://github.com/datalab-to/marker

Subject: marker in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. marker is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**PDF to Markdown** (version 2.2.1): sentence order 66/66, table rows kept together 13/13, rows with every cell right 13/13, headings marked 6/7, rows beside merged cells 8/8, footnotes and page breaks 6/8, scanned sentences 8/8, hindi sentences 6/6. It is the pick for scanned pages.

How we ran it: `marker_single "$IN" --output_dir "$FRESH" && cp "$FRESH"/*/"$(basename "${IN%.pdf}").md" "$OUT"`

Note: Runs in its documented default mode for a machine without a graphics card ("fast").

To repeat it: `python3 run.py pdf-to-markdown marker`

Outputs: https://divij-bhoj.github.io/actuallyworks/pdf-to-markdown/

If this isn't how marker should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://divij-bhoj.github.io/actuallyworks/badges/pdf-to-markdown--scans.svg)](https://divij-bhoj.github.io/actuallyworks/pdf-to-markdown/)`

Thank you for making marker.
