To: https://github.com/matthewwithanm/python-markdownify

Subject: markdownify in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. markdownify is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**HTML to Markdown** (version 1.2.4): headings 13/13, list items 11/13, table rows 10/11, code 4/4, links 5/6, literal characters 2/6.

How we ran it: `markdownify "$IN" > "$OUT"`

To repeat it: `python3 run.py html-to-markdown markdownify`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/html-to-markdown

If this isn't how markdownify should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making markdownify.
