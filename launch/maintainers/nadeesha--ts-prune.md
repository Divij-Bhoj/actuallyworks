To: https://github.com/nadeesha/ts-prune

Subject: ts-prune in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. ts-prune is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Unused code and packages in TypeScript** (version 0.10.3): dead exports found 8/8, live code left alone 16/18.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/unused-code/need.yml)

Note: Looks at exports only, by design. The last release is from 2021.

To repeat it: `python3 run.py unused-code ts-prune`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/unused-code

If this isn't how ts-prune should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making ts-prune.
