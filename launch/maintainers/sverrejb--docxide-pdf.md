To: https://github.com/sverrejb/docxide-pdf

Subject: docxide-pdf in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. docxide-pdf is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Word to PDF without Word or LibreOffice** (version 0.23.4): text present 46/46, table rows intact 49/49, files with the right page count 6/6, likeness to the reference 96.9%. It is the pick for the closest match to an office suite.

How we ran it: `docxide-pdf "$IN" "$OUT"`

To repeat it: `python3 run.py word-to-pdf docxide-pdf`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/word-to-pdf

If this isn't how docxide-pdf should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/images/badges/word-to-pdf--faithful.svg)](https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/word-to-pdf)`

Thank you for making docxide-pdf.
