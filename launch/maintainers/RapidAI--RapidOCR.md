To: https://github.com/RapidAI/RapidOCR

Subject: RapidOCR in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. RapidOCR is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Read a photographed receipt** (version 3.10.1): items read from clean prints 62/62, items read from photos 61/62, totals 16/16. It is the pick for photographed receipts and clean prints.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/receipt-ocr/need.yml)

To repeat it: `python3 run.py receipt-ocr rapidocr`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/receipt-ocr

If this isn't how RapidOCR should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/images/badges/receipt-ocr--photos.svg)](https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/receipt-ocr)`

Thank you for making RapidOCR.
