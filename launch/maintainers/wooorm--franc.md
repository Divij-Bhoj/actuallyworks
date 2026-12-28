To: https://github.com/wooorm/franc

Subject: franc in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. franc is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Tell which language a text is in** (version 6.2.0): two sentences 33/36, short questions 21/36, messy posts 23/36, close relatives 21/28.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/detect-language/need.yml)

Note: It answers "undetermined" for texts under ten characters unless told otherwise. Its README warns that short texts are unreliable.

To repeat it: `python3 run.py detect-language franc`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/detect-language

If this isn't how franc should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making franc.
