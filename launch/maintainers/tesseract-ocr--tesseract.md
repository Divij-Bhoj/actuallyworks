To: https://github.com/tesseract-ocr/tesseract

Subject: Tesseract in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Tesseract is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Read a photographed receipt** (version 5.5.0): items read from clean prints 58/62, items read from photos 0/62, totals 9/16.

How we ran it: `tesseract "$IN" stdout > "$OUT"`

Note: The version Debian ships. The project publishes no Linux binaries of its own.

To repeat it: `python3 run.py receipt-ocr tesseract`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/receipt-ocr

If this isn't how Tesseract should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making Tesseract.
