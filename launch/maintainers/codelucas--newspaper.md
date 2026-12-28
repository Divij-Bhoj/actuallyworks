To: https://github.com/codelucas/newspaper

Subject: newspaper3k in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. newspaper3k is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Article text from a web page** (version 0.2.8): article sentences kept 80/87, clutter left out 76/98, pages with no mistake 2/8.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/article-text/need.yml)

Note: The last release is from 2018. It needs one extra package (lxml_html_clean) to start on current Python.

To repeat it: `python3 run.py article-text newspaper3k`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/article-text

If this isn't how newspaper3k should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making newspaper3k.
