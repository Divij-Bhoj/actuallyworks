To: https://github.com/nerdy-pro/dxpdf

Subject: dxpdf in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. dxpdf is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Word to PDF without Word or LibreOffice** (version 0.8.1): text present 46/46, table rows intact 49/49, files with the right page count 6/6, likeness to the reference 51.9%.

How we ran it: `import dxpdf; dxpdf.convert_file(IN, OUT)`

To repeat it: `python3 run.py word-to-pdf dxpdf`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/word-to-pdf

If this isn't how dxpdf should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making dxpdf.
