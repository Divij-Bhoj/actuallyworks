To: https://github.com/smeijer/unimported

Subject: unimported in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. unimported is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Unused code and packages in TypeScript** (version 1.31.1): dead files found 6/6, unused packages found 4/6, live code left alone 14/18.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/unused-code/need.yml)

Note: Looks at files and packages, not exports. The project is archived.

To repeat it: `python3 run.py unused-code unimported`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/unused-code

If this isn't how unimported should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making unimported.
