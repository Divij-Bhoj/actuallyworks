To: https://github.com/itsgiahung/topdf

Subject: topdf in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. topdf is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Word to PDF without Word or LibreOffice** (version 0.2.2): text present 46/46, table rows intact 49/49, files with the right page count 6/6, likeness to the reference 92.4%.

How we ran it: `topdf "$IN" "$OUT"`

Note: Its Word engine is docxide-pdf, packaged inside a Go program.

To repeat it: `python3 run.py word-to-pdf topdf`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/word-to-pdf

If this isn't how topdf should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making topdf.
