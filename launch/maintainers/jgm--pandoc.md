To: https://github.com/jgm/pandoc

Subject: pandoc in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. pandoc is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**HTML to Markdown** (version 3.15): headings 13/13, list items 13/13, table rows 11/11, code 4/4, links 6/6, literal characters 6/6. It is the pick for keeping the whole structure and tables.

How we ran it: `pandoc -f html -t gfm "$IN" -o "$OUT"`

Note: Asked for GitHub-style Markdown (gfm), because its own Markdown dialect isn't what most readers mean by Markdown.

To repeat it: `python3 run.py html-to-markdown pandoc`

Outputs: https://divij-bhoj.github.io/actuallyworks/html-to-markdown/

If this isn't how pandoc should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://divij-bhoj.github.io/actuallyworks/badges/html-to-markdown--all.svg)](https://divij-bhoj.github.io/actuallyworks/html-to-markdown/)`

Thank you for making pandoc.
