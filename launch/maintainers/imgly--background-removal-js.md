To: https://github.com/imgly/background-removal-js

Subject: IMG.LY background-removal in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. IMG.LY background-removal is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Remove an image background** (version 1.4.5): overlap with the true outline 89.3%, overlap on its worst picture 5.5%, pictures at least 95% right 9/10.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/background-removal/need.yml)

Note: The Node version. The browser version is newer. It is told where its model files are with publicPath, as its README shows.

To repeat it: `python3 run.py background-removal background-removal-js`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/background-removal

If this isn't how IMG.LY background-removal should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making IMG.LY background-removal.
