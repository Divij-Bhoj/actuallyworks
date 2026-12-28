To: https://github.com/leeoniya/uFuzzy

Subject: uFuzzy in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. uFuzzy is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Match misspelled names** (version 1.0.19): typing mistakes 29/32, words turned around 24/24, part of the name 23/36, capitals and accents 21/22.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/match-names/need.yml)

Note: Run with the settings its README gives for typing mistakes (intraMode 1), accents (latinize) and words in any order.

To repeat it: `python3 run.py match-names ufuzzy`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/match-names

If this isn't how uFuzzy should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making uFuzzy.
