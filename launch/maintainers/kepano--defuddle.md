To: https://github.com/kepano/defuddle

Subject: Defuddle in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Defuddle is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Article text from a web page** (version 0.19.13): article sentences kept 87/87, clutter left out 84/98, pages with no mistake 4/8. It is the pick for the whole article and nothing else.

How we ran it: `defuddle parse "$IN" > "$OUT"`

To repeat it: `python3 run.py article-text defuddle`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/article-text

If this isn't how Defuddle should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/images/badges/article-text--article.svg)](https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/article-text)`

Thank you for making Defuddle.
