To: https://github.com/alex-krassavin/reamkit

Subject: ReamKit in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. ReamKit is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Word to PDF without Word or LibreOffice** (version 1.40.1): text present 46/46, table rows intact 49/49, files with the right page count 6/6, likeness to the reference 85.5%.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/word-to-pdf/need.yml)

Note: By default it downloads fonts while converting. The network is off here, so it was given the installed Liberation Sans, as its docs describe.

To repeat it: `python3 run.py word-to-pdf reamkit`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/word-to-pdf

If this isn't how ReamKit should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making ReamKit.
