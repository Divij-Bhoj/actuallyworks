To: https://github.com/pzavolinsky/ts-unused-exports

Subject: ts-unused-exports in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. ts-unused-exports is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Unused code and packages in TypeScript** (version 11.0.1): dead exports found 7/8, live code left alone 15/18.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/unused-code/need.yml)

Note: Looks at exports only in its default mode.

To repeat it: `python3 run.py unused-code ts-unused-exports`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/unused-code

If this isn't how ts-unused-exports should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making ts-unused-exports.
