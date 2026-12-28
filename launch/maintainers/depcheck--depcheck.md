To: https://github.com/depcheck/depcheck

Subject: depcheck in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. depcheck is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Unused code and packages in TypeScript** (version 1.4.7): unused packages found 6/6, live code left alone 17/18.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/unused-code/need.yml)

Note: Looks at packages only, by design. The project is archived, and still widely installed.

To repeat it: `python3 run.py unused-code depcheck`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/unused-code

If this isn't how depcheck should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making depcheck.
