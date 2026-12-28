To: https://github.com/LlmKira/fast-langdetect

Subject: fast-langdetect in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. fast-langdetect is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Tell which language a text is in** (version 1.2.0): two sentences 35/36, short questions 33/36, messy posts 31/36, close relatives 27/28.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/detect-language/need.yml)

Note: Uses Facebook's fastText language model, the full one, fetched before the network is cut.

To repeat it: `python3 run.py detect-language fast-langdetect`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/detect-language

If this isn't how fast-langdetect should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making fast-langdetect.
